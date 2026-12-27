#!/usr/bin/env python3
"""Read-only segmental collation of reading aids against the two acquired TSVs.

Run from any directory. Optional positional arguments select reading JSON files.
The default checks every rv-*.json packet. JSON evidence goes to stdout. Exit 1
means an unresolved mismatch or a declared adjustment that no longer applies.

Read GRETIL directly by identifier. Report actual differences separately from
the verification of historical declarations. A missing reference is an error.

This does not establish pitch-accent equivalence, manuscript independence, or
grammatical correctness. No source or reading file is modified. Accents are
removed only on vowel graphemes, so the acute that makes ś remains intact.
Nasal signs, aspirate spellings, recitation numerals, and inserted consonants
are never globally collapsed. Any such comparison is explicit and local.
"""

import argparse
import difflib
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path
from reading_quality import source_for, reference_text, reading_status

ROOT = Path(__file__).resolve().parents[1]
VOWELS = dict(zip('अआइईउऊऋॠऌएऐओऔ', ['a','ā','i','ī','u','ū','ṛ','ṝ','ḷ','e','ai','o','au']))
CONS = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ',
                ['k','kh','g','gh','ṅ','c','ch','j','jh','ñ','ṭ','ṭh','ḍ','ḍh','ṇ','t','th','d','dh','n','p','ph','b','bh','m','y','r','l','v','ś','ṣ','s','h','ḷ']))
MATRA = dict(zip('ािीुूृॄॢेैोौ', ['ā','i','ī','u','ū','ṛ','ṝ','ḷ','e','ai','o','au']))
SPECIAL = {'ं':'ṃ','ँ':'m̐','ः':'ḥ','ऽ':"'",'।':'|','॥':'||'}


def strip_pitch(text):
    clusters = []
    for char in unicodedata.normalize('NFD', text):
        if unicodedata.combining(char) and clusters:
            clusters[-1] += char
        else:
            clusters.append(char)
    result = []
    for cluster in clusters:
        base = cluster[0]
        vowel = base in 'aAiIuUeEoO' or (base in 'rRlL' and any(c in cluster for c in '\u0323\u0325'))
        if vowel:
            cluster = cluster.replace('\u0301', '').replace('\u0300', '')
        result.append(cluster)
    normalized = unicodedata.normalize('NFC', ''.join(result))
    normalized = normalized.replace('r\u0325', 'ṛ').replace('R\u0325', 'Ṛ').replace('ṁ', 'ṃ')
    return unicodedata.normalize('NFC', normalized)


def from_deva(text):
    text = text.replace('\u0951', '').replace('\u0952', '')
    result, index = [], 0
    while index < len(text):
        char = text[index]
        if char in CONS:
            result.append(CONS[char])
            if index + 1 < len(text) and text[index+1] == '्':
                index += 1
            elif index + 1 < len(text) and text[index+1] in MATRA:
                result.append(MATRA[text[index+1]])
                index += 1
            else:
                result.append('a')
        elif char in VOWELS:
            result.append(VOWELS[char])
        else:
            result.append(SPECIAL.get(char, char))
        index += 1
    return ''.join(result)


def continuous(text):
    return re.sub(r'[\s|।॥-]', '', strip_pitch(text)).replace('’', "'")


# Earlier packets describe these differences in prose. These exact local
# substitutions make those declarations reproducible without rewriting them.
LEGACY = {
    ('rv.01.001.02', 'aufrecht'): [('devām̐','devāṃ','Declared candrabindu versus anusvāra notation.')],
    ('rv.01.001.02', 'eichler'): [('devām̐','devāṃ','Declared candrabindu versus anusvāra notation.')],
    ('rv.01.001.04', 'aufrecht'): [('gachati','gacchati','Declared ch versus cch notation.')],
    ('rv.01.002.01', 'aufrecht'): [('araṃkṛtāḥ','araṅkṛtāḥ','Declared anusvāra versus homorganic velar nasal.')],
    ('rv.01.002.01', 'eichler'): [('araṃkṛtāḥ','araṅkṛtāḥ','Declared anusvāra versus homorganic velar nasal.'),('teṣāṃpāhi','teṣāmpāhi','Declared anusvāra versus final m before p.')],
    ('rv.01.002.02', 'aufrecht'): [('achā','acchā','Declared ch versus cch notation.')],
    ('rv.01.002.06', 'aufrecht'): [('makṣv.itthā','makṣvitthā','Declared recitation dot omitted only here.')],
    ('rv.01.002.06', 'eichler'): [('makṣvi१tthā','makṣvitthā','Declared numeric recitation sign omitted only here.')],
    ('rv.01.002.08', 'eichler'): [('kratuṃbṛhantam','kratumbṛhantam','Declared anusvāra versus final m before b.')],
}


