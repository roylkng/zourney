#!/usr/bin/env python3
"""Refresh project acquisition status without rewriting historical survival evidence."""
from collections import Counter, defaultdict
from copy import deepcopy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    path = ROOT / 'data/vedic-coverage-gaps.json'
    data = json.loads(path.read_text())
    register = json.loads((ROOT/'data/source-register.json').read_text())['sources']
    config = json.loads((ROOT/'data/collection-config.json').read_text())
    data['as_of'] = config['as_of']
    scope = json.loads((ROOT/'data/study-scope.json').read_text())
    catalogue = json.loads((ROOT/'data/text-catalogue.json').read_text())['works']
    existing = {row['work_id']:row for row in data['catalogue_inventory']}
    data['catalogue_inventory'] = [existing.get(work['id'], {
        'work_id':work['id'], 'label':work.get('title_iast',work['title']),
        'family':work['family'], 'kind':work['kind'], 'veda_association':work.get('veda_association',[]),
        'catalogue_source_links':work.get('sources',[]),
        'extent_warning':'Coverage is limited to identified acquired witnesses.'})
        for work in catalogue if work['family'] in {'Vedic Samhitas','Vedic Brahmanas','Vedic Aranyakas'}]
    normalized, views, acquired = Counter(), Counter(), defaultdict(list)
    normalized_paths = defaultdict(set)
    for file in sorted((ROOT/'corpus/normalized').glob('*.jsonl')):
        for line in file.read_text().splitlines():
            row = json.loads(line)
            normalized[row['work_id']] += 1
            normalized_paths[row['work_id']].add(file.relative_to(ROOT).as_posix())
    for file in sorted((ROOT/'corpus/source-views').glob('*.jsonl')):
        for line in file.read_text().splitlines():
            views[json.loads(line)['work_id']] += 1
    for source in register:
        work = config['source_to_work'].get(source['id'])
        if (work and source.get('local_files') and source.get('text_type') != 'translation'
                and source.get('coverage', {}).get('counts_as_acquired_primary') is not False):
            acquired[work].append(source['id'])
    data.setdefault('initial_project_summary', deepcopy(data['summary']))
    data['repository_evidence']['status'] = 'historical_inputs_at_initial_survival_audit'
    data['current_repository_inputs'] = [{'path': name, 'sha256': hashlib.sha256((ROOT/name).read_bytes()).hexdigest()}
        for name in ('data/text-catalogue.json','data/source-register.json','data/study-scope.json','data/reading-checkpoint.json')]
    for row in data['catalogue_inventory']:
        work = row['work_id']
        row['registered_source_ids'] = acquired[work]
        row['normalized_source_records'] = normalized[work]
        row['normalized_paths'] = sorted(normalized_paths[work])
        row['separate_source_views'] = views[work]
        if row['kind'] == 'embedded_hymn':
            row['project_status'] = 'captured_embedded_hymn_extent_needs_review' if acquired[work] else 'catalogued_no_registered_whole_work_witness'
        elif normalized[work]:
            row['project_status'] = 'normalized_selected_witness'
        elif views[work]:
            row['project_status'] = 'captured_source_views_extent_unverified'
        elif acquired[work]:
            row['project_status'] = 'acquired_segmentation_pending'
        else:
            row['project_status'] = 'catalogued_no_registered_whole_work_witness'
        if work == 'kathaka-samhita':
            row['extent_warning'] = 'All 53 pages linked by the pinned unaccented community index captured: 40 sthānaka and 13 Aśvamedha vacana sections. Printed edition and completeness remain unverified. Sthānaka 37 retains unresolved annotation markup.'
        if work == 'rigveda-khilani':
            row['extent_warning'] = '604 parent source records, 67 separately preserved ancillary items and a Khila-Khila appendix. All parsed source wording is accounted for. This is not a recovered complete Bāṣkala recension.'
        if work == 'vajasaneyi-samhita-kanva' and acquired[work]:
            row['extent_warning'] = 'The 1915 scan jumps from the opening of chapter 39 to the end of chapter 40 verse 14. Source presence is substantial, but this witness is incomplete. Four blank body scan pages are excluded from OCR-content views.'
        if work == 'samaveda-samhita-ranayaniya' and acquired[work]:
            row['extent_warning'] = 'The 1848 Benfey Sanskrit body has two repeated printed pages. All copies are preserved. Source views do not certify full collation or acquisition of the songbooks and oral tradition.'
        if work == 'samaveda-samhita-jaiminiya':
            row['extent_warning'] = 'Caland 1907 is preserved as an abbreviated concordance and selected-verse reference. It has no primary source views and does not close the full Saṃhitā acquisition gap.'
    inventory = data['catalogue_inventory']
    summary = data['summary']
    summary['vedic_catalogue_identities'] = len(inventory)
    summary['by_family'] = dict(Counter(r['family'] for r in inventory))
    summary['project_status_counts'] = dict(Counter(r['project_status'] for r in inventory))
    summary['normalized_vedic_source_records'] = sum(r['normalized_source_records'] for r in inventory)
    summary['normalized_non_embedded_work_identities'] = sum(r['project_status']=='normalized_selected_witness' and r['kind']!='embedded_hymn' for r in inventory)
    summary['captured_source_view_work_identities'] = sum(r['project_status']=='captured_source_views_extent_unverified' for r in inventory)
    summary['core_samhita_acquisition_gaps'] = [w for w in scope['minimum_samhita_witnesses'] if not acquired[w]]
    summary['core_samhita_named_targets'] = len(scope['minimum_samhita_witnesses'])
    summary['core_samhita_source_present'] = sum(bool(acquired[w]) for w in scope['minimum_samhita_witnesses'])
    summary['counting_note'] = 'Catalogue identities overlap and include embedded hymns. Structured witnesses and chapter-scale views are distinct. A captured witness does not establish critical completeness or recover its entire transmission history.'
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    lines=['# Current Vedic acquisition coverage','',
        'Generated from registered source bytes, normalized records and separate source views. Historical survival evidence remains in [the survival study](vedic-survival-and-gaps.md).','',
        f"**{summary['core_samhita_source_present']} of {summary['core_samhita_named_targets']} named Saṃhitā targets have acquired source wording.** This is source presence, not complete critical editions or completed study.",'',
        '| Named work or witness | Source status | Structured records | Separate source views |',
        '|---|---|---:|---:|']
    labels={'normalized_selected_witness':'Selected witness structured','captured_source_views_extent_unverified':'Source pages captured, extent unverified','captured_embedded_hymn_extent_needs_review':'Embedded hymn captured','catalogued_no_registered_whole_work_witness':'Acquisition pending','acquired_segmentation_pending':'Captured, segmentation pending'}
    for row in inventory:
        lines.append(f"| {row['label']} | {labels[row['project_status']]} | {row['normalized_source_records']:,} | {row['separate_source_views']} |")
    lines += ['', f"## {len(summary['core_samhita_acquisition_gaps'])} remaining named Saṃhitā acquisition gaps",'']
    names={r['work_id']:r['label'] for r in inventory}
    lines += ['- '+names[w] for w in summary['core_samhita_acquisition_gaps']]
    lines += ['', '## Material limits','',
        '- Kāṭhaka: all 53 linked pages are captured. One source view retains unresolved annotation markup. No accents or printed-edition completeness are certified.',
        '- Khilāni: 604 parent records plus ancillary wording and the appendix are preserved. The raw edition is distinct from the numbered Śākala collection.',
        '- Taittirīya: 2,037 of 2,198 structured records still contain unresolved private-use glyphs.',
        '- Kāṇva: the acquired 1915 scan has a demonstrated gap across chapters 39–40. Ten named targets with source presence does not mean ten complete texts.',
        '- Rāṇāyanīya: the 1848 Sanskrit body repeats printed pages 54–55. Both copies remain explicit.',
        '- Jaiminīya: the acquired 1907 Caland volume abbreviates most verses. It remains a reference source and does not count as full Saṃhitā acquisition.',
        '- Śatapatha: TextGrid/GRETIL books 1–11 and 13–14 are separate pinned components. Book 12 is absent from that series and any supplementary witness retains its own identity.',
        '- An embedded Upaniṣad or hymn does not acquire the whole Brāhmaṇa or Āraṇyaka that contains it.',
        '- Source records use different units. No sum here is a uniform mantra count.',
        '', 'See [historical Sanskrit scans](historical-sanskrit-scan-acquisition.md), [Śatapatha sources](satapatha-acquisition.md), [study coverage](study-coverage.md), and the [machine-readable audit](../data/vedic-coverage-gaps.json).','']
    (ROOT/'docs/current-vedic-coverage.md').write_text('\n'.join(lines))


if __name__ == '__main__':
    main()
