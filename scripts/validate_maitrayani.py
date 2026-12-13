#!/usr/bin/env python3
"""Independently verify Maitrayani labels, editorial layers and reconstruction."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'t': 'http://www.tei-c.org/ns/1.0'}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def inspect_body(body):
    """Recover ordered source slots with classifications from their ancestors."""
    nodes = list(body.iter())
    index = {node: i for i, node in enumerate(nodes)}
    parents = {child: parent for parent in nodes for child in parent}

    def kind(owner):
        while owner is not None:
            if owner.tag == '{' + NS['t'] + '}head':
                return 'source_heading'
            if owner.tag == '{' + NS['t'] + '}span':
                need(owner.get('style') in {'color: red', 'color: blue'}, 'Unclassified source annotation')
                return {'color: red': 'editorial_note', 'color: blue': 'page_reference'}[owner.get('style')]
            owner = parents.get(owner)
        return 'primary'

    def ordered(node):
        if node.text:
            yield node, 'text', node.text, kind(node)
        for child in node:
            yield from ordered(child)
            if child.tail:
                yield child, 'tail', child.tail, kind(node)

    slots, offset, projected = [], 0, 0
    for node, slot, value, classification in ordered(body):
        item = {'body_element_index': index[node], 'source_slot': slot,
                'start': offset, 'end': offset + len(value),
                'classification': classification, 'text': value}
        if classification == 'primary':
            item['projection_start'] = projected
            projected += len(value)
            item['projection_end'] = projected
        slots.append(item)
        offset += len(value)
    text = ''.join(body.itertext())
    need(''.join(s['text'] for s in slots) == text, 'Independent source traversal is incomplete')
    return text, ''.join(s['text'] for s in slots if s['classification'] == 'primary'), slots


def validate_maitrayani(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / 'data/maitrayani-witness.json').read_text())
    audit = json.loads((root / 'data/maitrayani-import-audit.json').read_text())
    need(audit['work_id'] == manifest['work_id'] == 'maitrayani-samhita', 'Wrong Maitrayani work')
    need([w['version'] for w in manifest['witnesses']] == ['analytic', 'plain'], 'Missing or reordered witness')
    need(audit['structured_records_added'] == 653 and audit['source_views_added'] == 1,
         'Acquisition counts changed')
    need(audit['reading_records_added'] == audit['independent_reviews_added'] == 0,
         'Import invents reading or review progress')
    results = []
    for w, a in zip(manifest['witnesses'], audit['witnesses']):
        for info in w['files']:
            raw = (root / info['path']).read_bytes()
            need(len(raw) == info['bytes'] and hashlib.sha256(raw).hexdigest() == info['sha256'],
                 'Changed Maitrayani vendor bytes: ' + info['path'])
        raw = (root / w['path']).read_bytes()
        tei = ET.fromstring(raw)
        meta = ET.parse(root / w['metadata_path']).getroot()
        values = {node.tag.rsplit('}', 1)[-1]: node.text for node in meta.iter() if node.text}
        need(values['textgridUri'] == w['source_version'] and values['revision'] == '0', 'Changed TextGrid version')
        need(int(values['extent']) == len(raw), 'TextGrid byte extent differs')
        need(values['messageDigestAlgorithm'] == 'md5' and values['messageDigest'] == hashlib.md5(raw).hexdigest(),
             'TextGrid repository fixity does not match captured TEI')
        licences = tei.findall('t:teiHeader/t:fileDesc/t:publicationStmt/t:availability/t:licence', NS)
        need(len(licences) == 1 and licences[0].get('target') == w['license_url']
             == 'https://creativecommons.org/licenses/by-nc-sa/4.0/', 'Source-specific CC licence changed')
        legacy = tei.find('t:teiHeader/t:fileDesc/t:notesStmt/t:note[@type="legacyheader"]', NS)
        need(legacy is not None and 'TITUS' in ''.join(legacy.itertext()), 'Historical rights notice lost')
        body = tei.find('t:text/t:body', NS)
        need(body is not None, 'Missing TEI body')
        text, primary, slots = inspect_body(body)
        markers = list(re.finditer(r'//(?:MS_\d+,\d+\.\d+//)+', primary))
        references = [m.group() for m in re.finditer(r'MS_\d+,\d+\.\d+', primary)]
        counts = Counter(references)
        need(len(markers) == 653 and len(references) == 656 and len(counts) == 654,
             'Pinned address inventory differs')
        need({k: v for k, v in counts.items() if v > 1} == {'MS_2,1.2': 2, 'MS_2,1.3': 2},
             'Repeated address inventory differs')
        ancillary = [s for s in slots if s['classification'] != 'primary']
        need(Counter(s['classification'] for s in ancillary) ==
             Counter({'editorial_note': 351, 'page_reference': 256, 'source_heading': 1}),
             'Editorial note or page-reference inventory differs')
        need(a['source_id'] == w['source_id'] and a['source_sha256'] == w['sha256'], 'Wrong audit source')
        need(a['body_characters'] == len(text) and a['body_text_sha256'] == digest(text), 'Body audit differs')
        need(a['primary_projection_characters'] == len(primary) and a['primary_projection_sha256'] == digest(primary),
             'Primary-projection audit differs')
        need(a['tei_ab_elements'] == len(body.findall('.//t:ab', NS)) == 5540, 'TEI block inventory differs')
        need(a['terminal_address_clusters'] == len(markers) and a['source_label_occurrences'] == len(references)
             and a['distinct_source_labels'] == len(counts), 'Source label audit differs')
        need(a['repeated_source_labels'] == {k: v for k, v in counts.items() if v > 1}, 'Repeated-label audit differs')
        need(a['combined_label_clusters'] == [m.group() for m in markers if m.group().count('MS_') > 1],
             'Combined-label audit differs')
        address_groups = {}
        for ref in references:
            kanda, prapathaka, anuvaka = map(int, re.findall(r'\d+', ref))
            address_groups.setdefault((kanda, prapathaka), set()).add(anuvaka)
        need(a['kanda_prapathaka_counts'] == dict(Counter(str(k) for k, _ in address_groups))
             == {'1': 11, '2': 13, '3': 16, '4': 14}, 'Kanda or prapathaka extent changed')
        need(not a['internal_label_gaps'] and all(numbers == set(range(1, max(numbers) + 1))
             for numbers in address_groups.values()), 'Internal source-label gaps differ')
        need(a['ancillary_counts'] == dict(Counter(s['classification'] for s in ancillary))
             and a['source_slot_count'] == len(slots), 'Source slot audit differs')
        if w['version'] == 'analytic':
            rows = [json.loads(line) for line in (root / a['normalized_path']).read_text().splitlines()]
            need(len(rows) == a['normalized_records'] == 653, 'Missing analytic section record')
            accounted, related, previous = [], [], 0
            primary_slots = {(s['body_element_index'], s['source_slot']): s for s in slots if s['classification'] == 'primary'}
            for index, (row, marker) in enumerate(zip(rows, markers), 1):
                refs = re.findall(r'MS_\d+,\d+\.\d+', marker.group())
                addresses = [list(map(int, re.findall(r'\d+', ref))) for ref in refs]
                need(row['id'] == f'ms.analytic.source{index:04}', 'Source occurrence ID changed')
                need(row['source_labels'] == refs and row['source_ref'] == ' / '.join(refs), 'Combined source labels split or lost')
                need(row['location'] == {'chapter': addresses[0][0], 'section': addresses[0][1], 'source_addresses': addresses},
                     'Source address collapsed')
                need(row['source_projection_span'] == {'start': previous, 'end': marker.end()}, 'Primary projection boundary changed')
                need(row['source_text'] == primary[previous:marker.end()] and
                     row['text'] == ' '.join(primary[previous:marker.start()].split()), 'Primary source changed or editorial note inserted')
                for key in ('work_id', 'source_id', 'license', 'license_url'):
                    need(row[key] == w[key], 'Section source identity or rights changed')
                need(row['source_path'] == w['path'] and row['source_sha256'] == w['sha256']
                     and row['source_url'] == w['url'], 'Section provenance changed')
                need(row['reading_status'] == 'unstarted' and row['independently_reviewed'] is False,
                     'Import invents study progress')
                need(row['unit_kind'] == 'edition_specific_source_section_not_canonical_verse', 'Source sections promoted to verse count')
                source = ''
                for f in row['source_fragments']:
                    slot = primary_slots.get((f['body_element_index'], f['source_slot']))
                    need(slot is not None and slot['start'] <= f['start'] < f['end'] <= slot['end'], 'Invalid source fragment')
                    need(f['text'] == text[f['start']:f['end']], 'Source fragment differs')
                    source += f['text']
                    accounted.append(f)
                need(source == row['source_text'], 'Section source fragments do not reconstruct')
                for item in row['related_source_material']:
                    clean = {k: v for k, v in item.items() if k != 'note'}
                    related.append(clean)
                    accounted.append(item)
                    need(item.get('note'), 'Ancillary attachment lacks qualification')
                previous = marker.end()
            need(sorted(related, key=lambda x: x['start']) == ancillary, 'Editorial or page source material lost or misclassified')
            need(not primary[previous:].strip(), 'Unaccounted trailing primary wording')
            for f in a['unassigned_primary_formatting']:
                need(not f['text'].strip() and f['text'] == text[f['start']:f['end']], 'Trailing format is not source-exact')
                accounted.append(f)
            cursor = 0
            for item in sorted(accounted, key=lambda x: x['start']):
                need(item['start'] == cursor and item['end'] > cursor, 'Source body gap or overlap')
                need(item['text'] == text[item['start']:item['end']], 'Body reconstruction changed wording')
                cursor = item['end']
            need(cursor == len(text), 'Source body reconstruction incomplete')
        else:
            views = [json.loads(line) for line in (root / a['source_view_path']).read_text().splitlines()]
            need(len(views) == 1, 'Plain source-view inventory differs')
            v = views[0]
            need(v['id'] == a['source_view_id'] == 'sourceview.maitrayani.plain', 'Plain source-view ID changed')
            need(v['source_text'] == text and v['source_span'] == {'start': 0, 'end': len(text)}, 'Plain source body lost')
            need(v['text'] == '\n'.join(line.strip() for line in primary.splitlines() if line.strip()), 'Plain display includes removed editorial layers or changed words')
            need(v['related_source_material'] == ancillary, 'Plain ancillary material differs')
            need(v['counts_as_structured_passage'] is False and v['counts_as_read'] is False
                 and v['independently_reviewed'] is False, 'Plain parallel inflates source or reading count')
            for key in ('work_id', 'source_id', 'license', 'license_url'):
                need(v[key] == w[key], 'Plain source identity or rights changed')
            need(v['source_path'] == w['path'] and v['source_sha256'] == w['sha256']
                 and v['source_url'] == w['url'] and v['source_version'] == w['source_version'], 'Plain provenance changed')
        results.append({'version': w['version'], 'body_characters_preserved': len(text),
                        'source_address_clusters': len(markers), 'source_label_occurrences': len(references)})
    return {'maitrayani_witnesses': results, 'analytic_source_sections': 653,
            'plain_source_views': 1, 'reading_records_added': 0}


if __name__ == '__main__':
    print(json.dumps(validate_maitrayani(), ensure_ascii=False, indent=2))
