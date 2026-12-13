#!/usr/bin/env python3
"""Verify the pinned Griffith hymn pages, exact projections and known gaps."""
from collections import Counter
import hashlib
from html import unescape
import json
from pathlib import Path
import re

from import_rigveda_english import import_rows

ROOT = Path(__file__).resolve().parents[1]
BOOK_COUNTS = (191, 43, 62, 58, 87, 75, 104, 103, 114, 191)
SCAN_BACKED = {(1, 1), (1, 32), (4, 27), (5, 1)}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def sha256(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def plain_direct_body(body):
    """Independent limited projection for the observed direct-page markup."""
    body = re.sub(r'\{\{SIC\|([^|{}]+)\|([^{}]+)\}\}', lambda m: m[1], body)
    body = body.replace('{{gap}}', '')
    body = re.sub(r'<br\s*/?>', '\n', body, flags=re.I)
    body = re.sub(r'</?A(?: HREF="errata\.htm#[01]")?>', '', body)
    require(not re.search(r'<[^>]*>|\{\{|\[\[', body), 'Unexpected direct-page markup')
    return '\n'.join(line.strip() for line in unescape(body).splitlines() if line.strip()).strip()


def validate_rigveda_english(root=ROOT):
    root = Path(root)
    read = lambda path: json.loads((root / path).read_text(encoding='utf-8'))
    manifest = read('data/rigveda-english-witness.json')
    file_index = {f['path']: f for f in manifest['files']}
    require(len(file_index) == len(manifest['files']) == 36, 'Duplicate or missing source files')
    require(set(file_index) == {str(p.relative_to(root)) for p in (root / 'corpus/vendor/wikisource/english-rigveda').glob('*.json')},
            'A vendored Rigveda source is unaccounted for')
    captures = {}
    for path, spec in file_index.items():
        raw = (root / path).read_bytes()
        require(len(raw) == spec['bytes'] and hashlib.sha256(raw).hexdigest() == spec['sha256'], 'Source bytes changed: ' + path)
        data = json.loads(raw)
        require('error' not in data, 'Captured API error')
        captures[path] = data

    expected = [(book, hymn) for book, count in enumerate(BOOK_COUNTS, 1) for hymn in range(1, count + 1)]
    specs = manifest['hymn_pages']
    require([(s['book'], s['hymn']) for s in specs] == expected, 'Hymn pages duplicated, missing or out of order')
    require(manifest['expected_hymns_per_book'] == list(BOOK_COUNTS), 'Expected edition extent changed')
    require({(s['book'], s['hymn']) for s in specs if s.get('rendered_path')} == SCAN_BACKED, 'Transclusion inventory changed')
    require(len(manifest['ancillary_pages']) == 12 and len(manifest['transcluded_page_revisions']) == 21, 'Ancillary/page capture count changed')

    listed_titles = set()
    for path, data in captures.items():
        if Path(path).name.startswith('list-'):
            titles = [s['title'] for s in data['query']['allpages']]
            require(not (set(titles) & listed_titles), 'Duplicate page-list entry')
            listed_titles.update(titles)
    all_work_pages = specs + manifest['ancillary_pages']
    require(listed_titles | {'The Hymns of the Rigveda'} == {s['title'] for s in all_work_pages}, 'Captured pages differ from enumerated titles')

    contents = {}
    for spec in all_work_pages + manifest['transcluded_page_revisions']:
        data = captures[spec['source_path']]['query']['pages'][str(spec['page_id'])]
        revision = data['revisions'][0]
        content = revision['slots']['main']['*']
        require(data['title'] == spec['title'] and revision['revid'] == spec['revision_id'], 'Page identity or pinned revision changed')
        require(revision['timestamp'] == spec.get('revision_timestamp', spec.get('timestamp')), 'Revision timestamp changed')
        require(hashlib.sha1(content.encode('utf-8')).hexdigest() == revision['sha1'], 'Upstream revision SHA-1 disagrees')
        require(sha256(content) == spec['content_sha256'], 'Pinned page content changed')
        contents[spec['title']] = content

    rows = [json.loads(line) for line in (root / 'corpus/translations/rigveda-griffith-wikisource.jsonl').read_text(encoding='utf-8').splitlines()]
    by_id = {r['id']: r for r in rows}
    require(len(rows) == len(by_id) == 1027, 'Unexpected actual translation body count')
    require('translation.griffith-wikisource.01.179' not in by_id, 'Source notice counted as a translation')
    direct_verified = 0
    for order, spec in enumerate(specs):
        address = (spec['book'], spec['hymn'])
        identifier = f"translation.griffith-wikisource.{spec['book']:02d}.{spec['hymn']:03d}"
        content = contents[spec['title']]
        if address == (1, 179):
            require('Hymn was originally only found in the Appendix' in content, 'Known missing-translation notice changed')
            continue
        require(identifier in by_id, 'Missing hymn translation: ' + identifier)
        row = by_id[identifier]
        require(row['source_id'] == manifest['source_id'] and row['work_id'] == 'rigveda-samhita-sakala', 'Wrong work or source identity')
        require(row['source_order'] == order and row['source_revision_id'] == spec['revision_id'], 'Wrong source order or revision')
        require(row['source_path'] == spec['source_path'] and row['source_sha256'] == file_index[spec['source_path']]['sha256'], 'Broken row provenance')
        require(row['unit_kind'] == 'translation_section' and row['source_unit_kind'] == 'hymn_page', 'Edition hymn mislabeled as a Sanskrit stanza')
        require(row['has_translation_text'] is True and row['counts_as_translation_body'] is True, 'Non-translation in body count')
        require(row['counts_as_read'] is False and row['counts_as_structured_passage'] is False and row['independently_reviewed'] is False,
                'An acquisition falsely advances study or independent review')
        require(row['complete_english_hymn_verified'] is False, 'Uncollated hymn claims English completeness')
        require(row['alignment_status'] == 'edition_hymn_only_no_sanskrit_verse_alignment', 'Unverified verse alignment')
        require(row['source_projection']['sha256'] == sha256(row['text']) and row['source_projection']['commentary_sha256'] == sha256(row['commentary_text']),
                'Derived body/commentary hash changed')
        require(row['source_projection']['wikitext_sha256'] == spec['content_sha256'], 'Wrong wikitext projection hash')
        require(row['languages_present'] == (['en', 'la'] if address == (1, 126) else ['en']), 'Known Latin material hidden')
        if spec['book'] == 8:
            require(any('Griffith numbering' in w for w in row['source_warnings']), 'Book 8 numbering caveat missing')
        if address in SCAN_BACKED:
            rendered = captures[spec['rendered_path']]
            require(rendered['parse']['revid'] == spec['revision_id'], 'Rendered parent revision differs')
            require(row['source_selector']['rendered_sha256'] == file_index[spec['rendered_path']]['sha256'], 'Rendered source hash differs')
            require(bool(row['commentary_text'].strip()), 'Scan-backed hymn commentary omitted')
        else:
            matches = list(re.finditer(r'<pre>(.*?)</pre>', content, re.S))
            if address == (10, 90):
                require(not matches, '10.90 source shape changed')
                begin, end = content.index('1. A THOUSAND'), len(content)
                require(content[begin:end].count('{{SIC|cats|eats}}') == 2, 'Source correction suggestions changed')
            else:
                require(len(matches) == 1, 'Unexpected number of direct text blocks')
                begin, end = matches[0].span(1)
            selector = row['source_selector']
            require(selector['content_span'] == [begin, end] and selector['span_unit'] == 'unicode_codepoint_offset', 'Direct body boundary changed')
            require(selector['body_wikitext_sha256'] == sha256(content[begin:end]), 'Source body-span hash differs')
            require(row['text'] == plain_direct_body(content[begin:end]), 'Direct body does not preserve the independently projected source')
            require(row['commentary_text'] == '', 'Commentary manufactured for a direct page')
            direct_verified += 1

    falcon = by_id['translation.griffith-wikisource.04.027']
    require(falcon['text'].endswith('that he may take and drink it to his rapture.'), '4.27 translation ending differs')
    require(falcon['commentary_text'].startswith('1 The womb of the rain cloud.'), '4.27 prose commentary not separated')
    require('The hymn has been discussed by Weber' in falcon['commentary_text'], '4.27 last commentary line lost')
    require('Adhaerens, arcte adhaerens' in by_id['translation.griffith-wikisource.01.126']['text'], 'Latin source wording omitted')
    purusa = by_id['translation.griffith-wikisource.10.090']
    require('what cats not and what cats.' in purusa['text'] and len(purusa['source_notes']) == 2, 'SIC suggestions silently applied or lost')

    generated_rows, generated_audit = import_rows(root)
    require(rows == generated_rows, 'Committed translations differ from deterministic projection')
    audit = read('data/rigveda-english-import-audit.json')
    require(audit == json.loads(json.dumps(generated_audit)), 'Committed audit differs from source projection')
    require(audit['hymn_source_pages'] == 1028 and audit['hymn_translation_bodies'] == 1027 and audit['source_notices_without_translation'] == 1,
            'Captured pages conflated with translated bodies')
    require(Counter(p['classification'] for p in audit['pages']) == {'hymn_page': 1027, 'notice_only_hymn_page': 1}, 'Incomplete hymn-page accounting')
    require(audit['complete_english_coverage'] is False and audit['project_readings_added'] == 0 and audit['structured_sanskrit_passages_added'] == 0,
            'English coverage or reading completion overstated')
    return {'rigveda_english_captured_hymn_pages': 1028, 'rigveda_english_translation_bodies': 1027,
            'rigveda_english_direct_bodies_independently_reconstructed': direct_verified,
            'rigveda_english_rendered_hymns': len(SCAN_BACKED), 'rigveda_english_notice_only_pages': 1,
            'rigveda_english_known_mixed_latin_hymns': 1, 'rigveda_english_complete_coverage': False}


if __name__ == '__main__':
    print(json.dumps(validate_rigveda_english(), ensure_ascii=False, indent=2))
