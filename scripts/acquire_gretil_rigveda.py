#!/usr/bin/env python3
"""Acquire and register the two GRETIL Rigveda witnesses the reading packets cite.

The reading packets in data/readings/rv-*.json have always cited two GRETIL files
per mandala:

  rvpp_NNu.htm   Rigveda Padapatha, Sansknet input. Served live by GRETIL.
  rv_hnNNu.htm   unaccented Samhita reference, "Based on the edition by Th.
                 Aufrecht ... digitized by Barend A. Van Nooten and Gary B.
                 Holland ... Revised and converted by Detlef Eichler".

Neither family was preserved locally: the packets cited bare URLs, so the
project's own word studies depended on unpinned, unpreserved upstream bytes.
That is the gap this script closes.

Provenance is deliberately different per family:

* rvpp is fetched live and recorded with the live URL.
* rv_hn now answers 404 at GRETIL. Those bytes are recovered from Internet
  Archive snapshots, tried newest first, and recorded with the exact snapshot
  timestamp, the pinned retrieval URL and the full snapshot history that was
  considered. A snapshot is only accepted when its content validates.

Nothing is normalized, corrected or re-tokenized here. Files are copied byte for
byte. Every capture is checked for its declared mandala heading and for the
expected count of RV verse identifiers before it is accepted, so an Internet
Archive error page can never be registered as a witness.
"""
import gzip
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/1_rv/"
VENDOR = ROOT / "corpus/vendor/gretil/rigveda"
REGISTER = ROOT / "data/source-register.json"
CAPTURE_LOG = ROOT / "data/gretil-rigveda-capture-log.json"

# Expected RV verse totals per mandala. These come from the project's own pinned
# witness (corpus/normalized/rigveda.jsonl) and are used only to reject captures
# that are empty, truncated or from the wrong mandala. They are never used to
# invent text.
PADAPATHA_MARKER = re.compile(r"//\s*RV_(\d+),(\d+)\.(\d+)\s*//")
SAMHITA_LABEL = re.compile(r"RV_(\d+),(\d{3})\.(\d{2})([a-z]?)\b")
ERROR_MARKERS = ("temporarily offline", "wayback machine has not archived",
                 "<title>404", "not found\n")


def expected_verse_counts():
    """Read the per-mandala verse totals from the project's pinned witness."""
    counts = {}
    path = ROOT / "corpus/normalized/rigveda.jsonl"
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            ref = json.loads(line)["source_ref"]
            counts[int(ref[:2])] = counts.get(int(ref[:2]), 0) + 1
    if sum(counts.values()) != 10552 or len(counts) != 10:
        raise ValueError("Pinned Rigveda witness does not describe ten mandalas / 10,552 verses")
    return counts


def run(args, timeout=900):
    proc = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr[:300])
    return proc.stdout


def fetch(url, target, attempts=4):
    last = None
    for attempt in range(attempts):
        proc = subprocess.run(["curl", "-sL", "--max-time", "600", "-o", str(target), url],
                              capture_output=True, text=True, timeout=timeout_default())
        if proc.returncode == 0 and target.exists() and target.stat().st_size:
            return
        last = f"curl exit {proc.returncode}"
        time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"{url}: {last}")


def timeout_default():
    return 900


def snapshots(url):
    raw = run(["curl", "-s", "--max-time", "90",
               f"https://web.archive.org/cdx/search/cdx?url={url}"
               "&fl=timestamp,statuscode,mimetype&collapse=digest"])
    rows = [line.split() for line in raw.strip().splitlines() if line.strip()]
    good = sorted({r[0] for r in rows if len(r) >= 3 and r[1] == "200"}, reverse=True)
    return good


