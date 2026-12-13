#!/usr/bin/env python3
"""Audit the pinned Taittiriya encoding without changing any source or display text.

Only the audit JSON is written. Research findings are explicit constants, while
all corpus counts, positions, contexts and source-fragment checks are recomputed.
The optional evidence directory verifies separately downloaded research files.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = 'corpus/vendor/wikisource/samhitas/taittiriya-accented-01.json'
SOURCE_SHA256 = '618858489abf2539cfb9959762d9af331a8fabebfcc64fa90882a3acbafc8013'
NORMALIZED_PATH = 'corpus/normalized/taittiriya-samhita.jsonl'
OUTPUT_PATH = 'data/taittiriya-glyph-audit.json'

EVIDENCE = [
    {'id': 'wiki-history-13404', 'kind': 'page_revision_history',
     'url': 'https://sa.wikisource.org/w/api.php?action=query&format=json&prop=revisions&pageids=13404&rvprop=ids%7Ctimestamp%7Cuser%7Ccomment%7Csize&rvlimit=50',
     'inspection_file': 'history-13404.json', 'bytes': 2128,
     'sha256': '88c5884a932ef45aa55a98b7f16ad98870e00275c510e6c14b0ec12eb03b7289'},
    {'id': 'wiki-history-13405', 'kind': 'page_revision_history',
     'url': 'https://sa.wikisource.org/w/api.php?action=query&format=json&prop=revisions&pageids=13405&rvprop=ids%7Ctimestamp%7Cuser%7Ccomment%7Csize&rvlimit=50',
     'inspection_file': 'history-13405.json', 'bytes': 2130,
     'sha256': 'b4daf55d6269ecbdb9ec345b5ed4a30664938e77109b4566bd455415621ed0b8'},
    {'id': 'wiki-first-revisions', 'kind': 'pinned_initial_wikitext',
     'url': 'https://sa.wikisource.org/w/api.php?action=query&format=json&prop=revisions&revids=39379%7C39381&rvprop=ids%7Ctimestamp%7Ccontent%7Csha1&rvslots=main',
     'inspection_file': 'initial-revisions.json', 'bytes': 4541499,
     'sha256': '0646e1ee6171c1bf80300f3ea0f353d46257d66f1487f1d37833c888ebe4de76'},
    {'id': 'wiki-commoncss', 'kind': 'site_stylesheet_and_talk_page_inspection',
     'url': 'https://sa.wikisource.org/w/index.php?oldid=418762',
     'inspection_file': 'commoncss.json', 'bytes': 29900,
     'sha256': 'e41e96ba292dec2b5da16d6c565992a382616c011827335def423d1150e3ad32',
     'limitation': 'This inspection covers the retrieved Common.css revision and the two absent talk pages. It is not an audit of every historical stylesheet, gadget or browser font.'},
    {'id': 'chandas-designer-page', 'kind': 'font_designer_publication',
     'url': 'http://www.sanskritweb.net/cakram/index.html',
     'inspection_file': 'cakram-index.html', 'bytes': 6946,
     'sha256': 'cd580c439b48d884128eea09896c4d0b5ed57271b2fa48c1b92e72456e7f9477',
     'author': 'Mihail Bayaryn',
     'license_statement': 'Chandas font and the named font project files are released under GNU General Public License.'},
    {'id': 'chandas-encoding-table', 'kind': 'font_designer_encoding_document',
     'url': 'http://www.sanskritweb.net/cakram/chandas-encoding.pdf',
     'inspection_file': 'chandas-encoding.pdf', 'bytes': 119579,
     'sha256': '2998477e2b2d29e20495eaa0d7ec9b7c570ae6edab8d85d746fe999d11ac8153',
     'pages_inspected': [7, 9, 10, 11, 12],
     'inspection': 'Relevant pages extracted and visually rendered. The PDF documents font-specific glyph identities, not a source-specific Unicode migration table.'},
    {'id': 'chandas-font', 'kind': 'font_binary',
     'url': 'http://www.sanskritweb.net/cakram/chandas.ttf',
     'inspection_file': 'cakram-chandas.ttf', 'bytes': 2731536,
     'sha256': 'f1dc30e9f2e768b611a7d3f6ac8cef2a542b1cc21f1b6aeed4bda0d33f66dea4',
     'font_family': 'Chandas', 'internal_name_version': 'Version 1.2',
     'download_page_advertised_version': '1.3',
     'license_metadata': 'GNU General Public License. The font metadata inspected does not state a GPL version or a font embedding exception.',
     'observed_cmap_coverage': ['U+E001', 'U+E007', 'U+F131', 'U+F156', 'U+F176', 'U+F184', 'U+F185', 'U+F1A2'],
     'limitation': 'None of these eight PUA entries has a standard Unicode code point sharing its cmap glyph name in this font.'},
    {'id': 'chandas-volt-project', 'kind': 'font_source_project',
     'url': 'http://www.sanskritweb.net/cakram/chandas-volt.zip',
     'inspection_file': 'chandas-volt.zip', 'bytes': 81179,
     'sha256': 'f0dafb613ae456ebf4b387a9878aee690cf44c4599d49e25ee2b1feecaf4f925',
     'archive_files': ['chandas1-2.vtp']},
    {'id': 'itranslator2003-manual', 'kind': 'font_producer_technical_manual',
     'author': 'Ulrich Stiehl',
     'url': 'http://www.sanskritweb.net/itrans/itmanual2003.pdf',
     'inspection_file': 'itmanual2003.pdf', 'bytes': 1944067,
     'sha256': 'fb59d873039c22c922def1a791029fda2e676893aae427fba97196882039dc3b',
     'pages_inspected': [25, 131, 132],
     'inspection': 'The manual documents E001 and E007 and compares their Sanskrit 2003 and Chandas forms. Page 131 was visually checked.'},
    {'id': 'unicode17-nameslist', 'kind': 'unicode_consortium_character_database',
     'url': 'https://www.unicode.org/Public/17.0.0/ucd/NamesList.txt',
     'inspection_file': 'unicode17-NamesList.txt', 'bytes': 2061500,
     'sha256': '0dcedcb47ab03d71bdd6864dd6224508c5722c9556786b1c65c8d7296cad3af4',
     'entries_inspected': ['U+0951', 'U+0952', 'U+1CDA', 'U+1CF2', 'U+1CF5', 'U+A8F3', 'U+A8F5']}
]

PROFILE = {
    'U+E001': {'documented_font_identity': 'Spacing candrabindu-virama',
               'evidence': ['itranslator2003-manual'], 'document_pages': [25, 131],
               'conditional_unicode_candidate': ['U+A8F3'],
               'candidate_name': 'DEVANAGARI SIGN CANDRABINDU VIRAMA',
               'encoding_confidence': 'high_if_the_documented_font_profile_is_applicable',
               'limitation': 'The same PUA code occurs in damaged Latin metadata, so the proposed Sanskrit display mapping must not be applied blindly to all page text.'},
    'U+E007': {'documented_font_identity': 'Centered floating single svarita',
               'evidence': ['itranslator2003-manual'], 'document_pages': [25, 131],
               'conditional_unicode_candidate': ['U+0951'],
               'candidate_name': 'DEVANAGARI STRESS SIGN UDATTA, also used for Vedic svarita',
               'encoding_confidence': 'high_for_sign_identity_if_the_documented_font_profile_is_applicable',
               'limitation': 'Modern combining-mark positioning can differ from the old centered floating form. No source letter is inferred.'},
    'U+F131': {'documented_font_identity': 'Chandas table labels this jihvamuliya',
               'evidence': ['chandas-encoding-table'], 'document_pages': [7],
               'conditional_unicode_candidate': None,
               'encoding_confidence': 'documented_font_label_but_source_context_conflict',
               'limitation': 'All 30 primary occurrences precede pa in this witness. That conflicts with a blind semantic conversion to a sign specifically for a velar fricative. No visarga, ardhavisarga, jihvamuliya or upadhmaniya replacement is adopted.'},
    'U+F156': {'documented_font_identity': 'Chandas Vedic anusvara variant 4',
               'evidence': ['chandas-encoding-table'], 'document_pages': [9],
               'conditional_unicode_candidate': None,
               'encoding_confidence': 'documented_font_glyph_only',
               'limitation': 'A source-specific modern Unicode crosswalk has not been established. Do not flatten this distinct glyph to an ordinary anusvara or to E001.'},
    'U+F176': {'documented_font_identity': 'Chandas Vedic svarita variant 1, drawn as two vertical strokes above',
               'evidence': ['chandas-encoding-table'], 'document_pages': [10],
               'conditional_unicode_candidate': ['U+1CDA'],
               'candidate_name': 'VEDIC TONE DOUBLE SVARITA',
               'encoding_confidence': 'high_for_sign_identity_if_the_documented_font_profile_is_applicable',
               'limitation': 'The crosswalk combines the designer glyph chart with the Unicode sign definition. It is not an explicit migration table for these Wikisource revisions. The code also occurs in damaged Latin metadata.'},
    'U+F184': {'documented_font_identity': 'Chandas kampa variant 1',
               'evidence': ['chandas-encoding-table'], 'document_pages': [11],
               'conditional_unicode_candidate': None,
               'encoding_confidence': 'documented_font_glyph_only',
               'limitation': 'Two occurrences are in primary wording and 42 are in damaged Latin metadata. No universal replacement by a digit or a Sanskrit accent is safe.'},
    'U+F185': {'documented_font_identity': 'Chandas kampa variant 2',
               'evidence': ['chandas-encoding-table'], 'document_pages': [11],
               'conditional_unicode_candidate': None,
               'encoding_confidence': 'documented_font_glyph_only',
               'limitation': 'The chart shows a composite sign. No decomposition into digit and accent sequence is adopted without a source-specific migration decision.'},
    'U+F1A2': {'documented_font_identity': 'Additional anudatta in Chandas',
               'evidence': ['chandas-encoding-table'], 'document_pages': [12],
               'conditional_unicode_candidate': None,
               'encoding_confidence': 'documented_font_glyph_but_no_Sanskrit_occurrence_in_this_witness',
               'limitation': 'All 14 occurrences belong to damaged Latin metadata. Applying a Sanskrit accent substitution there would conceal the corruption.'}
}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def is_pua(char):
    value = ord(char)
    return 0xE000 <= value <= 0xF8FF or 0xF0000 <= value <= 0xFFFFD or 0x100000 <= value <= 0x10FFFD


def codepoint(char):
    return f'U+{ord(char):04X}'


def build_audit(root=ROOT):
    root = Path(root)
    raw = (root / SOURCE_PATH).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == SOURCE_SHA256, 'Pinned Taittiriya response changed')
    response = json.loads(raw)
    pages = response['query']['pages']
    if isinstance(pages, list):
        pages = {str(page['pageid']): page for page in pages}
    page_text = {int(key): value['revisions'][0]['slots']['main']['*'] for key, value in pages.items()}
    page_revisions = {int(key): value['revisions'][0]['revid'] for key, value in pages.items()}
    need(page_revisions == {13404: 417990, 13405: 417991}, 'Unexpected Taittiriya revisions')
    normalized_raw = (root / NORMALIZED_PATH).read_bytes()
    rows = [json.loads(line) for line in normalized_raw.splitlines()]
    need(len(rows) == 2198 and len({r['id'] for r in rows}) == 2198, 'Unexpected primary record inventory')

    owned = {}
    primary_counts, metadata_counts = Counter(), Counter()
    primary_ids = defaultdict(set)
    metadata_ids = defaultdict(set)
    examples = defaultdict(lambda: {'primary': [], 'metadata': []})
    metadata_count = 0
    latin_metadata = []
    f131_following = Counter()
    for row in rows:
        units = [('primary', row['id'], row['source_fragments'])]
        for ordinal, material in enumerate(row.get('related_source_material', []), 1):
            need(material['classification'] == 'source_recitation_metadata', 'Unexpected related-material class')
            metadata_count += 1
            unit_id = row['id'] + f'#metadata-{ordinal}'
            fragments = material['source_fragments']
            units.append(('metadata', unit_id, fragments))
            text = ''.join(fragment['text'] for fragment in fragments)
            if re.search(r'[A-Za-z]{2,}', text):
                latin_metadata.append({'attached_to': row['id'], 'metadata_id': unit_id,
                                       'source_label': text.splitlines()[0], 'source_text': text,
                                       'source_pageid': fragments[0]['source_pageid'],
                                       'text_start': fragments[0]['text_start'],
                                       'text_end': fragments[-1]['text_end'],
                                       'status': 'mixed_Latin_and_legacy_glyphs_preserved_without_repair'})
        for kind, unit_id, fragments in units:
            for fragment in fragments:
                pid, start, end = fragment['source_pageid'], fragment['text_start'], fragment['text_end']
                text = fragment['text']
                need(fragment['source_path'] == SOURCE_PATH and fragment['source_sha256'] == SOURCE_SHA256,
                     'Wrong glyph fragment provenance')
                need(fragment['source_revid'] == page_revisions[pid], 'Wrong glyph fragment revision')
                need(page_text[pid][start:end] == text, 'Glyph fragment no longer matches pinned text')
                for offset, char in enumerate(text):
                    if not is_pua(char):
                        continue
                    position = pid, start + offset
                    need(position not in owned, 'Private-use source position counted twice')
                    owned[position] = unit_id
                    cp = codepoint(char)
                    (primary_counts if kind == 'primary' else metadata_counts)[cp] += 1
                    (primary_ids if kind == 'primary' else metadata_ids)[cp].add(unit_id)
                    if len(examples[cp][kind]) < 4:
                        examples[cp][kind].append({'record_id': row['id'], 'unit_id': unit_id,
                                                  'source_pageid': pid, 'source_revid': page_revisions[pid],
                                                  'source_offset': start + offset,
                                                  'before': text[max(0, offset-35):offset],
                                                  'glyph': char, 'after': text[offset+1:offset+36]})
                    if kind == 'primary' and cp == 'U+F131':
                        following = re.search('[\u0905-\u0939]', text[offset+1:offset+26])
                        f131_following[following[0] if following else '(none within 25 code points)'] += 1

    positions = defaultdict(lambda: defaultdict(list))
    expected = set()
    for pid, text in page_text.items():
        for offset, char in enumerate(text):
            if is_pua(char):
                positions[codepoint(char)][str(pid)].append(offset)
                expected.add((pid, offset))
    need(set(owned) == expected, 'Unaccounted or duplicated private-use source positions')
    need(set(positions) == set(PROFILE), 'Private-use glyph inventory changed')
    need(metadata_count == 726 and len(latin_metadata) == 14, 'Metadata inventory changed')
    affected = [row['id'] for row in rows if any(is_pua(char) for char in row['source_text'])]
    need(len(affected) == 2037 and len(expected) == 8019, 'Pinned glyph counts changed')
    inventory = []
    for cp in sorted(positions):
        inventory.append({'codepoint': cp, 'unicode_character_category': 'Co, private use',
                          'source_occurrences': sum(len(v) for v in positions[cp].values()),
                          'primary_occurrences': primary_counts[cp],
                          'metadata_occurrences': metadata_counts[cp],
                          'primary_records_affected': len(primary_ids[cp]),
                          'metadata_blocks_affected': len(metadata_ids[cp]),
                          'source_positions_by_page': dict(positions[cp]),
                          'primary_record_ids': sorted(primary_ids[cp]),
                          'examples': examples[cp], 'encoding_research': PROFILE[cp]})

    hypothetical = {'U+E001', 'U+E007', 'U+F176'}
    residual = [row['id'] for row in rows
                if any(is_pua(char) and codepoint(char) not in hypothetical for char in row['source_text'])]
    return {
        'schema_version': 1, 'as_of': '2026-12-13', 'source_id': 'wikisource-taittiriya-accented',
        'work_id': 'taittiriya-samhita', 'source_path': SOURCE_PATH, 'source_sha256': SOURCE_SHA256,
        'normalized_path': NORMALIZED_PATH, 'normalized_sha256': hashlib.sha256(normalized_raw).hexdigest(),
        'source_pages': [{'pageid': int(pid), 'title': page['title'],
                          'revid': page['revisions'][0]['revid'],
                          'url': 'https://sa.wikisource.org/w/index.php?oldid=' + str(page['revisions'][0]['revid'])}
                         for pid, page in sorted(pages.items())],
        'scope': 'All private-use Unicode occurrences in the two pinned wikitext pages, including all primary and related recitation-metadata source fragments. No text, display or reading status is changed.',
        'counts': {'primary_records': len(rows), 'primary_records_with_pua': len(affected),
                   'primary_records_without_pua': len(rows)-len(affected),
                   'metadata_blocks': metadata_count, 'distinct_pua_codepoints': len(inventory),
                   'all_source_pua_occurrences': len(expected),
                   'primary_pua_occurrences': sum(primary_counts.values()),
                   'metadata_pua_occurrences': sum(metadata_counts.values()),
                   'unaccounted_pua_occurrences': 0, 'mixed_Latin_metadata_blocks': len(latin_metadata)},
        'glyph_inventory': inventory,
        'source_history': {
            'earliest_revisions': [{'pageid': 13404, 'revid': 39379, 'timestamp': '2015-05-05T00:45:00Z'},
                                  {'pageid': 13405, 'revid': 39381, 'timestamp': '2015-05-05T00:47:37Z'}],
            'observed_pua_change_between_initial_and_selected_revisions': False,
            'initial_and_selected_font_declaration_found': False,
            'observed_initial_wikitext_source_attribution_found': False,
            'current_commoncss_chandas_or_sanskrit2003_declaration_found': False,
            'talk_pages_exist_at_inspection': False,
            'limitation': 'The earliest available revisions already contain the private-use codes and damaged Latin labels. The source font and the upstream conversion process remain unproven.'},
        'source_context_conflicts': {'U+F131_primary_next_devanagari_letter_within_25_codepoints': dict(f131_following)},
        'mixed_Latin_metadata': latin_metadata,
        'encoding_profile_assessment': {
            'candidate_profile': 'Legacy Chandas with Sanskrit 2003 compatibility characters',
            'font_mapping_documentation': 'Attributable designer chart, producer manual and font binary inspected',
            'witness_uses_this_profile': 'inferred_candidate_not_established_by_source_declaration',
            'accepted_display_mappings': [],
            'applied_substitutions': 0,
            'conditional_mapping_candidates': {cp: PROFILE[cp]['conditional_unicode_candidate'] for cp in sorted(hypothetical)},
            'condition': 'These are documented sign-equivalence candidates for an explicitly labelled Chandas interpretation, not verified repairs to the Wikisource witness. First establish the upstream font/converter or obtain independent source-specific glyph collation. Exclude mixed Latin metadata.',
            'hypothetical_primary_effect_only': {
                'mapped_occurrences': sum(primary_counts[cp] for cp in hypothetical),
                'additional_records_without_pua': len(affected)-len(residual),
                'records_still_with_pua': len(residual),
                'status': 'calculation_only_not_a_resolution_or_reading_claim'}},
        'research_evidence': EVIDENCE,
        'reproduction': {'command': 'python3 scripts/audit_taittiriya_glyphs.py --check',
                         'position_unit': 'zero-based Unicode code point offsets in the pinned wikitext string',
                         'checks': ['raw response SHA-256', 'selected revision IDs', 'exact fragment slices',
                                    'every PUA position owned once', 'primary and metadata counts separated',
                                    'deterministic JSON rebuild'],
                         'external_evidence': 'Research files are inspection inputs outside the corpus. Their recorded hashes can optionally be checked with --evidence-dir.'},
        'next_steps': [
            'Recover the originating HTML, document or conversion script matching the 2015 wikitext, including its fonts and mixed Latin template labels. Textual resemblance alone does not prove origin.',
            'Collate every rare glyph and samples of both dominant glyphs against that same source. In particular resolve F131 before pa and the distinct F156 anusvara form.',
            'If the font profile is established, retain source_text unchanged and put any display transformation in an explicitly versioned, reversible layer with source offsets and a named profile.',
            'A Chandas-font preview can be an explicitly experimental rendering aid. It must retain the source encoding warning and must not certify textual correctness. Pin the exact font bytes and satisfy the font licence before distribution.'
        ]
    }


def verify_external_evidence(directory):
    directory = Path(directory)
    for item in EVIDENCE:
        path = directory / item['inspection_file']
        raw = path.read_bytes()
        need(len(raw) == item['bytes'] and hashlib.sha256(raw).hexdigest() == item['sha256'],
             'Changed research evidence: ' + item['id'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify the committed audit without writing files')
    parser.add_argument('--evidence-dir', type=Path, help='Optionally verify the downloaded research evidence hashes')
    args = parser.parse_args()
    if args.evidence_dir:
        verify_external_evidence(args.evidence_dir)
    audit = build_audit()
    text = json.dumps(audit, ensure_ascii=False, indent=2) + '\n'
    output = ROOT / OUTPUT_PATH
    if args.check:
        need(output.read_text(encoding='utf-8') == text, 'Taittiriya glyph audit is stale')
    else:
        output.write_text(text, encoding='utf-8')
    print(json.dumps({'mode': 'checked' if args.check else 'written', **audit['counts'],
                      'accepted_display_mappings': 0, 'source_substitutions': 0}, ensure_ascii=False))


if __name__ == '__main__':
    main()
