#!/usr/bin/env python3
"""Preserve the parent units and every parsed body span of the Khilāni witness."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'t': 'http://www.tei-c.org/ns/1.0'}
XML_ID = '{http://www.w3.org/XML/1998/namespace}id'
BLOCK_TAGS = {'lg', 'p', 'head'}


def body_spans(body):
    """Yield disjoint text spans in reading order, including outer text and tails.

    An element's itertext includes its descendants' tails but not its own tail.
    Keep each selected block whole and emit all text outside those blocks as
    separate slots. The body's own tail belongs outside the body and is excluded.
    """
    indices = {node: i for i, node in enumerate(body.iter())}

    def walk(node):
        index = indices[node]
        if node.tag.rsplit('}', 1)[-1] in BLOCK_TAGS:
            yield index, 'itertext', ''.join(node.itertext())
            return
        if node.text is not None:
            yield index, 'text', node.text
        for child in node:
            yield from walk(child)
            if child.tail is not None:
                yield indices[child], 'tail', child.tail

    yield from walk(body)


def main():
    witness = json.loads((ROOT / 'data/khilani-witness.json').read_text())
    raw = (ROOT / witness['path']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != witness['sha256']:
        raise ValueError('Khilani witness bytes changed')
    body = ET.fromstring(raw).find('.//t:body', NS)
    if body is None:
        raise ValueError('Khilani source has no TEI body')
    elements = list(body.iter())
    blocks = [(i, node) for i, node in enumerate(elements)
              if node.tag.rsplit('}', 1)[-1] in BLOCK_TAGS]
    spans = list(body_spans(body))
    if {i for i, slot, _ in spans if slot == 'itertext'} != {i for i, _ in blocks}:
        raise ValueError('Nested Khilani source blocks require an explicit parsing decision')
    if ''.join(value for _, _, value in spans) != ''.join(body.itertext()):
        raise ValueError('Khilani body span partition is not lossless')
    labelled = [(i, node) for i, node in blocks if node.get(XML_ID)]
    counts = Counter(node.get(XML_ID) for _, node in labelled)
    seen = Counter()
    rows = []
    for index, node in labelled:
        label = node.get(XML_ID)
        match = re.fullmatch(r'(RvKh|KhKh)_([0-9]+(?:\.[0-9]+)+)', label)
        if not match:
            raise ValueError('Unclassified Khilani label: ' + label)
        namespace = 'rvkh' if match[1] == 'RvKh' else 'khkh'
        address = [int(n) for n in match[2].split('.')]
        seen[label] += 1
        source = ''.join(node.itertext())
        row = {'id': namespace + '.' + '.'.join(f'{n:02}' for n in address)
                   + f'.occ{seen[label]:02}',
               'work_id': witness['work_id'], 'source_id': witness['source_id'],
               'source_ref': label, 'source_occurrence': seen[label],
               'source_occurrence_count': counts[label],
               'source_path': witness['path'], 'source_url': witness['url'],
               'source_sha256': witness['sha256'], 'source_text': source,
               'text': ' '.join(source.split()), 'script': 'IAST',
               'reference': ('Ṛgveda Khilāni ' if namespace == 'rvkh' else 'Khila-Khila appendix ')
                    + '.'.join(map(str, address))
                    + (f' [source occurrence {seen[label]}]' if counts[label] > 1 else ''),
               'location': {'source_namespace': match[1], 'source_address': address,
                            'chapter': address[0]},
               'unit_kind': 'edition_specific_parent_block',
               'source_fragments': [{'body_element_index': index, 'text_start': 0,
                   'text_end': len(source), 'text': source}],
               'source_segments': [{'source_ref': child.get(XML_ID),
                    'text': ''.join(child.itertext())} for child in node if child.tag.endswith('}l')],
               'source_warnings': list(witness['source_warnings']),
               'related_source_material': [], 'license': witness['license'],
               'license_url': witness['license_url'], 'reading_status': 'unstarted'}
        if counts[label] > 1:
            row['source_warnings'].append('Repeated source label. This occurrence is retained separately without editorial deduplication.')
        rows.append(row)
    ancillary = []
    formatting = []
    rows_by_index = {r['source_fragments'][0]['body_element_index']: r for r in rows}
    target = rows[0]
    for order, (index, slot, source) in enumerate(spans):
        node = elements[index]
        if slot == 'itertext' and index in rows_by_index:
            target = rows_by_index[index]
            continue
        extent = {'body_element_index': index, 'source_slot': slot,
                  'source_order': order, 'text_start': 0,
                  'text_end': len(source), 'text': source}
        if slot != 'itertext' and not source.strip():
            # Keep formatting for full body reconstruction without filling the
            # reader's related-material list with whitespace-only entries.
            formatting.append(extent)
            continue
        tag = node.tag.rsplit('}', 1)[-1]
        if slot == 'itertext':
            classification = 'source_heading' if tag == 'head' else 'unlabelled_source_material'
            note = 'Preserved introduction, colophon or unnumbered source wording. Attachment supplies navigation and does not establish textual status.'
        else:
            classification = ('source_tail_outside_parent_block' if slot == 'tail'
                              else 'source_line_outside_parent_block' if tag == 'l'
                              else 'source_text_outside_parent_block')
            note = "Text outside the source's labelled parent blocks is retained verbatim. Attachment supplies navigation and does not assign canonical verse status."
        item = {**extent, 'classification': classification,
                'source_element_tag': tag, 'source_ref': node.get(XML_ID), 'note': note}
        target['related_source_material'].append(item)
        ancillary.append({**item, 'attached_to': target['id']})
    output = ROOT / 'corpus/normalized/rigveda-khilani.jsonl'
    output.write_text(''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n' for r in rows))
    body_text = ''.join(body.itertext())
    outside = [item for item in ancillary if item['source_slot'] != 'itertext']
    audit = {'schema_version': 2, 'source_id': witness['source_id'], 'source_sha256': witness['sha256'],
             'source_blocks': len(blocks), 'labelled_parent_records': len(rows),
             'distinct_parent_labels': len(counts),
             'repeated_parent_labels': {k: v for k, v in counts.items() if v > 1},
             'namespace_counts': dict(Counter(r['location']['source_namespace'] for r in rows)),
             'parent_address_depth_counts': dict(Counter(str(len(r['location']['source_address'])) for r in rows)),
             'extended_parent_labels': [r['source_ref'] for r in rows if len(r['location']['source_address']) > 3],
             'body_span_count': len(spans), 'body_characters': len(body_text),
             'body_text_sha256': hashlib.sha256(body_text.encode('utf-8')).hexdigest(),
             'outside_text_spans': len(outside),
             'outside_text_characters': sum(len(item['text']) for item in outside),
             'outside_formatting_spans': formatting,
             'ancillary_blocks': ancillary, 'reading_records_added': 0,
             'scope_note': 'Coverage of this pinned digital witness, including its Khila-Khila appendix. Source blocks are not a verified canonical mantra total or the recovered Bāṣkala recension.'}
    (ROOT / 'data/khilani-import-audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'rigveda_khilani_parent_records': len(rows), 'ancillary_blocks': len(ancillary),
                      'outside_text_spans': len(outside), 'outside_formatting_spans': len(formatting),
                      'body_characters_preserved': len(body_text)}))


if __name__ == '__main__':
    main()
