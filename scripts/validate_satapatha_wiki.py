#!/usr/bin/env python3
"""Independently verify book 12 index coverage, provenance and exact source spans."""
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SECTION_COUNTS = [4, 4, 5, 4, 2, 1, 3, 3, 3]


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()


def revision(root, entry):
    raw = (root / entry['path']).read_bytes()
    need(len(raw) == entry['bytes'] and digest(raw) == entry['sha256'], 'Changed pinned source bytes')
    page = json.loads(raw)['query']['pages'][str(entry['page_id'])]
    rev = page['revisions'][0]
    need(rev['revid'] == entry['revision_id'], 'Pinned revision differs')
    need(page['title'] == entry['canonical_title'], 'Pinned title differs')
    source = rev['slots']['main']['*']
    need(len(source) == entry['content_chars'] and digest(source) == entry['content_sha256'], 'Changed source content')
    need(rev['sha1'] == entry['revision_sha1'], 'Changed upstream revision fingerprint')
    need(entry['url'] == f"https://sa.wikisource.org/w/index.php?oldid={rev['revid']}", 'Unpinned source link')
    need(entry['contributor_history_url'] == f"https://sa.wikisource.org/w/index.php?curid={page['pageid']}&action=history", 'Wrong contributor attribution')
    return source


def validate_satapatha_wiki(root=ROOT):
    root = Path(root)
    m = json.loads((root / 'data/satapatha-wiki-witness.json').read_text())
    need(m['source_id'] == 'wikisource-satapatha-madhyandina-12', 'Witness identity changed')
    need(m['work_id'] == 'shatapatha-brahmana-madhyandina', 'Wrong work')
    need(m['license'] == 'CC-BY-SA-4.0', 'Missing Wikisource attribution-sharealike terms')
    need(m['source_edition_status'] == 'community_transcription_print_edition_unverified', 'Unverified edition promoted')
    need(m['textgrid_book_12_still_absent'] is True and m['witnesses_merged'] is False, 'Separate witnesses conflated')
    need(m['printed_edition_collated'] is False, 'Unperformed critical collation claimed')
    paths = set()
    for f in m['files']:
        raw = (root / f['path']).read_bytes()
        need(f['path'] not in paths, 'Duplicate captured file')
        paths.add(f['path'])
        need(len(raw) == f['bytes'] and digest(raw) == f['sha256'], 'Acquisition file altered')
        need(f['retrieval_url'].startswith('https://sa.wikisource.org/w/api.php?'), 'Missing acquisition URL')
    index = revision(root, m['index'])
    linked = [m['index']['canonical_title'] + x for x in re.findall(r'\[\[(/अध्यायः [०-९]+)', index)]
    need(len(linked) == len(set(linked)) == 9, 'Book index chapter inventory changed')
    need(linked == [c['canonical_title'] for c in m['chapters']], 'Chapter index missing or reordered')
    expected_titles = []
    for number, (chapter, count) in enumerate(zip(m['chapters'], SECTION_COUNTS), 1):
        text = revision(root, chapter)
        need(chapter['chapter'] == number, 'Chapter numbering changed')
        titles = [chapter['canonical_title'] + x for x in re.findall(r'\[\[(/ब्राह्मण [०-९]+)', text)]
        need(len(titles) == len(set(titles)) == count, 'Chapter brāhmaṇa inventory changed')
        need(titles == chapter['linked_titles'], 'Stale chapter links')
        expected_titles.extend(titles)
    need(expected_titles == [p['canonical_title'] for p in m['pages']], 'Index-linked primary page missing or reordered')
    need(len(expected_titles) == len(set(expected_titles)) == 29, 'Wrong source-page total')
    rights = json.loads((root / m['rights']['path']).read_bytes())['query']['rightsinfo']
    need(rights == m['rights']['declared'] and '4.0' in rights['text'], 'Stale site rights evidence')
    history_revisions = 0
    for entry in [m['index'], *m['chapters'], *m['pages']]:
        need(entry['history_files'], 'Missing captured contributor history')
        histories = []
        for path in entry['history_files']:
            need(path in paths, 'Unregistered history capture')
            obj = json.loads((root / path).read_bytes())
            histories.extend(obj['query']['pages'][str(entry['page_id'])]['revisions'])
        need(histories[0]['revid'] == entry['revision_id'], 'Contributor history starts at wrong revision')
        need('continue' not in obj, 'Contributor history is incomplete')
        need(len({r['revid'] for r in histories}) == len(histories), 'Duplicate history revision')
        history_revisions += len(histories)
    need(history_revisions == m['history_capture']['revision_records'], 'History revision total differs')
    rows = [json.loads(line) for line in (root / 'corpus/source-views/satapatha-wikisource-12.jsonl').read_text().splitlines()]
    report = json.loads((root / 'data/satapatha-wiki-source-audit.json').read_text())
    audits = {a['view_id']: a for a in report['views']}
    need(len(rows) == len({r['id'] for r in rows}) == len(audits) == 29, 'Duplicate or missing source view')
    chars, labels, references, images, poems, commentaries = 0, 0, 0, 0, 0, 0
    for row, page in zip(rows, m['pages']):
        source = revision(root, page)
        for key in ('work_id', 'source_id', 'license', 'license_url', 'source_edition_status'):
            need(row[key] == m[key], 'Wrong row identity, edition status or licence')
        need(row['source_revision_id'] == page['revision_id'] and row['source_page_id'] == page['page_id'], 'Wrong row revision')
        need(row['source_url'] == page['url'] and row['source_path'] == page['path'] and row['source_sha256'] == page['sha256'], 'Wrong row source link')
        need(row['contributor_history_url'] == page['contributor_history_url'], 'Missing row attribution')
        need(row['source_book'] == 12 and row['source_chapter'] == page['chapter'] and row['source_section_number'] == page['section'], 'Wrong source section address')
        need(row['id'] == f"sourceview.satapatha.wikisource.12.{page['chapter']:02}.{page['section']:02}", 'Wrong view ID')
        for flag in ('counts_as_read', 'counts_as_structured_passage', 'independently_reviewed', 'canonical_address_verified'):
            need(row[flag] is False, 'View invents study or canonical verification')
        need(row['unit_kind'] == 'whole_source_view_not_canonical_passage', 'Source page promoted to passage')
        starts = list(re.finditer(r'<poem\b[^>]*>', source, re.I))
        ends = list(re.finditer(r'</poem\s*>', source, re.I))
        need(len(starts) == len(ends) == page['poem_blocks'], 'Primary source blocks missing')
        a, b = row['source_span']['start'], row['source_span']['end']
        need(a == starts[0].end() and b == ends[-1].start(), 'Primary envelope truncated')
        envelope = source[a:b]
        need(row['source_text'] == envelope, 'Raw primary envelope altered')
        context = row['related_source_material']
        need(context[0]['text'] + envelope + context[1]['text'] == source, 'Full source cannot be reconstructed')
        annotation_matches = list(re.finditer(r'<ref\b[^>]*>.*?</ref\s*>|<ref\b[^>]*/\s*>|\[\[(?:File|Image|चित्र):.*?\]\]', envelope, re.S | re.I))
        need([x['text'] for x in row['source_annotations']] == [x.group() for x in annotation_matches], 'Annotation removed without a record')
        for ann, match in zip(row['source_annotations'], annotation_matches):
            need(ann['source_span'] == {'start': a + match.start(), 'end': a + match.end()}, 'Annotation span differs')
            need(ann['sha256'] == digest(match.group()), 'Annotation hash differs')
            references += int(match.group().lower().startswith('<ref'))
            images += int(match.group().startswith('[['))
        expected_primary = re.sub(r'<ref\b[^>]*>.*?</ref\s*>|<ref\b[^>]*/\s*>|\[\[(?:File|Image|चित्र):.*?\]\]', '', envelope, flags=re.S | re.I)
        expected_primary = re.sub(r'</?(?:poem|span)\b[^>]*>', '', expected_primary, flags=re.I)
        need(row['primary_source_text'] == expected_primary, 'Primary wording omitted or changed')
        pieces = row['primary_source_spans']
        need(''.join(source[p['start']:p['end']] for p in pieces) == expected_primary, 'Primary source spans do not reconstruct wording')
        for p in pieces:
            need(p['sha256'] == digest(source[p['start']:p['end']]), 'Primary span hash differs')
        visible = re.sub(r'\[https?://[^\s\]]+\s+([^]]+)\]', r'\1', expected_primary)
        visible = html.unescape(visible)
        visible = '\n'.join(line.strip() for line in visible.splitlines() if line.strip())
        need(row['text'] == visible, 'Display wording lost or changed')
        need(not re.search(r'\{\{|<ref|\[\[(?:File|Image|चित्र):', row['text'], re.I), 'Commentary leaked into primary display')
        source_labels = re.findall(r'[०-९0-9]+\.[०-९0-9]+\.[०-९0-9]+\.[०-९0-9]+|(?<=॥)[०-९0-9]+(?=॥)', expected_primary)
        need(source_labels == row['source_labels'] == page['source_labels'], 'Label inventory changed')
        prefix = [12, page['chapter'], page['section']]
        for label in source_labels:
            numbers = [int(n) for n in label.split('.')]
            need(len(numbers) == 1 or (len(numbers) == 4 and numbers[:3] == prefix), 'Unexpected internal book address')
        audit = audits[row['id']]
        cursor = 0
        for part in audit['partition']:
            need(part['start'] == cursor < part['end'] <= len(source), 'Partition gap or overlap')
            need(part['sha256'] == digest(source[part['start']:part['end']]), 'Partition source changed')
            cursor = part['end']
        need(cursor == len(source) == audit['source_chars'], 'Source ending omitted')
        need(audit['source_projection_sha256'] == page['content_sha256'], 'Audit full-source hash differs')
        need([{'start': p['start'], 'end': p['end'], 'sha256': p['sha256']} for p in audit['partition'] if p['kind'] == 'selected_source_wording'] == pieces, 'Partition disagrees with primary spans')
        need(audit['poem_blocks'] == len(starts) and audit['source_label_count'] == len(source_labels), 'Stale audit count')
        chars += len(source)
        labels += len(source_labels)
        poems += len(starts)
        commentaries += int('{{टिप्पणी' in source[b:])
    by_section = {(r['source_chapter'], r['source_section_number']): r for r in rows}
    need('११' in by_section[1, 3]['source_labels'] and '१८' in by_section[7, 2]['source_labels'], 'Abbreviated source labels silently repaired')
    need('१२.९.३.१४' not in by_section[9, 3]['source_labels'], 'Absent source label invented')
    need('स वा एष आत्मैव। यत्सौत्रामणी। तस्मात् सा निरुक्ता। निरुक्तो ह्यात्मा।' in by_section[9, 3]['text'], 'Unnumbered paragraph lost')
    need(Counter(r['source_chapter'] for r in rows) == dict(enumerate(SECTION_COUNTS, 1)), 'Chapter section counts differ')
    need((labels, references, images, poems, commentaries) == (458, 2, 7, 30, 2), 'Source markup or label inventory changed')
    need(report['source_pages'] == 29 and report['chapter_indexes'] == 9, 'Stale view totals')
    need(report['source_characters'] == chars and report['source_numbering_labels'] == labels, 'Stale character or label totals')
    need(report['excluded_annotation_counts'] == {'source_reference_annotation': 2, 'source_modern_image_markup': 7}, 'Stale annotation totals')
    need(report['structured_passages_added'] == report['reading_records_added'] == 0, 'Source views promoted to study')
    need(report['textgrid_book_12_still_absent'] is True and report['witnesses_merged'] is False, 'TextGrid gap silently patched')
    return {'source_pages': 29, 'chapter_indexes': 9, 'primary_poem_blocks': poems,
            'audited_source_characters': chars, 'source_numbering_labels': labels,
            'excluded_reference_notes': references, 'excluded_image_links': images,
            'excluded_trailing_commentaries': commentaries, 'captured_history_revisions': history_revisions,
            'structured_passages_added': 0, 'reading_records_added': 0}


if __name__ == '__main__':
    print(json.dumps(validate_satapatha_wiki(), ensure_ascii=False, indent=2))
