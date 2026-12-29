# Source check: Nārāyaṇa Sūkta — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/narayana-sukta`
- **Work ID:** `narayana-sukta`
- **Language:** English (`en`)
- **Assigned scope:** Check embedded Mahānārāyaṇa passages by wording and section numbering. Prevent duplicate standalone translation rows.
- **Outcome:** **blocked** — no standalone English translation located; Griffith's Book 1 Hymn 22 is a different hymn (the Aśvin hymn). No bytes imported, no duplicate row created.

## Prior state

The Sanskrit primary is captured (`wikisource-narayana`, oldid 37926),
whose register note records the identity correction: the page titled
Narayanopanishad contains the Nārāyaṇa Sūkta beginning
*sahasrasīrṣāṃ devaṃ*, interleaved with Marathi interpretation, and
is assigned to this work.

## Inspection

- **Archive.org title search** (`Narayana Sukta` / `Narayana Suktam`)
  returns only Sanskrit editions (e.g. Pañca Suktāṇi, Madras 1927;
  Chennapuri 1950), a Tamil *Nirnayam*, a Kannada commentary edition,
  and a 2010 mantra-pushpa. No English translation item.
- **Numbering check (wording, not title):** the GRETIL Śākala
  padapāṭha for Mandala 1, hymn 22 has 21 verses opening
  *prātaḥ-yujā vi bodhaya aśvinau ā* — the Aśvin hymn. The registered
  Griffith capture's "Book 1/Hymn 22" (pageid 15416, in
  `revisions-03.json`) is the same Aśvin hymn ("WAKEN the Asvin
  Pair…", 21 verses). **Griffith 1.22 therefore does not render the
  Nārāyaṇa Sūkta**, and no duplicate standalone row may be created
  on the strength of the shared hymn number.
- **Embedded Mahānārāyaṇa passages** use the Upaniṣad's own
  numbering; the sūkta wording there (*sahasrasīrṣāṃ devaṃ…*) was
  already matched to the Sanskrit witness above, not to Griffith.

## What this source adds

Negative evidence only: no English translation of the Sūkta was
located in the searched catalogues, and the numbering collision
with Griffith's Aśvin hymn 1.22 is documented so no future import
merges the two hymns.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; no English witness found. |
| Structured records, scan views, English records | unchanged | unchanged | Search and numbering check only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether any English rendering of the Sūkta exists
outside Archive.org (web search providers were unavailable).
Next concrete action: supervisor to authorize a web search for an
English translation, or a new translation under the project's own
governance; do not credit Griffith's Aśvin hymn 1.22 as coverage.