def identify(raw, family, mandala, expected):
    """Decide whether a capture is genuine GRETIL content for this mandala.

    Identity and completeness are deliberately separate questions. A capture is
    accepted when it is real, names the right mandala and carries most of the
    expected verses. Falling short of the pinned witness is not a reason to
    discard the only surviving bytes; it is recorded as a finding instead.
    """
    text = raw.decode("utf-8", errors="replace")
    lowered = text.lower()
    for marker in ERROR_MARKERS:
        if marker in lowered:
            return False, f"capture is an error page ({marker!r})", {}
    title = "Padapatha text" if family == "rvpp" else "Rgveda"
    if title not in text:
        return False, f"capture lacks the declared {title!r} title", {}
    if f"Mandala {mandala}" not in text:
        return False, "capture lacks a matching Mandala heading", {}
    labels = (PADAPATHA_MARKER.findall(text) if family == "rvpp"
              else SAMHITA_LABEL.findall(text))
    unit = "pada verse identifiers" if family == "rvpp" else "distinct labelled verses"
    occurrences = [f"{int(b):03d}.{int(c):02d}" for _, b, c, *_ in labels]
    verses = set(occurrences)
    if not verses:
        return False, f"capture carries no {unit}", {}
    if {int(m[0]) for m in labels} != {mandala}:
        return False, "capture carries verses from another mandala", {}
    expected_verses = expected_pinned_verses(mandala)
    missing = sorted(expected_verses - verses)
    extra = sorted(verses - expected_verses)
    counts = {}
    for occurrence in occurrences:
        counts[occurrence] = counts.get(occurrence, 0) + 1
    findings = {}
    if missing:
        findings["missing_against_pinned_witness"] = missing
    if extra:
        findings["extra_against_pinned_witness"] = extra
    if family == "rvpp":
        # One identifier per pada verse. A repeat here is a real label defect.
        repeated = sorted(verse for verse, count in counts.items() if count > 1)
        if repeated:
            findings["repeated_verse_identifier"] = repeated
    else:
        # This file writes each verse as two lines, normally labelled 'a' and 'c'.
        # Repetition is therefore structural and is described, not flagged.
        letters = {}
        for _, b, c_, letter in labels:
            letters.setdefault(f"{int(b):03d}.{int(c_):02d}", []).append(letter or "whole")
        findings["line_label_sequence_counts"] = {
            seq: sum(1 for seqs in letters.values()
                                if "->".join(seqs) == seq)
            for seq in sorted({"->".join(seqs) for seqs in letters.values()})}
        single = sorted(verse for verse, seqs in letters.items() if len(seqs) == 1)
        if single:
            findings["verses_written_on_a_single_line"] = single
    if len(verses) < 0.5 * expected[mandala]:
        return False, (f"capture carries only {len(verses)} {unit}, less than half of "
                       f"{expected[mandala]}"), {}
    detail = f"{len(verses)} {unit} of {expected[mandala]} in the pinned witness"
    if missing:
        detail += f"; {len(missing)} absent"
    if family == "rvpp" and findings.get("repeated_verse_identifier"):
        detail += f"; {len(findings['repeated_verse_identifier'])} identifier repeated"
    return True, detail, findings


def expected_pinned_verses(mandala):
    """The verse identifiers the pinned normalized witness holds for one mandala."""
    if not hasattr(expected_pinned_verses, "cache"):
        cache = {}
        path = ROOT / "corpus/normalized/rigveda.jsonl"
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                ref = json.loads(line)["source_ref"]
                cache.setdefault(int(ref[:2]), set()).add(ref[3:])
        expected_pinned_verses.cache = cache
    return expected_pinned_verses.cache[mandala]


