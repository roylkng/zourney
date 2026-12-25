# The two GRETIL Rigveda witnesses, preserved

Every reading packet in `data/readings/rv-*.json` has always cited two GRETIL files
per mandala. Until this session, **neither family had ever been preserved**. The
packets cited bare URLs, so the project's own word studies rested on unpinned,
unpreserved upstream bytes. This report records what was acquired, how it was
retrieved, and what the acquisition exposed.

## What was missing

| Family | Cited by | State before this work |
|---|---|---|
| `rvpp_NNu.htm` — Rigveda Padapāṭha, Sansknet input | every packet, for its word units | URL cited, bytes not preserved |
| `rv_hnNNu.htm` — unaccented Saṃhitā reference | every packet, for its comparison line | URL cited, bytes not preserved, **and the live URL now answers 404** |

A second, unrelated integrity gap was found first: the build and validation gates
could not run at all on a fresh clone. `corpus/vendor/internet-archive/cWMF_arseya-…/source.pdf`
is 246,697,263 bytes and exceeds GitHub's 100 MB per-file limit, so only a labelled
lossy derivative is tracked. The exact bytes were re-acquired from Internet Archive
and verified against the recorded sha256 `d78a49694275307c…` before any other work
continued. **A fresh clone still cannot rebuild the gate on the exact bytes**; that
remains the open Git LFS decision in the active TODO.

## What was acquired

Twenty files, byte for byte, under `corpus/vendor/gretil/rigveda/`, registered as two
sources in `data/source-register.json`:

- `gretil-rigveda-padapatha` — ten live GRETIL captures.
- `gretil-rigveda-samhita-reference` — ten Internet Archive captures.

Provenance is deliberately different per family, and the difference is recorded per file:

- **`rvpp`** is fetched live from `gretil.sub.uni-goettingen.de` and recorded with its
  live URL.
- **`rv_hn`** no longer resolves at GRETIL. Those bytes come from Internet Archive
  snapshots, tried newest first. Each captured file records the exact snapshot
  timestamp, the pinned retrieval URL, the whole snapshot history that was considered,
  and whether the transfer was gzip-coded. Snapshots range from 2018 to 2026.

`scripts/acquire_gretil_rigveda.py` performs the capture idempotently and writes
`data/gretil-rigveda-capture-log.json`.

### Acceptance is not trust

A capture is accepted only after content validation: the declared title, a matching
Mandala heading, and a verse-identifier count compared against the project's own
pinned witness (`corpus/normalized/rigveda.jsonl`). Internet Archive's
"Temporarily Offline" error pages were rejected during acquisition and would have been
registered as witnesses under a weaker check. **Identity and completeness are separate
questions.** A capture that is genuine but incomplete is accepted and the shortfall is
recorded, because discarding the only surviving bytes is worse than declaring the gap.

### Edition evidence recovered

The Saṃhitā reference page header names its basis explicitly:

> Based on the edition by Th. Aufrecht: *Die Hymnen des Rig Veda*, 2nd ed., Bonn 1877,
> digitized by Barend A. Van Nooten and Gary B. Holland. Revised and converted by
> Detlef Eichler.

Both files state: *"THIS GRETIL TEXT FILE IS FOR REFERENCE PURPOSES ONLY! COPYRIGHT AND
TERMS OF USAGE AS FOR SOURCE FILE."* Neither carries a machine-readable licence. The
register therefore records
`source_specific_notice_without_explicit_machine_readable_licence` rather than asserting
the CC BY-NC-SA 4.0 used elsewhere for GRETIL TEI. Accents are dropped in both sources
for search convenience, and the project does not reconstruct them.

Neither witness is normalized into `corpus/normalized/`. They add **no** Sanskrit
passage counts. Both are marked `counts_as_acquired_primary: false`.

## What the acquisition exposed

`scripts/audit_gretil_rigveda_witnesses.py` scans all ten mandalas and writes
`data/gretil-rigveda-witness-audit.json`. Its findings are recorded in
`data/missing-items-register.json` as four new defects.

### 1. Wrapped verse bodies orphan their text

A verse body that wraps onto a second source line puts its `// RV_m,h.v //` marker on
the **last** line. Taking only the marked line silently shortens the verse — and does
so without tripping the internal count gate, because the unit count and the word list
are both computed from the same incomplete extraction.

**49 verses** across the ten mandalas span more than one source line. The earlier
Mandala 1–4 repair pass recorded 20 wrapped verses; the durable audit reproduces all
20 and **finds one more, RV 1.9.8, which that pass missed.**

RV 1.9.8 had been extracted with 10 padapāṭha units. `asme` stands alone on unmarked
source line 251, so the corrected extraction has **11**. The verse is repaired and now
carries `padapatha_repair_note` and `padapatha_recovered_units`. **All 3,665 packets
now match the corrected extraction exactly.**

The audit also classifies every unmarked non-verse line it refuses to accept and
reports **zero unclassified lines**: 2,024 vārga headers, 1,027 hymn headers, 10
document boundaries. Nothing is silently dropped. This class of bug was found in the
audit tool itself first: RV 4.57.4's continuation line ends in a lone `/`, and an
earlier version of the filter discarded the line. Stray punctuation is now tolerated,
and a line that cannot be classified is reported rather than dropped.

### 2. RV 9.97 is mislabelled

`rvpp_09u.htm` carries **1108 verse markers but only 1107 distinct identifiers**. Two
different verses are both labelled `RV_9,97.36`, and no verse carries `RV_9,97.35`.
The Saṃhitā witness settles which side is defective: it places
`somaṃ gāvo dhenavo vāvaśānāḥ …` at 9.97.35 and `evā naḥ soma pariṣicyamāna …` at
9.97.36. **RV 9.97 must never be aligned by line number or by label alone.**

### 3. The Saṃhitā reference is incomplete in two mandalas

- Mandala 1: 1,945 labelled verses against the pinned witness's 2,006 — **61 absent**.
- Mandala 7: 812 against 841 — **29 absent**, being the whole of RV 7.17 (7 verses),
  RV 7.32.3, and RV 7.34.1–21.

The eight remaining mandalas match exactly. The reference is a study aid, not an
authoritative recension, and packets for the absent verses must say so.

### 4. Unit-level artifacts are wider than previously recorded

The register previously recorded four merged-pada instances. The audit counts
**703 run-together units** (an attached `iti` gloss fused with a following pada word,
e.g. `virūpeitivi-rūpe` at RV 5.1.4) and **421 doubled-hyphen units** (e.g.
`go--bhiḥ` at RV 5.1.3, `dame--dame` at RV 5.1.5). All are preserved verbatim and
never split, because splitting would be a transcription correction rather than a
source reading.

### 31 verses where the two witnesses disagree substantially

A cross-witness check re-joins each padapāṭha verse and compares it with the Saṃhitā
lines for the same explicit identifier, folding pitch, separators and the padapāṭha's
own `iti` glosses. Sequence comparison is used rather than positional comparison, so
one inserted character does not shift a whole verse into apparent disagreement. Below
a 0.80 similarity, **31 verses** are queued for explicit inspection. This is a review
trigger, not a judgement, and the threshold is declared in the script.

## What this does not establish

- It does not certify any recension, critical edition or translation.
- It does not establish pitch-accent equivalence; accents are absent from both sources.
- It does not mark any passage as read, understood or independently reviewed.
- The independent human review count remains **zero**.

## Reproduce

```bash
python3 scripts/acquire_gretil_rigveda.py        # capture and register, idempotent
python3 scripts/audit_gretil_rigveda_witnesses.py
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/collate_reading_sources.py
```