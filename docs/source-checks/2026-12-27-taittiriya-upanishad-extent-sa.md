# Source check: Taittirīya Upaniṣad — Sanskrit extent audit

> **On hold.** Read the [supervisor’s corrections](2026-12-29-supervisor-review.md) before using this historical submission. Its findings have no approval.

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/taittiriya-upanishad`
- **Work ID:** `taittiriya-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL witness is **truncated**: the primary text ends at 3.10.6 and sections 3.11–3.13 are absent. A truncation note was added to the register entry.

## Witness audited

`gretil-taittiriya` (GRETIL TEI, Taittirīya-Upaniṣad with
Śaṃkarabhāṣya).

## Inspection (local XML)

- **Opening:** head "śrīmac chaṅkarācāryāviracitabhāṣyayutā
  taittirīyopaniṣat", first vāḷī div "śikṣādhyāyaḥ", first
  primary node `TaittU_1.1.1`.
- **Body:** three vāḷī divs — śikṣādhyāyaḥ (23 primary
  nodes, 1.1.1–1.12.1), brahmānandavallī (13 nodes,
  2.1.1–2.9.1), bhṛguvallī (15 nodes, 3.1.1–3.10.6). Fifty-one
  text-bearing primary nodes in total, as registered.
- **Terminal matter (truncation):** the last primary node is
  `TaittU_3.10.6`. Sections **3.11, 3.12 and 3.13 are
  entirely absent** — no `3.11`, `3.12`, `3.13`, `idadr` or
  `indram` occurrences anywhere in the file. The Śaṃkara
  bhāṣya colophon ("taitirīyopaniṣadbhāṣyaṃ samāptam") is
  present, but the primary text it comments on is
  incomplete. The register note previously recorded only
  the 52-ID count; a truncation note was appended.

## Omitted / duplicate layers

- **Omission:** primary text 3.11–3.13, including the
  Idadrā verse 3.13.14.
- **Mixed layer:** Śaṃkara commentary (`TaittUBh_` blocks,
  33 distinct) interleaved with the primary text; the
  commentary colophon claims completeness the primary text
  does not have.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Truncation note added to the register entry. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the truncation is upstream (GRETIL
conversion) or in the source edition — the file itself
gives no reason. Next concrete action: supervisor to
accept the truncation note and decide whether a complete
Taittirīya witness (e.g. the Wikisource accented or another
GRETIL recension) should be registered for 3.11–3.13.
