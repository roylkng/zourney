#!/usr/bin/env python3
"""Expose pinned Kāṭhaka chapter sources without inventing verse segmentation."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from import_source_views import display_text

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / 'data/kathaka-witness.json').read_text())
    rows, audit = [], []
    for page in manifest['pages']:
        raw = (ROOT / page['path']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != page['sha256']:
            raise ValueError('Kāṭhaka source bytes changed')
        revision = json.loads(raw)['query']['pages'][str(page['page_id'])]['revisions'][0]
        if revision['revid'] != page['revision_id']:
            raise ValueError('Pinned Kāṭhaka revision changed')
        source = revision['slots']['main']['*']
        poems = list(re.finditer(r'<poem\b[^>]*>(.*?)</poem\s*>', source, re.S | re.I))
        if not poems:
            raise ValueError('Kāṭhaka page has no inspected text boundary')
        start, end = poems[0].start(1), poems[-1].end(1)
        selected = source[start:end]
        text = display_text(selected, retain_references=True)
        suffix = page['canonical_title'].split('/')[-1]
        number = int(suffix.split()[-1])
        section = 'sthanaka' if suffix.startswith('स्थानकम्') else 'vacana'
        identifier = f'sourceview.kathaka.{section}.{number:02}'
        warnings = ['Unaccented community transcription. Printed edition, accuracy and historical completeness are not independently verified.',
                    'One source-page view is not one mantra. Source headings, numbering and colophons are retained.',
                    'No Sanskrit spelling, punctuation or apparent transcription defect has been corrected.']
        if len(poems) > 1:
            warnings.append('Both poem blocks and the intervening material are retained in source order.')
        if section == 'sthanaka' and number == 13:
            warnings.append('The source colophon spells काइके where neighbouring pages have काठके. Identity uses the pinned index, title, section number and Charaka colophon together. The spelling is retained.')
        view_type = 'scope_unresolved' if re.search(r'\{\{|<ref\b|</?(?:span|poem|div)\b', text, re.I) else 'primary_text_block'
        if view_type == 'scope_unresolved':
            warnings.append('A source annotation template remains unresolved inside this view. Its text is visible but must not be treated as uniformly primary wording before separation.')
        row = {'id': identifier, 'work_id': manifest['work_id'], 'source_id': manifest['source_id'],
               'reference': 'Kāṭhaka Saṃhitā, unaccented · ' + ('sthānaka ' if section == 'sthanaka' else 'Aśvamedha vacana ') + str(number),
               'script': 'Devanagari', 'text': text, 'source_text': selected,
               'source_span': {'start': start, 'end': end}, 'source_path': page['path'],
               'source_sha256': page['sha256'], 'source_url': page['url'],
               'source_revision_id': page['revision_id'], 'source_page_id': page['page_id'],
               'source_order': page['order'], 'source_section': section, 'source_section_number': number,
               'view_type': view_type, 'text_type': 'primary_with_ancillary_material',
               'unit_kind': 'whole_source_view_not_canonical_passage',
               'counts_as_structured_passage': False, 'counts_as_read': False, 'independently_reviewed': False,
               'identity_status': 'pinned_index_title_and_internal_charaka_colophon',
               'primary_presence_confidence': 'provisional_high',
               'source_edition_status': 'community_transcription_print_edition_unverified',
               'license': manifest['license'], 'license_url': manifest['license_url'],
               'source_annotations': [], 'source_warnings': warnings,
               'source_notes': ['The 53 views follow every link in the pinned index: 40 sthānaka and 13 Aśvamedha vacana sections. Source presence is separate from study.',
                                'Exact revisions and contributor-history attribution are retained in data/kathaka-witness.json.'],
               'related_source_material': [{'classification': 'source_heading_and_navigation_before_body', 'text': source[:start]},
                                          {'classification': 'source_markup_and_footer_after_body', 'text': source[end:]}]}
        rows.append(row)
        parts = [(0, start, 'source_heading_and_navigation'), (start, end, 'selected_source_body'), (end, len(source), 'source_footer')]
        audit.append({'view_id': identifier, 'source_page_id': page['page_id'], 'source_revision_id': page['revision_id'],
            'source_chars': len(source), 'source_projection_sha256': hashlib.sha256(source.encode()).hexdigest(),
            'poem_blocks': len(poems), 'partition': [{'start': a, 'end': b, 'kind': kind,
                'sha256': hashlib.sha256(source[a:b].encode()).hexdigest()} for a,b,kind in parts if b>a]})
    (ROOT / 'corpus/source-views/kathaka-source-views.jsonl').write_text(''.join(json.dumps(row,ensure_ascii=False,separators=(',',':'))+'\n' for row in rows))
    report = {'schema_version': 1, 'source_id': manifest['source_id'], 'source_pages': len(rows),
              'section_counts': dict(Counter(row['source_section'] for row in rows)),
              'view_types': dict(Counter(row['view_type'] for row in rows)), 'views': audit,
              'structured_passages_added': 0, 'reading_records_added': 0}
    (ROOT / 'data/kathaka-source-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='views'}))


if __name__ == '__main__':
    main()
