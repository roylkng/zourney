#!/usr/bin/env python3
"""Register a split vendor-blob bundle in the source register.

validate_sources() requires that every file under corpus/vendor/ is registered
with its own path, byte count and sha256, and that the vendor inventory matches
the register exactly. A single summary entry therefore cannot describe a split
bundle: each part and the manifest must be registered individually.

This script registers one entry per part plus one for the manifest, and carries
the split description (what the parts reassemble to, why they exist, how to
verify) on the manifest entry so the bundle stays self-describing.

Usage:
    python3 scripts/register_split_bundle.py \
        --source-id ia-arseya-brahmana-tirupati-1967 \
        --parts-dir corpus/vendor/.../source.pdf.parts \
        --reassembles-to corpus/vendor/.../source.pdf --apply
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REGISTER = Path("data/source-register.json")
SPLIT_ROLES = {
    "split_part_of_exact_scan_pdf",
    "split_bundle_manifest",
    # Superseded by the per-part scheme; validate_sources cannot check a single
    # summary entry against a directory of parts, so it is removed on re-run.
    "split_bundle_of_exact_scan_pdf",
}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            block = fh.read(1 << 20)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-id", required=True)
    ap.add_argument("--parts-dir", required=True)
    ap.add_argument("--reassembles-to")
    ap.add_argument("--remove", action="store_true",
                    help="strip split entries from the register instead of adding them")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    reg = json.loads(REGISTER.read_text(encoding="utf-8"))
    src = None
    for s in reg["sources"]:
        if s.get("id") == args.source_id:
            src = s
            break
    if src is None:
        print(f"error: no source with id {args.source_id}", file=sys.stderr)
        return 2

    if args.remove:
        kept = [lf for lf in src.get("local_files", [])
                if lf.get("role") not in SPLIT_ROLES]
        removed = len(src.get("local_files", [])) - len(kept)
        src["local_files"] = kept
        print(f"removed {removed} split entries")
        if args.apply:
            REGISTER.write_text(
                json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
            )
            print(f"applied to {REGISTER}")
        return 0

    if not args.reassembles_to:
        print("error: --reassembles-to is required unless --remove", file=sys.stderr)
        return 2

    parts_dir = Path(args.parts_dir)
    manifest_path = parts_dir / "manifest.json"
    if not manifest_path.is_file():
        print(f"error: no manifest at {manifest_path}", file=sys.stderr)
        return 2
    man = json.loads(manifest_path.read_text(encoding="utf-8"))

    entries = []

    # One entry per part, each with its own checksum, as validate_sources demands.
    for part in sorted(man["parts"], key=lambda e: e["index"]):
        p = parts_dir / part["name"]
        if not p.is_file():
            print(f"error: missing part {p}", file=sys.stderr)
            return 2
        size = p.stat().st_size
        if size != part["bytes"]:
            print(f"error: {p.name} size {size} != manifest {part['bytes']}",
                  file=sys.stderr)
            return 2
        entries.append({
            "path": str(p),
            "role": "split_part_of_exact_scan_pdf",
            "bytes": size,
            "sha256": digest(p),
            "url": f"archive.org item {args.source_id}",
            "split": {
                "index": part["index"],
                "part_count": man["part_count"],
                "offset": part["offset"],
                "reassembles_to": args.reassembles_to,
                "reassembles_to_sha256": man["source_sha256"],
                "manifest": str(manifest_path),
            },
            "notes": [
                f"Byte range {part['offset']}..{part['offset'] + size - 1} of the exact scan PDF. Concatenation in manifest index order is required.",
            ],
        })

    # The manifest carries the bundle-level description.
    entries.append({
        "path": str(manifest_path),
        "role": "split_bundle_manifest",
        "bytes": manifest_path.stat().st_size,
        "sha256": digest(manifest_path),
        "url": f"archive.org item {args.source_id}",
        "split": {
            "manifest": str(manifest_path),
            "part_count": man["part_count"],
            "part_size": man["part_size"],
            "lossless": True,
            "reassembles_to": args.reassembles_to,
            "reassembles_to_bytes": man["source_bytes"],
            "reassembles_to_sha256": man["source_sha256"],
            "reassembly": man["reassembly"],
            "reason": (
                "The exact scan PDF is 246,697,263 bytes and exceeds the GitHub "
                "100 MB per-file limit. It is split into 23 byte-range parts of "
                "about 10.7 MB each so the exact acquired bytes can be versioned "
                "without the oversized single file. The split is lossless: the "
                "parts concatenate in manifest order to reproduce source.pdf "
                "byte-for-byte, verified against source_sha256."
            ),
            "verification": (
                "python3 scripts/split_vendor_blob.py verify --dir "
                f"{parts_dir}"
            ),
        },
        "notes": [
            "Split bundle of the exact scan PDF. Not a re-encoded or derived copy.",
            "The unsplit source.pdf remains gitignored and re-acquirable from the archive.org URL recorded on the exact_scan_pdf entry.",
        ],
    })

    kept = [lf for lf in src.get("local_files", [])
            if lf.get("role") not in SPLIT_ROLES]
    removed = len(src.get("local_files", [])) - len(kept)
    src["local_files"] = kept + entries
    print(f"removed {removed} stale split entries")
    print(f"registered {len(entries)} entries "
          f"({man['part_count']} parts + 1 manifest)")

    if args.apply:
        REGISTER.write_text(
            json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
        print(f"applied to {REGISTER}")
    else:
        print(json.dumps(entries[0], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