def capture_family(family, mandala, expected, work):
    name = f"rvpp_{mandala:02d}u.htm" if family == "rvpp" else f"rv_hn{mandala:02d}u.htm"
    url = BASE + name
    staging = VENDOR.parent / f"_staging_{name}"
    entry = {"filename": name, "family": family, "mandala": mandala, "source_url": url}
    if family == "rvpp":
        fetch(url, staging)
        raw = staging.read_bytes()
        gzipped = raw[:2] == b"\x1f\x8b"
        if gzipped:
            raw = gzip.decompress(raw)
        entry.update({"retrieval_kind": "live_http_get", "http_status": 200,
                      "wayback_snapshot": None, "transfer_coding_gzip": gzipped})
    else:
        history = snapshots(url)
        if not history:
            raise RuntimeError(f"{name}: no Internet Archive snapshot exists")
        entry["wayback_snapshot_history"] = history
        for timestamp in history:
            pinned = f"https://web.archive.org/web/{timestamp}id_/{url}"
            fetch(pinned, staging)
            raw = staging.read_bytes()
            gzipped = raw[:2] == b"\x1f\x8b"
            if gzipped:
                raw = gzip.decompress(raw)
            ok, detail, findings = identify(raw, family, mandala, expected)
            if ok:
                entry.update({"retrieval_kind": "wayback_pinned_snapshot", "http_status": 200,
                              "wayback_snapshot": timestamp, "retrieval_url": pinned,
                              "transfer_coding_gzip": gzipped})
                entry["findings"] = findings
                break
            time.sleep(4)
        else:
            raise RuntimeError(f"{name}: every snapshot failed content validation")
    ok, detail, findings = identify(raw, family, mandala, expected)
    if not ok:
        raise RuntimeError(f"{name}: {detail}")
    entry.setdefault("findings", findings)
    entry["content_validation"] = detail
    entry["bytes"] = len(raw)
    entry["sha256"] = hashlib.sha256(raw).hexdigest()
    VENDOR.mkdir(parents=True, exist_ok=True)
    (VENDOR / name).write_bytes(raw)
    staging.unlink(missing_ok=True)
    return entry


