#!/usr/bin/env python3
"""Retain every Maitrayani source character and its explicit editorial layer.

The analytic witness has terminal address clusters, not TEI stanza elements.
Keep a cluster together rather than splitting primary text among several labels.
The mechanically restored plain witness remains a separate whole-source view.
"""
from bisect import bisect_right
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'t': 'http://www.tei-c.org/ns/1.0'}
CLUSTER = re.compile(r'//(?:MS_\d+,\d+\.\d+//)+')
LABEL = re.compile(r'MS_(\d+),(\d+)\.(\d+)')


def sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def project(body):
    """Partition parsed TEI body into non-overlapping character slots.

    A tail inherits its parent's classification. A red span is an editorial
    note, a blue span a page reference, and a head element a source heading.
    Other character slots make the primary projection, including whitespace.
    """
    indices = {node: i for i, node in enumerate(body.iter())}
    slots, cursor, primary_cursor = [], 0, 0

    def emit(node, slot, text, kind):
        nonlocal cursor, primary_cursor
        if text is None or not text:
            return
        item = {'body_element_index': indices[node], 'source_slot': slot,
                'start': cursor, 'end': cursor + len(text),
                'classification': kind, 'text': text}
        cursor += len(text)
        if kind == 'primary':
            item['projection_start'] = primary_cursor
            primary_cursor += len(text)
            item['projection_end'] = primary_cursor
        slots.append(item)

    def walk(node, inherited='primary'):
        tag = node.tag.rsplit('}', 1)[-1]
        kind = inherited
        if tag == 'head':
            kind = 'source_heading'
        elif tag == 'span':
            style = node.get('style')
            if style not in {'color: red', 'color: blue'}:
                raise ValueError('Unclassified Maitrayani source span: ' + str(style))
            kind = 'editorial_note' if style == 'color: red' else 'page_reference'
        emit(node, 'text', node.text, kind)
        for child in node:
            walk(child, kind)
            emit(child, 'tail', child.tail, kind)

    walk(body)
    body_text = ''.join(body.itertext())
    if ''.join(s['text'] for s in slots) != body_text:
        raise ValueError('Maitrayani TEI character partition does not reconstruct')
    primary = ''.join(s['text'] for s in slots if s['classification'] == 'primary')
    return body_text, primary, slots


def fragments(slots, start, end):
    selected = []
    for slot in slots:
        if slot['classification'] != 'primary':
            continue
        a, b = max(start, slot['projection_start']), min(end, slot['projection_end'])
        if a >= b:
            continue
        lo, hi = a - slot['projection_start'], b - slot['projection_start']
        selected.append({'body_element_index': slot['body_element_index'],
                         'source_slot': slot['source_slot'],
                         'start': slot['start'] + lo, 'end': slot['start'] + hi,
                         'text': slot['text'][lo:hi]})
    return selected