def read_sources():
    versions, metadata = {}, []
    for name in ('aufrecht', 'eichler'):
        path = ROOT / f'corpus/vendor/vedaweb/rigveda/versions/{name}.csv'
        records, extra = {}, []
        for line_number, line in enumerate(path.read_text().splitlines(), 1):
            fields = line.split('\t')
            if len(fields) < 3:
                raise ValueError(f'{name}:{line_number}: fewer than three TSV fields')
            identifier, label, text = fields[:3]
            if len(fields) != 3:
                extra.append({'source_line':line_number,'passage':identifier,'extra_fields':fields[3:]})
            records.setdefault('rv.' + identifier, []).append({'label':label,'text':text,'source_line':line_number})
        versions[name] = records
        metadata.append({'witness':name,'path':str(path.relative_to(ROOT)),
                         'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'extra_tsv_fields_preserved':extra})
    return versions, metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('readings', nargs='*', type=Path)
    args = parser.parse_args()
    # These guard the material prior defect: deleting every combining acute
    # after NFD would erase the distinction between ś and s.
    checks = {
        'sibilants_distinct': len({continuous('ś'),continuous('ṣ'),continuous('s')}) == 3,
        'decomposed_s_acute_preserved': continuous('s\u0301') == 'ś',
        'vowel_pitch_removed': continuous('śáṣṭi') == 'śaṣṭi',
        'vowel_length_preserved': continuous('ā') != continuous('a'),
        'syllabic_r_pitch_only_removed': continuous('r\u0325\u0301') == 'ṛ',
        'long_syllabic_r_preserved': continuous('r\u0325\u0304\u0301') == 'ṝ',
        'nasal_signs_distinct_without_local_rule': continuous('m̐') != continuous('ṃ'),
        'aspirate_spelling_distinct_without_local_rule': continuous('ch') != continuous('cch'),
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    versions, metadata = read_sources()
    paths = args.readings or sorted((ROOT / 'data/readings').glob('rv-*.json'))
    evidence, errors, legacy = [], [], []
    for path in paths:
        packet = json.loads(path.read_text())
        for verse in packet.get('verses', []):
            vid = verse["id"]
            units, lines = source_for(vid)
            if units != [u.strip() for u in verse.get("padapatha_reference", "").split("|")]:
                errors.append({"passage": vid, "error": "Padapāṭha differs from vendor"})
            reference = reference_text(lines)
            stored = verse.get("samhita_unaccented_reference", "")
            historical = ("rv.01.007.01" <= vid < "rv.05." and reading_status(verse) == "draft"
                          and stored == " ".join(s["text"] for s in versions["aufrecht"][vid]))
            if historical:
                legacy.append(vid)
            elif (not reference or not stored or verse.get("samhita_reference_absent")
                  or continuous(stored) != continuous(reference)):
                errors.append({"passage": vid, "error": "Saṃhitā differs from GRETIL"})
            for name in ('aufrecht','eichler'):
                segments = versions[name].get(verse['id'], [])
                raw = ' '.join(s['text'] for s in segments)
                text = from_deva(raw) if name == 'eichler' else raw
                left, right = continuous(text), continuous(reference)
                # Preserve the direct comparison even when the old packet compared
                # a VedaWeb transcription to itself. Verify its declarations separately.
                direct_match = bool(segments) and left == right
                if historical:
                    right = continuous(stored)
                adjustments = list(LEGACY.get((verse['id'],name), []))
                for difference in verse.get('witness_comparison',{}).get('differences',[]):
                    if isinstance(difference,dict) and difference.get('witness') == name and 'comparison_from' in difference:
                        adjustments.append((difference['comparison_from'],difference['comparison_to'],difference['explanation']))
                applied=[]
                for before, after, reason in adjustments:
                    if before not in left:
                        errors.append({'passage':verse['id'],'witness':name,'error':'declared adjustment not found','comparison_from':before})
                    else:
                        left=left.replace(before,after)
                        applied.append({'from':before,'to':after,'reason':reason})
                # Declared differences are verified by re-deriving the difference
                # set from the two comparable strings and checking that it matches
                # the declaration exactly. Nothing is replayed by string
                # replacement, so a declaration can never hide a further change.
                declared = [row for row in verse.get('witness_comparison',{})
                            .get('declared_differences',[])
                            if row.get('witness') == name]
                derived = []
                matcher = difflib.SequenceMatcher(None, left, right, autojunk=False)
                for tag, i1, i2, j1, j2 in matcher.get_opcodes():
                    if tag == 'equal':
                        continue
                    derived.append({'difference_kind': tag,
                                    'position_in_comparable_text': i1,
                                    'reference_side_characters': right[j1:j2],
                                    'acquired_edition_characters': left[i1:i2]})
                keys = lambda rows: [(r['difference_kind'],
                                      r['position_in_comparable_text'],
                                      r['reference_side_characters'],
                                      r['acquired_edition_characters']) for r in rows]
                verified = sorted(keys(derived)) == sorted(keys(declared))
                if declared and not verified:
                    errors.append({'passage':verse['id'],'witness':name,
                                   'error':'declared differences do not match the re-derived difference set',
                                   'declared':keys(declared),'derived':keys(derived)})
                match = bool(segments) and (left == right or
                                            (bool(declared) and verified))
                row={'passage':verse['id'],'witness':name,'source_lines':[s['source_line'] for s in segments],
                     'segment_labels':[s['label'] for s in segments],
                     'gretil_source_lines':[s['source_line'] for s in lines],
                     'gretil_labels':[s['label'] for s in lines],
                     'direct_gretil_match':direct_match,
                     'packet_reference_basis':'historical_aufrecht' if historical else 'gretil',
                     'packet_declarations_consistent':match,'local_adjustments':applied,
                     'declared_differences_verified':verified,
                     'declared_difference_count':len(declared)}
                if not match:
                    row.update({'normalized_source':left,'normalized_reference':right})
                    errors.append(row)
                evidence.append(row)
    report={'status':'passed' if not errors else 'differences_require_review','normalization_checks':checks,
            'reading_packets':len(paths),'verses':len(evidence)//2,'witness_comparisons':len(evidence),
            'historical_aufrecht_references':len(legacy),
            'direct_gretil_differences':sum(not row['direct_gretil_match'] for row in evidence),
            'source_metadata':metadata,'comparisons':evidence,'unresolved':errors,
            'limits':'Pass verifies packet consistency. Direct GRETIL differences remain visible even for legacy packets. Segmental comparison only. Pitch equivalence, recitation, morphology and independent human review are not certified. Original source bytes are read without modification.'}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
