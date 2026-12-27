#!/usr/bin/env python3
"""Validate assertion provenance without treating a cited text as proof of world truth."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSERTION_TYPES = {'textual_statement', 'textual_relationship', 'interpretation', 'project_hypothesis', 'empirical_observation', 'historical_claim'}
STATUSES = {'provisional', 'text_attested', 'under_review', 'rejected', 'superseded'}
RELATIONS = {'supported_by', 'qualifies', 'contradicts', 'compares_with', 'derived_from', 'supersedes'}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def field_value(record, path):
    value = record
    for part in path.split('.'):
        value = value[int(part)] if isinstance(value, list) else value[part]
    require(isinstance(value, str), 'Evidence must select a textual field')
    return value


def validate_evidence_source(record, item, source, root, source_rows):
    """Bind the quoted field to its raw witness, not merely the source bundle."""
    if record['source_id'] == 'vedaweb-rigveda':
        parts = item['field'].split('.')
        require(len(parts) == 5 and parts[0] == 'versions'
                and parts[2] == 'segments' and parts[3].isdigit()
                and parts[4] == 'text', 'Rigveda evidence must select an edition segment')
        edition = parts[1]
        editions = {row['id']: row for row in source['editions']}
        require(edition in editions and edition in record['versions'],
                'Evidence cites an unknown Rigveda edition')
        require(item['source_path'] == editions[edition]['path'],
                'Evidence raw source path differs from cited Rigveda edition')
        version = record['versions'][edition]
        require(version['source_id'] == item['source_id'],
                'Evidence Rigveda edition belongs to a different source')
        index = int(parts[3])
        require(index < len(version['segments']), 'Evidence Rigveda segment is missing')
        segment = version['segments'][index]
        if item['source_path'] not in source_rows:
            source_rows[item['source_path']] = (root/item['source_path']).read_text(
                encoding='utf-8').splitlines()
        rows = source_rows[item['source_path']]
        line = segment['source_line']
        require(type(line) is int and 1 <= line <= len(rows),
                'Evidence Rigveda source line is invalid')
        expected = [record['source_ref'], segment['label'], segment['text'],
                    *segment.get('extra_fields', [])]
        require(rows[line - 1].split('\t') == expected,
                'Evidence Rigveda segment differs from its raw source line')
    else:
        require(record.get('source_path') == item['source_path'],
                'Evidence raw source path differs from normalized record')
        require(record.get('source_sha256') == item['source_sha256'],
                'Evidence raw source revision differs from normalized record')


def validate_relation(relation, assertions):
    endpoints = (relation['from_id'], relation['to_id'])
    require(all(a in assertions for a in endpoints), 'Relation target missing')
    require(endpoints[0] != endpoints[1], 'Self-relation is not an evidence link')
    require(relation['relation'] in RELATIONS and relation['rationale'], 'Relation lacks type or justification')
    relevant = {e['id'] for a in endpoints for e in assertions[a]['evidence']}
    require(relation['evidence_ids'] and set(relation['evidence_ids']) <= relevant,
            'Relation needs evidence from its endpoints')
    if relation['relation'] == 'supported_by' and relation.get('status') not in {'rejected', 'superseded'}:
        target = assertions[endpoints[1]]
        require(target['status'] not in {'rejected', 'superseded'},
                'Cannot use a rejected or superseded claim as current support')
        require(any(e['id'] in relation['evidence_ids'] and e['relationship'] == 'supports'
                    for e in target['evidence']), 'Support needs positive evidence on the cited claim')


def validate_knowledge(root=ROOT):
    root = Path(root).resolve()
    read = lambda p: json.loads((root/p).read_text(encoding='utf-8'))
    lines = lambda p: [json.loads(s) for s in (root/p).read_text(encoding='utf-8').splitlines() if s.strip()]
    entity_document = read('data/knowledge/entities.json')
    entities = {row['id']: row for row in entity_document['entities']}
    assertions_list = lines('data/knowledge/assertions.jsonl')
    assertions = {row['id']: row for row in assertions_list}
    relations = lines('data/knowledge/relations.jsonl')
    require(entity_document['schema_version'] == 1, 'Unsupported knowledge schema')
    require(len(entities) == len(entity_document['entities']), 'Duplicate knowledge entity')
    require(len(assertions) == len(assertions_list), 'Duplicate assertion')
    require(len({r['id'] for r in relations}) == len(relations), 'Duplicate relation')
    works = {w['id'] for w in read('data/text-catalogue.json')['works']}
    sources = {s['id']: s for s in read('data/source-register.json')['sources']}
    wanted = {e['passage_id'] for a in assertions_list for e in a['evidence']}
    passages = {}
    for path in (root/'corpus/normalized').glob('*.jsonl'):
        for line in path.open(encoding='utf-8'):
            row = json.loads(line)
            if row['id'] in wanted:
                passages[row['id']] = (row, path)
    hashes, source_rows = {}, {}
    def digest(path):
        path = Path(path).resolve()
        require(path.is_relative_to(root), 'Knowledge provenance leaves repository')
        if path not in hashes:
            hashes[path] = hashlib.sha256(path.read_bytes()).hexdigest()
        return hashes[path]
    for entity in entities.values():
        require(entity['label'] and entity['description'] and entity['entity_type'], 'Unspecified entity')
        require(set(entity['scope']['work_ids']) <= works, 'Entity references an unknown work')
    evidence = {}
    for assertion in assertions.values():
        require(assertion['entity_id'] in entities, 'Assertion entity missing')
        require(assertion['assertion_type'] in ASSERTION_TYPES, 'Unknown assertion type')
        require(assertion['status'] in STATUSES, 'Unknown assertion status')
        require(assertion['statement'] and assertion['reasoning'] and assertion['scope']['limits'], 'Assertion omits meaning, reasoning or scope limits')
        require(assertion['independently_reviewed'] is False, 'A human review cannot be inferred from AI preparation')
        require(assertion.get('producer', {}).get('type') and assertion['created_at'], 'Assertion provenance missing')
        if assertion['status'] == 'text_attested':
            require(assertion['assertion_type'] in {'textual_statement', 'textual_relationship'}, 'Text attestation used to certify an interpretation or world claim')
        if assertion['assertion_type'] == 'empirical_observation':
            observation = assertion.get('observation', {})
            require(all(observation.get(key) for key in ['protocol', 'observed_at', 'dataset_source', 'measurement_context']), 'Empirical observation lacks measurement provenance')
        require(assertion['evidence'], 'Assertion has no supporting or contextual evidence')
        for item in assertion['evidence']:
            require(item['id'] not in evidence, 'Duplicate evidence identifier')
            evidence[item['id']] = item
            require(item['relationship'] in {'supports', 'challenges', 'qualifies', 'context'}, 'Unknown evidence relationship')
            require(item['offset_unit'] == 'unicode_codepoint', 'Ambiguous evidence offsets')
            require(item['passage_id'] in passages, 'Evidence passage is missing')
            record, path = passages[item['passage_id']]
            require(record['source_id'] == item['source_id'], 'Evidence assigned to a different source')
            require(path.relative_to(root).as_posix() == item['normalized_path'], 'Evidence normalized path differs')
            require(digest(path) == item['normalized_sha256'], 'Evidence normalized-file revision changed')
            require(digest(root/item['source_path']) == item['source_sha256'], 'Evidence source bytes changed')
            registered = sources[item['source_id']]['local_files']
            require(any(f['path'] == item['source_path'] and f['sha256'] == item['source_sha256'] for f in registered), 'Evidence source file not registered to witness')
            validate_evidence_source(record, item, sources[item['source_id']], root, source_rows)
            value = field_value(record, item['field'])
            require(0 <= item['start'] < item['end'] <= len(value), 'Invalid evidence span')
            require(value[item['start']:item['end']] == item['quote'], 'Quoted evidence differs from pinned passage')
            require(record['work_id'] in assertion['scope']['work_ids'], 'Evidence is outside assertion work scope')
        require(set(assertion['scope']['passage_ids']) == {e['passage_id'] for e in assertion['evidence']}, 'Assertion passage scope does not match evidence')
        previous = assertion.get('supersedes')
        if previous:
            require(previous in assertions and previous != assertion['id'], 'Invalid superseded assertion')
            require(assertions[previous]['entity_id'] == assertion['entity_id'], 'Revision switches entity')
    for relation in relations:
        validate_relation(relation, assertions)
    for start in assertions:
        seen = set()
        current = start
        while current:
            require(current not in seen, 'Assertion revision cycle')
            seen.add(current)
            current = assertions[current].get('supersedes')
    return {'entities': len(entities), 'assertions': len(assertions), 'evidence_spans': len(evidence), 'relations': len(relations), 'independent_reviews': 0,
            'scope': 'Exact citation and provenance integrity. Interpretation and empirical truth are not certified.'}


def check_wrong_edition_rejected(root=ROOT):
    """Run the real validator against one in-memory wrong-edition substitution."""
    from unittest.mock import patch

    root = Path(root).resolve()
    assertion_path = root/'data/knowledge/assertions.jsonl'
    original_read_text = Path.read_text
    assertions = [json.loads(line) for line in assertion_path.read_text(
        encoding='utf-8').splitlines() if line.strip()]
    item = next(e for a in assertions for e in a['evidence']
                if e['source_id'] == 'vedaweb-rigveda')
    source = next(s for s in json.loads((root/'data/source-register.json').read_text(
        encoding='utf-8'))['sources'] if s['id'] == item['source_id'])
    other = next(e for e in source['editions'] if e['path'] != item['source_path'])
    registered = next(f for f in source['local_files'] if f['path'] == other['path'])
    item['source_path'], item['source_sha256'] = registered['path'], registered['sha256']
    substituted = '\n'.join(json.dumps(a, ensure_ascii=False) for a in assertions) + '\n'

    def read_with_substitution(path, *args, **kwargs):
        if path.resolve() == assertion_path:
            return substituted
        return original_read_text(path, *args, **kwargs)

    with patch.object(Path, 'read_text', read_with_substitution):
        try:
            validate_knowledge(root)
        except AssertionError as exc:
            require(str(exc) == 'Evidence raw source path differs from cited Rigveda edition',
                    f'Wrong-edition check failed for an unrelated reason: {exc}')
            return {'wrong_edition_substitution': 'rejected', 'canonical_records_modified': False}
    raise AssertionError('Wrong-edition substitution was accepted')


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-wrong-edition', action='store_true',
                        help='also verify rejection of an in-memory wrong-edition citation')
    args = parser.parse_args()
    result = validate_knowledge()
    if args.check_wrong_edition:
        result['regression_check'] = check_wrong_edition_rejected()
    print(json.dumps(result, ensure_ascii=False, indent=2))