def main():
    manifest = json.loads((ROOT / 'data/maitrayani-witness.json').read_text())
    audit = {'schema_version': 1, 'work_id': manifest['work_id'], 'witnesses': [],
             'structured_records_added': 653, 'source_views_added': 1,
             'reading_records_added': 0, 'independent_reviews_added': 0}
    for witness in manifest['witnesses']:
        raw = (ROOT / witness['path']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != witness['sha256']:
            raise ValueError('Changed Maitrayani witness bytes')
        body = ET.fromstring(raw).find('t:text/t:body', NS)
        if body is None:
            raise ValueError('Missing Maitrayani TEI body')
        body_text, primary, slots = project(body)
        matches = list(CLUSTER.finditer(primary))
        labels = [m.group() for match in matches for m in LABEL.finditer(match.group())]
        counts = Counter(labels)
        if len(matches) != 653 or len(labels) != 656 or len(counts) != 654:
            raise ValueError('Unreviewed Maitrayani address inventory')
        if primary[matches[-1].end():].strip():
            raise ValueError('Unlabelled trailing primary text requires inspection')
        ancillary = [s for s in slots if s['classification'] != 'primary']
        addresses = [tuple(map(int, m.groups())) for m in LABEL.finditer(primary)]
        groups = {}
        for kanda, prapathaka, anuvaka in addresses:
            groups.setdefault((kanda, prapathaka), set()).add(anuvaka)
        record = {'source_id': witness['source_id'], 'source_sha256': witness['sha256'],
                  'body_characters': len(body_text), 'body_text_sha256': sha(body_text),
                  'primary_projection_characters': len(primary),
                  'primary_projection_sha256': sha(primary),
                  'tei_ab_elements': len(body.findall('.//t:ab', NS)),
                  'terminal_address_clusters': len(matches),
                  'source_label_occurrences': len(labels),
                  'distinct_source_labels': len(counts),
                  'repeated_source_labels': {k: v for k, v in counts.items() if v > 1},
                  'combined_label_clusters': [m.group() for m in matches if m.group().count('MS_') > 1],
                  'kanda_prapathaka_counts': dict(Counter(str(k) for k, _ in groups)),
                  'internal_label_gaps': [{'kanda': k, 'prapathaka': p,
                      'missing': sorted(set(range(1, max(values) + 1)) - values)}
                      for (k, p), values in groups.items() if set(range(1, max(values) + 1)) - values],
                  'ancillary_counts': dict(Counter(s['classification'] for s in ancillary)),
                  'source_slot_count': len(slots)}
        if witness['version'] == 'analytic':
            rows = []
            previous = 0
            for index, match in enumerate(matches, 1):
                refs = [m.group() for m in LABEL.finditer(match.group())]
                addresses = [list(map(int, m.groups())) for m in LABEL.finditer(match.group())]
                selected = primary[previous:match.end()]
                source_fragments = fragments(slots, previous, match.end())
                warnings = list(witness['source_warnings'])
                if len(refs) > 1:
                    warnings.append('One source block ends in several address labels. The block is retained once, without invented sub-boundaries.')
                if any(counts[ref] > 1 for ref in refs):
                    warnings.append('One or more labels also occur elsewhere in this file. Occurrences remain separate.')
                row = {'id': f'ms.analytic.source{index:04}',
                       'work_id': manifest['work_id'], 'source_id': witness['source_id'],
                       'source_ref': ' / '.join(refs), 'source_labels': refs,
                       'source_order': index, 'source_ref_status': 'edition_specific_terminal_label_cluster',
                       'reference': 'Maitrāyaṇī Saṃhitā · ' + ' / '.join(ref.replace('MS_', '').replace(',', '.') for ref in refs),
                       'source_path': witness['path'], 'source_url': witness['url'],
                       'source_sha256': witness['sha256'], 'source_text': selected,
                       'text': ' '.join(primary[previous:match.start()].split()),
                       'script': 'IAST', 'source_projection_span': {'start': previous, 'end': match.end()},
                       'source_fragments': source_fragments,
                       'location': {'chapter': addresses[0][0], 'section': addresses[0][1],
                                    'source_addresses': addresses},
                       'unit_kind': 'edition_specific_source_section_not_canonical_verse',
                       'source_warnings': warnings, 'related_source_material': [],
                       'license': witness['license'], 'license_url': witness['license_url'],
                       'reading_status': 'unstarted', 'independently_reviewed': False}
                if not row['text']:
                    raise ValueError('Empty Maitrayani source section')
                rows.append(row)
                previous = match.end()
            endings = [r['source_fragments'][-1]['end'] for r in rows]
            for item in ancillary:
                # Prefer the preceding section for notes, the upcoming section
                # for page references. Attachment is only a navigation aid.
                preceding = bisect_right(endings, item['start']) - 1
                upcoming = min(bisect_right(endings, item['start']), len(rows) - 1)
                attached = max(0, preceding) if item['classification'] == 'editorial_note' else upcoming
                rows[attached]['related_source_material'].append({**item,
                    'note': 'Exact source ancillary wording. Attachment supplies navigation, not a claim about commentary or page scope.'})
            path = ROOT / 'corpus/normalized/maitrayani-samhita-analytic.jsonl'
            path.write_text(''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n' for r in rows))
            record['unassigned_primary_formatting'] = fragments(slots, previous, len(primary))
            record['normalized_records'] = len(rows)
            record['normalized_path'] = str(path.relative_to(ROOT))
        else:
            view = {'id': 'sourceview.maitrayani.plain', 'work_id': manifest['work_id'],
                    'source_id': witness['source_id'], 'reference': 'Maitrāyaṇī Saṃhitā, mechanically restored plain parallel',
                    'source_path': witness['path'], 'source_url': witness['url'],
                    'source_sha256': witness['sha256'], 'source_version': witness['source_version'],
                    'source_projection': 'all_tei_body_itertext',
                    'source_span': {'start': 0, 'end': len(body_text)},
                    'source_text': body_text,
                    'text': '\n'.join(line.strip() for line in primary.splitlines() if line.strip()),
                    'script': 'IAST', 'source_order': 1,
                    'view_type': 'primary_text_block', 'text_type': 'primary_with_separated_editorial_material',
                    'unit_kind': 'whole_source_view_not_canonical_passage',
                    'counts_as_structured_passage': False, 'counts_as_read': False,
                    'independently_reviewed': False, 'reading_status': 'unstarted',
                    'identity_status': 'institutional_header_and_section_labels',
                    'primary_presence_confidence': 'provisional_high',
                    'source_edition_status': 'mechanical_parallel_print_collation_pending',
                    'license': witness['license'], 'license_url': witness['license_url'],
                    'source_annotations': [], 'related_source_material': ancillary,
                    'source_warnings': witness['source_warnings'],
                    'source_notes': ['Editorial notes and page labels remain available separately. The entire parsed source body, including every ancillary character, is retained in source_text.']}
            path = ROOT / 'corpus/source-views/maitrayani-source-views.jsonl'
            path.write_text(json.dumps(view, ensure_ascii=False, separators=(',', ':')) + '\n')
            record['source_view_id'] = view['id']
            record['source_view_path'] = str(path.relative_to(ROOT))
        audit['witnesses'].append(record)
    (ROOT / 'data/maitrayani-import-audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'maitrayani_analytic_source_sections': 653, 'maitrayani_plain_source_views': 1,
                      'source_label_occurrences_per_witness': 656, 'reading_records_added': 0}))


if __name__ == '__main__':
    main()