def register(entries, captured_at):
    register_data = json.loads(REGISTER.read_text(encoding="utf-8"))
    sources = {source["id"]: source for source in register_data["sources"]}
    original_order = [source["id"] for source in register_data["sources"]]
    rights_note = {
        "rvpp": ("The GRETIL page states: 'THIS GRETIL TEXT FILE IS FOR REFERENCE PURPOSES "
                 "ONLY! COPYRIGHT AND TERMS OF USAGE AS FOR SOURCE FILE.' The HTML carries no "
                 "machine-readable licence declaration of its own."),
        "rv_hn": ("The GRETIL page states: 'THIS GRETIL TEXT FILE IS FOR REFERENCE PURPOSES "
                  "ONLY! COPYRIGHT AND TERMS OF USAGE AS FOR SOURCE FILE.' The HTML carries no "
                  "machine-readable licence declaration of its own."),
    }
    specs = [
        ("gretil-rigveda-padapatha",
         "GRETIL/Sansknet Rigveda Padapatha, ten mandalas, unaccented Unicode HTML",
         "rvpp",
         "Sansknet project input. The underlying Padapatha text tradition is ancient; the "
         "digital input and conversion credits are retained from the GRETIL page header."),
        ("gretil-rigveda-samhita-reference",
         "GRETIL unaccented Rigveda Samhita reference (Aufrecht 1877 basis), ten mandalas",
         "rv_hn",
         "Based on the edition by Th. Aufrecht, Die Hymnen des Rig Veda, 2nd ed., Bonn 1877; "
         "digitized by Barend A. Van Nooten and Gary B. Holland; revised and converted by "
         "Detlef Eichler. Credits are retained from each captured page header."),
    ]
    log_rows = []
    for source_id, label, family, attribution in specs:
        mine = [entry for entry in entries if entry["family"] == family]
        local_files = []
        for entry in sorted(mine, key=lambda e: e["filename"]):
            relative = f"corpus/vendor/gretil/rigveda/{entry['filename']}"
            info = {"path": relative, "sha256": entry["sha256"], "bytes": entry["bytes"],
                    "upstream_blob_sha": None, "url": entry["source_url"],
                    "role": ("exact_padapatha_witness" if family == "rvpp"
                             else "exact_unaccented_samhita_reference")}
            if entry["retrieval_kind"] == "wayback_pinned_snapshot":
                info.update({"retrieval_kind": entry["retrieval_kind"],
                             "wayback_snapshot": entry["wayback_snapshot"],
                             "wayback_retrieval_url": entry["retrieval_url"],
                             "transfer_coding_gzip": entry["transfer_coding_gzip"]})
            local_files.append(info)
            log_rows.append({"source_id": source_id, **entry, "vendor_path": relative})
        source = sources.get(source_id)
        if source is None:
            source = {"id": source_id, "label": label}
            sources[source_id] = source
        source.update({
            "label": label,
            "url": BASE + ("rvpp_01u.htm" if family == "rvpp" else "rv_hn01u.htm"),
            "url_note": ("One of ten per-mandala files; the URL shown is Mandala 1. Every "
                         "captured file records its own source_url."
                         if family == "rvpp" else
                         "One of ten per-mandala files. The live GRETIL URL for this family "
                         "now returns 404; every captured file records the Internet Archive "
                         "snapshot timestamp and pinned retrieval URL that supplied its bytes."),
            "repository": None, "commit": None,
            "license": "source_specific_notice_without_explicit_machine_readable_licence",
            "license_url": "https://gretil.sub.uni-goettingen.de/gretil.htm",
            "derived_text_license": "source_specific_notice_without_explicit_machine_readable_licence",
            "rights_evidence": [{
                "url": entry["source_url"],
                "local_path": f"corpus/vendor/gretil/rigveda/{entry['filename']}",
                "selector": "page banner above the text body",
                "statement": rights_note[family],
            } for entry in sorted(mine, key=lambda e: e["filename"])],
            "local_files": local_files,
            "status": "acquired_preserved_not_normalized",
            "retrieved_at": captured_at,
            "work_ids": ["rigveda-samhita-sakala"],
            "attribution": attribution,
            "coverage": {
                "state": "mandala_witness_captured",
                "counts_as_acquired_primary": False,
                "mandalas": sorted({int(e["mandala"]) for e in mine}),
                "verses_per_mandala": {str(int(e["mandala"])): e["content_validation"]
                                       for e in sorted(mine, key=lambda e: int(e["mandala"]))},
                "findings": {str(int(e["mandala"])): e.get("findings", {})
                             for e in sorted(mine, key=lambda e: int(e["mandala"]))},
                "completeness": ("digital_witness_captured_incomplete_against_pinned_witness"
                                 if any(e.get("findings", {}).get("missing_against_pinned_witness") for e in mine)
                                 else "digital_witness_captured_not_a_critical_edition"),
            },
            "notes": [
                "This witness is preserved byte for byte and is not normalized into "
                "corpus/normalized/. It does not add Sanskrit passage counts.",
                "Accents are dropped in the GRETIL source for search convenience. The project "
                "does not reconstruct them from this file.",
                ("Reading packets cite this family for their Padapatha units. The packets remain "
                 "the interpretive layer; this registration only preserves the cited bytes."
                 if family == "rvpp" else
                 "Reading packets cite this family as the unaccented Saṃhitā comparison "
                 "reference. It is a study aid, not an authoritative recension."),
            ],
        })
    # Existing order is preserved; newly created sources are appended.
    ordered = [sources[key] for key in original_order]
    ordered.extend(sources[key] for key in sources if key not in original_order)
    register_data["sources"] = ordered
    REGISTER.write_text(json.dumps(register_data, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    CAPTURE_LOG.write_text(json.dumps({
        "schema_version": 1,
        "captured_at": captured_at,
        "purpose": ("Provenance for the two GRETIL Rigveda witness families cited by "
                    "data/readings/rv-*.json. Records live versus archived retrieval, snapshot "
                    "history, content validation and byte hashes."),
        "witnesses": log_rows,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    expected = expected_verse_counts()
    captured_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entries = []
    for mandala in range(1, 11):
        for family in ("rvpp", "rv_hn"):
            entry = capture_family(family, mandala, expected, None)
            entries.append(entry)
            print(f"{entry['filename']}: {entry['bytes']}B {entry['sha256'][:12]} "
                  f"{entry['retrieval_kind']} {entry['content_validation']}", file=sys.stderr)
            time.sleep(2)
    register(entries, captured_at)
    print(json.dumps({"captured": len(entries), "vendor": str(VENDOR.relative_to(ROOT))}))


if __name__ == "__main__":
    main()