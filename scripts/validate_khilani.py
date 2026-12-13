#!/usr/bin/env python3
"""Independently reconstruct every parsed Khilāni body character."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'t': 'http://www.tei-c.org/ns/1.0'}
XML_ID = '{http://www.w3.org/XML/1998/namespace}id'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def validate_khilani(root=ROOT):
    root = Path(root)
    w = json.loads((root / 'data/khilani-witness.json').read_text())
    raw = (root / w['path']).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == w['sha256'], 'Changed Khilani source hash')
    body = ET.fromstring(raw).find('.//t:body', NS)
    need(body is not None, 'Missing Khilani TEI body')
    nodes = list(body.iter())
    indices = {node: i for i, node in enumerate(nodes)}
    parents = {c: n for n in nodes for c in n}
    # Select parents independently of the importer, excluding nested verse lines.
    selected = [n for n in body.findall('.//t:lg', NS) + body.findall('.//t:p', NS)
                + body.findall('.//t:head', NS)]
    selected.sort(key=indices.get)
    need(len(selected) == 622, 'Pinned Khilani source block inventory changed')
    chosen = set(selected)
    for node in selected:
        current = parents.get(node)
        while current is not None:
            need(current not in chosen, 'Nested source blocks need an explicit parsing decision')
            current = parents.get(current)

    # Independently locate every character slot outside those blocks. A tail
    # belongs to the element's parent, not to the element's own itertext.
    outside = {}
    for node in nodes:
        for slot, value, owner in (('text', node.text, node),
                                  ('tail', node.tail, parents.get(node))):
            if value is None or (node is body and slot == 'tail'):
                continue
            current = owner
            while current is not None and current not in chosen:
                current = parents.get(current)
            if current is None:
                outside[indices[node], slot] = value
    meaningful_outside = {key: value for key, value in outside.items() if value.strip()}
    formatting_outside = {key: value for key, value in outside.items() if not value.strip()}
    need(len(meaningful_outside) == 49, 'Pinned outside text inventory changed')
    need(sum(map(len, meaningful_outside.values())) == 3733, 'Pinned outside text extent changed')

    def ordered_keys(node):
        if node in chosen:
            yield indices[node], 'itertext'
        else:
            if node.text is not None:
                yield indices[node], 'text'
            for child in node:
                yield from ordered_keys(child)
                if child.tail is not None:
                    yield indices[child], 'tail'

    order = list(ordered_keys(body))
    positions = {key: i for i, key in enumerate(order)}
    block_values = {(indices[n], 'itertext'): ''.join(n.itertext()) for n in selected}
    need(len(order) == len(positions), 'Overlapping body spans')
    need(set(order) == set(block_values) | set(outside), 'Body span inventory is incomplete')
    expected_material = {(indices[n], 'itertext'): ''.join(n.itertext())
                         for n in selected if not n.get(XML_ID)}
    expected_material.update(meaningful_outside)

    rows = [json.loads(s) for s in (root / 'corpus/normalized/rigveda-khilani.jsonl').read_text().splitlines()]
    labelled = [n for n in selected if n.get(XML_ID)]
    need(len(rows) == len(labelled) == 604, 'Missing or additional parent records')
    need(len({r['id'] for r in rows}) == len(rows), 'Duplicate Khilani occurrence ID')
    labels = [n.get(XML_ID) for n in labelled]
    need([r['source_ref'] for r in rows] == labels, 'Missing or reordered source labels')
    counts, occurrences = Counter(labels), Counter()
    accounted, material_entries = {}, []
    row_for_index = {indices[n]: r for r, n in zip(rows, labelled)}
    attachment = {}
    target = rows[0]['id']
    for index, slot in order:
        if slot == 'itertext' and index in row_for_index:
            target = row_for_index[index]['id']
        elif (index, slot) in expected_material:
            attachment[index, slot] = target
    for row, node in zip(rows, labelled):
        label = node.get(XML_ID)
        occurrences[label] += 1
        source = ''.join(node.itertext())
        index = indices[node]
        namespace, _, address = label.partition('_')
        address = [int(part) for part in address.split('.')]
        expected_id = namespace.lower() + '.' + '.'.join(f'{n:02}' for n in address) + f'.occ{occurrences[label]:02}'
        need(row['id'] == expected_id, 'Source address or occurrence changed')
        need(row['location'] == {'source_namespace': namespace, 'source_address': address,
                                'chapter': address[0]}, 'Source address collapsed')
        need(row['source_text'] == source and row['text'] == ' '.join(source.split()), 'Source text altered')
        need(row['source_fragments'] == [{'body_element_index': index, 'text_start': 0,
            'text_end': len(source), 'text': source}], 'Parent extent or provenance changed')
        need(row['source_occurrence'] == occurrences[label] and row['source_occurrence_count'] == counts[label], 'Repeated labels overwritten')
        need(row['source_segments'] == [{'source_ref': n.get(XML_ID), 'text': ''.join(n.itertext())}
            for n in node.findall('t:l', NS)], 'Nested source segments lost or altered')
        for key in ('source_id', 'work_id', 'license', 'license_url'):
            need(row[key] == w[key], 'Wrong Khilani source identity or rights')
        need(row['source_path'] == w['path'] and row['source_url'] == w['url']
             and row['source_sha256'] == w['sha256'], 'Wrong Khilani provenance')
        need(row['reading_status'] == 'unstarted', 'Acquisition invents reading')
        accounted[index, 'itertext'] = source
        for item in row['related_source_material']:
            i = item['body_element_index']
            slot = item['source_slot']
            key = i, slot
            need(key not in accounted and key in expected_material, 'Duplicate or unrecognized ancillary material')
            value = expected_material[key]
            need(item['text'] == value and item['text_start'] == 0
                 and item['text_end'] == len(value), 'Ancillary text lost')
            need(item['source_order'] == positions[key], 'Ancillary source order changed')
            tag = nodes[i].tag.rsplit('}', 1)[-1]
            need(item['source_ref'] == nodes[i].get(XML_ID)
                 and item['source_element_tag'] == tag, 'Ancillary source label or element changed')
            if slot == 'itertext':
                expected_class = 'source_heading' if tag == 'head' else 'unlabelled_source_material'
            elif slot == 'tail':
                expected_class = 'source_tail_outside_parent_block'
            else:
                expected_class = 'source_line_outside_parent_block' if tag == 'l' else 'source_text_outside_parent_block'
            need(item['classification'] == expected_class and item['note'], 'Ancillary source status changed')
            need(row['id'] == attachment[key], 'Ancillary navigation attachment changed')
            accounted[key] = value
            material_entries.append({**item, 'attached_to': row['id']})
    need(set(expected_material) <= set(accounted), 'Source ancillary span omitted')

    audit = json.loads((root / 'data/khilani-import-audit.json').read_text())
    need(audit['schema_version'] == 2 and audit['source_id'] == w['source_id']
         and audit['source_sha256'] == w['sha256'], 'Wrong Khilani audit identity')
    for span in audit['outside_formatting_spans']:
        key = span['body_element_index'], span['source_slot']
        need(key not in accounted and key in formatting_outside, 'Duplicate or unrecognized formatting span')
        value = formatting_outside[key]
        need(span['text'] == value and span['text_start'] == 0
             and span['text_end'] == len(value) and span['source_order'] == positions[key], 'Formatting span changed')
        accounted[key] = value
    need(set(accounted) == set(order), 'Source body span omitted or counted twice')
    reconstructed = ''.join(accounted[key] for key in order)
    need(reconstructed == ''.join(body.itertext()), 'Khilani body reconstruction is not lossless')
    need(audit['body_characters'] == len(reconstructed) == 94060, 'Stale body character audit')
    need(audit['body_span_count'] == len(order) == 1357, 'Stale body span audit')
    need(audit['body_text_sha256'] == hashlib.sha256(reconstructed.encode('utf-8')).hexdigest(), 'Stale body text hash')
    need(audit['source_blocks'] == len(selected), 'Stale source block audit')
    need(audit['labelled_parent_records'] == len(rows) and audit['distinct_parent_labels'] == len(counts), 'Stale Khilani audit')
    need(audit['repeated_parent_labels'] == {k: v for k, v in counts.items() if v > 1}, 'Stale repeated label audit')
    need(audit['namespace_counts'] == {'RvKh': 584, 'KhKh': 20}, 'Appendix and main text conflated')
    need(audit['parent_address_depth_counts'] == {'2': 20, '3': 582, '4': 2}, 'Extended source addresses lost')
    need(audit['extended_parent_labels'] == ['RvKh_2.14.9.1', 'RvKh_2.14.9.2'], 'Extended source labels changed')
    material_entries.sort(key=lambda item: item['source_order'])
    need(audit['ancillary_blocks'] == material_entries and len(material_entries) == 67, 'Stale ancillary inventory')
    need(audit['outside_text_spans'] == len(meaningful_outside)
         and audit['outside_text_characters'] == sum(map(len, meaningful_outside.values())), 'Stale outside text audit')
    need(len(audit['outside_formatting_spans']) == len(formatting_outside) == 686, 'Stale formatting inventory')
    need(audit['reading_records_added'] == 0, 'Wrong reading count')
    return {'source_records': len(rows), 'distinct_labels': len(counts),
            'repeated_extra_occurrences': sum(v-1 for v in counts.values()),
            'ancillary_blocks': len(material_entries), 'outside_text_spans': len(meaningful_outside),
            'outside_text_characters': sum(map(len, meaningful_outside.values())),
            'outside_formatting_spans': len(formatting_outside),
            'body_characters_reconstructed': len(reconstructed), 'reading_records_added': 0}


if __name__ == '__main__':
    print(json.dumps(validate_khilani(), indent=2))
