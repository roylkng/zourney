#!/usr/bin/env python3
"""Expose book 12's separate pinned Wikisource witness as whole brāhmaṇa views."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from import_source_views import display_text

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'data/satapatha-wiki-witness.json'
OUTPUT = 'corpus/source-views/satapatha-wikisource-12.jsonl'
AUDIT = 'data/satapatha-wiki-source-audit.json'
POEM = re.compile(r'<poem\b[^>]*>(.*?)</poem\s*>', re.S | re.I)
EXCLUDED = re.compile(
    r'(?P<reference><ref\b[^>]*>.*?</ref\s*>|<ref\b[^>]*/\s*>)'
    r'|(?P<image>\[\[(?:File|Image|चित्र):.*?\]\])'
    r'|(?P<layout></?(?:poem|span)\b[^>]*>)', re.S | re.I)
LABEL = re.compile(r'(?:[०-९0-9]+\.){3}[०-९0-9]+|(?<=॥)[०-९0-9]+(?=॥)')


def sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def select_source(source):
    """Retain all poem wording in source order and separately audit annotations."""
    poems = list(POEM.finditer(source))
    if not poems:
        raise ValueError('Missing inspected primary text boundary')
    start, end = poems[0].start(1), poems[-1].end(1)
    parts = []
    if start:
        parts.append((0, start, 'source_heading_and_wrapper'))
    cursor = start
    for match in EXCLUDED.finditer(source, start, end):
        if match.start() > cursor:
            parts.append((cursor, match.start(), 'selected_source_wording'))
        kind = {'reference': 'source_reference_annotation',
                'image': 'source_modern_image_markup',
                'layout': 'source_layout_markup'}[match.lastgroup]
        parts.append((match.start(), match.end(), kind))
        cursor = match.end()
    if cursor < end:
        parts.append((cursor, end, 'selected_source_wording'))
    if end < len(source):
        parts.append((end, len(source), 'source_footer_and_commentary'))
    primary = ''.join(source[a:b] for a, b, kind in parts if kind == 'selected_source_wording')
    for left, right in zip(poems, poems[1:]):
        gap = source[left.end():right.start()]
        if EXCLUDED.sub('', gap).strip():
            raise ValueError('Unclassified wording between source poem blocks')
    if re.search(r'\{\{|<ref\b|\[\[(?:File|Image|चित्र):|</?\w', primary, re.I):
        raise ValueError('Unresolved non-primary markup inside selected wording')
    return start, end, parts, primary, len(poems)


def main(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / MANIFEST).read_text())
    rows, audits = [], []
    for page in manifest['pages']:
        raw = (root / page['path']).read_bytes()
        if len(raw) != page['bytes'] or hashlib.sha256(raw).hexdigest() != page['sha256']:
            raise ValueError('Pinned Wikisource bytes changed')
        source_page = json.loads(raw)['query']['pages'][str(page['page_id'])]
        revision = source_page['revisions'][0]
        if revision['revid'] != page['revision_id']:
            raise ValueError('Pinned Wikisource revision changed')
        source = revision['slots']['main']['*']
        if sha(source) != page['content_sha256']:
            raise ValueError('Pinned wikitext changed')
        start, end, parts, primary, poems = select_source(source)
        chapter, section = page['chapter'], page['section']
        identifier = f'sourceview.satapatha.wikisource.12.{chapter:02}.{section:02}'
        partition = [{'start': a, 'end': b, 'kind': kind, 'sha256': sha(source[a:b])}
                     for a, b, kind in parts]
        annotations = [{'classification': kind, 'text': source[a:b],
                        'source_span': {'start': a, 'end': b}, 'sha256': sha(source[a:b])}
                       for a, b, kind in parts
                       if kind in {'source_reference_annotation', 'source_modern_image_markup'}]
        labels = LABEL.findall(primary)
        if labels != page['source_labels']:
            raise ValueError('Source-label inventory changed')
        warnings = [
            'Separate Wikisource book 12 witness. It does not fill or alter the absent book 12 in the pinned TextGrid edition.',
            'Unaccented community transcription. The printed edition, textual accuracy and historical completeness are not independently verified.',
            'One view is one index-linked brāhmaṇa source page, not one canonical paragraph or mantra. Source headings, colophons and apparent defects are retained.',
            'No Sanskrit spelling, punctuation or missing numeric address has been corrected or supplied.',
        ] + page['source_warnings']
        if annotations:
            warnings.append('Modern image markup and inline reference notes are excluded from the reading text and retained separately with exact source spans.')
        if poems > 1:
            warnings.append('Both primary poem blocks are retained in source order. Intervening modern image markup is separated.')
        if '{{टिप्पणी' in source[end:]:
            warnings.append('The trailing modern टिप्पणी block is excluded from the primary view and retained as related source material.')
        rows.append({
            'id': identifier, 'work_id': manifest['work_id'], 'source_id': manifest['source_id'],
            'reference': f'Śatapatha Brāhmaṇa · Wikisource book 12 · chapter {chapter}, brāhmaṇa {section}',
            'script': 'Devanagari', 'text': display_text(primary),
            'source_text': source[start:end], 'source_span': {'start': start, 'end': end},
            'primary_source_text': primary,
            'primary_source_spans': [{'start': a, 'end': b, 'sha256': sha(source[a:b])}
                                     for a, b, kind in parts if kind == 'selected_source_wording'],
            'source_path': page['path'], 'source_sha256': page['sha256'], 'source_url': page['url'],
            'source_revision_id': page['revision_id'], 'source_page_id': page['page_id'],
            'contributor_history_url': page['contributor_history_url'],
            'source_order': page['order'], 'source_book': 12, 'source_chapter': chapter,
            'source_section': 'brahmana', 'source_section_number': section,
            'view_type': 'primary_text_block', 'text_type': 'primary_with_ancillary_material',
            'unit_kind': 'whole_source_view_not_canonical_passage',
            'counts_as_structured_passage': False, 'counts_as_read': False,
            'independently_reviewed': False, 'canonical_address_verified': False,
            'identity_status': 'pinned_two_level_index_title_and_internal_numbering',
            'primary_presence_confidence': 'provisional_high',
            'source_edition_status': manifest['source_edition_status'],
            'license': manifest['license'], 'license_url': manifest['license_url'],
            'source_labels': labels, 'source_annotations': annotations, 'source_warnings': warnings,
            'source_notes': [
                'The 29 views cover every brāhmaṇa subpage linked through the nine chapters in book-index revision 267389. Chapter summary pages are navigation, not primary views.',
                'Exact raw API responses, pinned revisions, contributor histories and rights evidence are retained in data/satapatha-wiki-witness.json.',
                'source_text retains the unaltered poem envelope. primary_source_spans identify its wording after separating layout, images and reference notes. Display transformation removes wiki markup only.',
            ],
            'related_source_material': [
                {'classification': 'source_heading_and_wrapper', 'text': source[:start]},
                {'classification': 'source_footer_and_commentary', 'text': source[end:]},
            ],
        })
        audits.append({'view_id': identifier, 'source_page_id': page['page_id'],
                       'source_revision_id': page['revision_id'], 'source_chars': len(source),
                       'source_projection_sha256': sha(source), 'poem_blocks': poems,
                       'source_label_count': len(labels), 'partition': partition})
    report = {
        'schema_version': 1, 'source_id': manifest['source_id'],
        'source_pages': len(rows), 'chapter_indexes': len(manifest['chapters']),
        'section_counts_by_chapter': dict(Counter(str(r['source_chapter']) for r in rows)),
        'view_types': dict(Counter(r['view_type'] for r in rows)),
        'source_characters': sum(a['source_chars'] for a in audits),
        'source_numbering_labels': sum(a['source_label_count'] for a in audits),
        'excluded_annotation_counts': dict(Counter(a['classification'] for r in rows for a in r['source_annotations'])),
        'textgrid_book_12_still_absent': True, 'witnesses_merged': False,
        'structured_passages_added': 0, 'reading_records_added': 0, 'views': audits,
    }
    (root / OUTPUT).parent.mkdir(parents=True, exist_ok=True)
    (root / OUTPUT).write_text(''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':'))+'\n' for r in rows))
    (root / AUDIT).write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'views'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
