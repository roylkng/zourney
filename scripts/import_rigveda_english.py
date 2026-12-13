#!/usr/bin/env python3
"""Project pinned Wikisource Griffith text without claiming Sanskrit alignment."""
from __future__ import annotations
from collections import Counter
from html.parser import HTMLParser
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'data/rigveda-english-witness.json'
OUTPUT = 'corpus/translations/rigveda-griffith-wikisource.jsonl'
TRANSFORM = 'griffith-wikisource-body-projection-v1'


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


class Node:
    def __init__(self, tag='', attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    @property
    def classes(self):
        return set(self.attrs.get('class', '').split())


class Tree(HTMLParser):
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for n in range(len(self.stack) - 1, 0, -1):
            if self.stack[n].tag == tag:
                self.stack = self.stack[:n]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def nodes(node):
    yield node
    for child in node.children:
        if isinstance(child, Node):
            yield from nodes(child)


def render(node):
    if isinstance(node, str):
        return node
    if node.tag in {'script', 'style', 'link'} or node.classes & {'pagenum', 'ws-noexport', 'mw-cite-backlink', 'mw-editsection'}:
        return ''
    body = ''.join(render(child) for child in node.children)
    if node.tag in {'br', 'hr'}:
        return '\n'
    if node.tag in {'div', 'p', 'li', 'ol', 'h1', 'h2', 'h3'}:
        return '\n' + body + '\n'
    return body


def clean_lines(text):
    # Display-only whitespace projection. The exact original spelling and bytes
    # remain in the pinned API capture and the body spans recorded below.
    return '\n'.join(line.strip() for line in text.splitlines() if line.strip()).strip()


def html_body(html, address):
    tree = Tree(html)
    outputs = [node for node in nodes(tree.root) if 'prp-pages-output' in node.classes and node.attrs.get('lang') == 'en']
    refs = [node for node in nodes(tree.root) if node.tag == 'ol' and 'references' in node.classes]
    if len(outputs) != 1:
        raise ValueError('Expected one scan-backed primary rendering')
    output = outputs[0]
    # The unproofread Page 448 transcribes its footnotes as one ordinary
    # paragraph after the poem, rather than MediaWiki <ref> elements. Preserve
    # that complete paragraph separately instead of calling it translated verse.
    inline_notes = []
    if address == (4, 27):
        inline_notes = [node for node in output.children if isinstance(node, Node) and node.tag == 'p']
        if len(inline_notes) != 1 or not clean_lines(render(inline_notes[0])).startswith('1 The womb of the rain cloud.'):
            raise ValueError('The known 4.27 commentary boundary changed')
    body = clean_lines(''.join(render(node) for node in output.children if node not in inline_notes))
    commentary = clean_lines('\n'.join(render(node) for node in refs))
    if inline_notes:
        commentary = clean_lines('\n'.join(render(node) for node in inline_notes))
    return body, commentary


def source_content(spec, root=ROOT):
    data = json.loads((root / spec['source_path']).read_text(encoding='utf-8'))
    page = data['query']['pages'][str(spec['page_id'])]
    revision = page['revisions'][0]
    if page['title'] != spec['title'] or revision['revid'] != spec['revision_id']:
        raise ValueError('Source page identity mismatch')
    content = revision['slots']['main']['*']
    if digest(content) != spec['content_sha256']:
        raise ValueError('Source wikitext changed')
    return content


def project(spec, root=ROOT):
    content = source_content(spec, root)
    notes = []
    commentary = ''
    selector = {'format': 'mediawiki_revision_json', 'page_id': spec['page_id'], 'revision_id': spec['revision_id']}
    if spec.get('rendered_path'):
        raw = (root / spec['rendered_path']).read_bytes()
        data = json.loads(raw)
        if data['parse']['revid'] != spec['revision_id']:
            raise ValueError('Rendered revision mismatch')
        address = (spec['book'], spec['hymn'])
        text, commentary = html_body(data['parse']['text']['*'], address)
        selector.update(rendered_path=spec['rendered_path'], rendered_sha256=hashlib.sha256(raw).hexdigest(),
                        html_selector='div.prp-pages-output[lang=en]',
                        commentary_selector='div.prp-pages-output[lang=en] > p' if address == (4, 27) else 'ol.references',
                        dependency_revisions='data/rigveda-english-witness.json#transcluded_page_revisions')
        notes.append('The captured rendered API response is a separate source snapshot. Referenced Page revisions are also preserved. Wiki template styles and navigation are not scripture.')
    else:
        match = re.search(r'<pre>(.*?)</pre>', content, re.S)
        if match:
            begin, end = match.span(1)
            body = match.group(1)
        elif (spec['book'], spec['hymn']) == (10, 90):
            # This one page uses explicit line breaks and two SIC templates.
            begin = content.index('1. A THOUSAND')
            end = len(content)
            body = content[begin:end]
            suggestions = re.findall(r'\{\{SIC\|([^|{}]+)\|([^{}]+)\}\}', body)
            body = re.sub(r'\{\{SIC\|([^|{}]+)\|([^{}]+)\}\}', lambda m: m[1], body)
            body = body.replace('{{gap}}', '')
            notes.extend('Source SIC template retains ' + repr(a) + ' and suggests ' + repr(b) + '. The displayed source wording is retained without correction.' for a, b in suggestions)
        else:
            raise ValueError('Unknown source text shape: ' + spec['title'])
        if '{{' in body or '[[' in body:
            raise ValueError('Unhandled wiki template or link in source body')
        text = clean_lines(render(Tree(body).root))
        selector.update(content_span=[begin, end], span_unit='unicode_codepoint_offset', body_wikitext_sha256=digest(content[begin:end]))
    if not text:
        raise ValueError('Empty projected source page')
    return text, commentary, selector, notes


def import_rows(root=ROOT):
    manifest = json.loads((root / MANIFEST).read_text(encoding='utf-8'))
    file_index = {f['path']: f for f in manifest['files']}
    for path, item in file_index.items():
        if hashlib.sha256((root / path).read_bytes()).hexdigest() != item['sha256']:
            raise ValueError('Source file changed: ' + path)
    rows, audit_pages = [], []
    for order, spec in enumerate(manifest['hymn_pages']):
        text, commentary, selector, notes = project(spec, root)
        address = f"{spec['book']:02d}.{spec['hymn']:03d}"
        placeholder = (spec['book'], spec['hymn']) == (1, 179)
        latin = (spec['book'], spec['hymn']) == (1, 126)
        warnings = ['Historical community transcription. Spelling and OCR-like defects are retained. This is not an independently collated or modern critical translation.',
                    'Hymn labels belong to this English edition. No Sanskrit verse alignment is inferred.']
        if placeholder:
            warnings.append('This page contains only a source notice. The hymn translation is absent here. The original printed appendix is a separate OCR witness.')
        if latin:
            warnings.append('Verses 6 and 7 are preserved in Latin, not English.')
        if spec['book'] == 8:
            warnings.append('Book 8 uses Griffith numbering. Hymns 49–92 and 93–103 do not share their numeric addresses with the standard Śākala order. The final eleven are Vālakhilya hymns.')
        if commentary:
            warnings.append('The translator’s footnotes are preserved in a separate commentary_text field and shown after the translated body by readers that support that field.')
        row = {
            'id': 'translation.griffith-wikisource.' + address,
            'work_id': 'rigveda-samhita-sakala', 'source_id': manifest['source_id'],
            'language': 'en', 'languages_present': ['en', 'la'] if latin else ['en'],
            'reference': f"Rigveda · Griffith edition {spec['book']}.{spec['hymn']}",
            'text': text, 'commentary_text': commentary,
            'translator': manifest['translator'], 'edition_title': manifest['edition_title'],
            'publication_year': manifest['publication_year'],
            'source_url': f"https://en.wikisource.org/w/index.php?oldid={spec['revision_id']}",
            'attribution_history_url': 'https://en.wikisource.org/w/index.php?title=' + spec['title'].replace(' ', '_') + '&action=history',
            'source_path': spec['source_path'], 'source_sha256': file_index[spec['source_path']]['sha256'],
            'source_revision_id': spec['revision_id'], 'source_order': order,
            'source_selector': selector,
            'source_projection': {'transformation': TRANSFORM, 'sha256': digest(text), 'commentary_sha256': digest(commentary), 'wikitext_sha256': spec['content_sha256']},
            'text_type': 'source_notice' if placeholder else 'historical_translation',
            'unit_kind': 'translation_section', 'source_unit_kind': 'notice_only_hymn_page' if placeholder else 'hymn_page',
            'quality_status': 'source_placeholder_no_translation' if placeholder else 'unreviewed_community_transcription',
            'alignment_status': 'edition_hymn_only_no_sanskrit_verse_alignment',
            'counts_as_translation_body': not placeholder, 'has_translation_text': not placeholder,
            'complete_english_hymn_verified': False,
            'counts_as_structured_passage': False, 'counts_as_read': False,
            'independently_reviewed': False, 'source_warnings': warnings, 'source_notes': notes,
        }
        if not placeholder:
            rows.append(row)
        audit_pages.append({'id': row['id'], 'title': spec['title'], 'revision_id': spec['revision_id'],
                            'wikitext_sha256': spec['content_sha256'], 'body_sha256': digest(text),
                            'commentary_sha256': digest(commentary), 'source_selector': selector,
                            'classification': row['source_unit_kind'],
                            'gap_notice_text': text if placeholder else None})
    audit = {'schema_version': 1, 'source_id': manifest['source_id'], 'transformation': TRANSFORM,
             'hymn_source_pages': len(manifest['hymn_pages']), 'hymn_translation_bodies': sum(r['counts_as_translation_body'] for r in rows),
             'source_notices_without_translation': len(manifest['hymn_pages']) - len(rows),
             'scan_backed_hymns': sum(bool(s.get('rendered_path')) for s in manifest['hymn_pages']),
             'known_latin_hymns': ['1.126'], 'book_page_counts': dict(Counter(s['book'] for s in manifest['hymn_pages'])),
             'ancillary_source_pages': manifest['ancillary_pages'], 'pages': audit_pages,
             'structured_sanskrit_passages_added': 0, 'project_readings_added': 0,
             'complete_english_coverage': False, 'limitations': manifest['known_limits']}
    return rows, audit


def main():
    rows, audit = import_rows()
    (ROOT / OUTPUT).write_text(''.join(json.dumps(row, ensure_ascii=False, separators=(',', ':')) + '\n' for row in rows), encoding='utf-8')
    (ROOT / 'data/rigveda-english-import-audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: audit[k] for k in ['hymn_source_pages', 'hymn_translation_bodies', 'source_notices_without_translation', 'scan_backed_hymns']}))


if __name__ == '__main__':
    main()
