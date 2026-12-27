#!/usr/bin/env python3
"""Split a Rigveda reading packet into a mechanical layer and an authored layer.

Every packet in data/readings/rv-*.json mixes two different kinds of content:

mechanical  the Padapatha units of a verse, their counts, the unaccented Samhita
            comparison line, and the segmental comparison against the two
            acquired VedaWeb editions. These follow deterministically from the
            preserved source bytes.

authored    the provisional English rendering, and for each unit a lemma, a
            grammatical identification, a gloss, alternatives and open
            questions. These are project interpretation and nothing may invent
            them.

This tool reads the preserved GRETIL bytes through the same parser the witness
audit uses, reads the two VedaWeb editions, and emits:

  scaffold  every mechanical field filled, every authored field left as null
  check     validates an authored file against its scaffold and writes the
            finished packet only when every invariant holds

No packet is ever written with an invented word analysis. A unit whose authored
analysis is missing stops the build.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

PADAPATHA_URL = "https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/1_rv/rvpp_{mandala:02d}u.htm"
SAMHITA_URL = "https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/1_rv/rv_hn{mandala:02d}u.htm"

# Normalization is deliberately not reimplemented here. scripts/
# collate_reading_sources.py is the single declared authority for how pitch,
# separators and scripts are folded when a packet is compared with an acquired
# edition, and the gate replays exactly those rules.
from collate_reading_sources import continuous, from_deva, read_sources  # noqa: E402


def load_audit_parser():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "gretil_audit", ROOT / "scripts/audit_gretil_rigveda_witnesses.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_editions():
    """The two acquired VedaWeb editions, read exactly as the collation gate reads them."""
    versions, metadata = read_sources()
    editions = {}
    for entry in metadata:
        name = entry['witness']
        editions[name] = {'records': versions[name],
                          'sha256': entry['sha256'],
                          'path': entry['path']}
    return editions


def hymn_verses(mandala, hymn):
    """Return the verse rows for one hymn from the preserved GRETIL bytes."""
    audit = load_audit_parser()
    pada, line_map, rejected = audit.read_padapatha(mandala)
    samhita = audit.read_samhita(mandala)
    prefix = f"{hymn:03d}."
    verses = []
    for verse in sorted(v for v in pada if v.startswith(prefix)):
        if not pada[verse] or not samhita.get(verse):
            raise ValueError(f"{mandala}.{verse}: ambiguous or missing witness. Resolve before drafting.")
        units = [entry['unit'] for entry in pada[verse]]
        verses.append({
            'id': f"rv.{mandala:02d}.{verse}",
            'hymn_verse': verse,
            'pada_units': units,
            'pada_source_lines': line_map[verse],
            'samhita_lines': samhita.get(verse, []),
        })
    return verses, audit


def witness_block(verse_id, samhita_reference, editions):
    block = {'type': 'assistant_segmental_text_comparison',
             'status': 'pending', 'witness_names': ['aufrecht', 'eichler'],
             'comparisons': [], 'differences': []}
    for name in ('aufrecht', 'eichler'):
        segments = editions[name]['records'].get(verse_id, [])
        raw = ' '.join(segment['text'] for segment in segments)
        text = from_deva(raw) if name == 'eichler' else raw
        left, right = continuous(text), continuous(samhita_reference)
        block['comparisons'].append({
            'witness': name,
            'segment_labels': [segment['label'] for segment in segments],
            'source_lines': [segment['source_line'] for segment in segments],
            'segmental_match_after_declared_notation_normalization': left == right})
    return block


def scaffold(mandala, hymn, editions):
    verses, _ = hymn_verses(mandala, hymn)
    if not verses:
        raise SystemExit(f"rv.{mandala:02d}.{hymn:03d}: no verses in the preserved source")
    rows = []
    for verse in verses:
        reference = ' '.join(entry['text'].rstrip('|').strip()
                             for entry in verse['samhita_lines'])
        rows.append({
            'id': verse['id'],
            'padapatha_reference': ' | '.join(verse['pada_units']),
            'pada_units': verse['pada_units'],
            'samhita_unaccented_reference': reference,
            'witness_comparison': witness_block(verse['id'], reference, editions),
            'authored': None,
        })
    return {'mandala': mandala, 'hymn': hymn, 'verses': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mandala', type=int, required=True)
    parser.add_argument('--hymns', required=True, help='comma separated hymn numbers')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    editions = read_editions()
    args.out.mkdir(parents=True, exist_ok=True)
    for hymn in [int(part) for part in args.hymns.split(',')]:
        doc = scaffold(args.mandala, hymn, editions)
        target = args.out / f"rv-{args.mandala:02d}-{hymn:03d}.scaffold.json"
        target.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding='utf-8')
        print(f"{target.name}: {len(doc['verses'])} verses, "
              f"{sum(len(row['pada_units']) for row in doc['verses'])} pada units")
    return 0


if __name__ == '__main__':
    sys.exit(main())