#!/usr/bin/env python3
"""Split an oversized vendor blob into fixed-size parts, and verify reassembly.

The exact vendor bytes of a source are sometimes larger than a git host's
per-file limit. This script splits such a blob into parts that each fit under
the limit, records a manifest with per-part checksums, and can verify that
streaming the parts back in order reproduces the recorded source sha256.

Splitting is lossless by construction: the parts are byte ranges of the
original, concatenated in manifest order. That is the whole point — the exact
acquired bytes stay verifiable against their recorded sha256.

Usage:
    python3 scripts/split_vendor_blob.py split \
        --source corpus/vendor/.../source.pdf --parts 23
    python3 scripts/split_vendor_blob.py verify \
        --dir corpus/vendor/.../source-parts
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

SCHEMA_VERSION = 1
MANIFEST_NAME = "manifest.json"


def sha256_of(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            block = fh.read(chunk)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def do_split(args: argparse.Namespace) -> int:
    src = Path(args.source)
    if not src.is_file():
        print(f"error: no such source file: {src}", file=sys.stderr)
        return 2

    total = src.stat().st_size
    parts = args.parts
    if parts < 1:
        print("error: --parts must be >= 1", file=sys.stderr)
        return 2

    part_size = -(-total // parts)  # ceil division
    outdir = Path(args.dir) if args.dir else src.parent / f"{src.name}.parts"
    if outdir.exists() and any(outdir.iterdir()):
        if not args.force:
            print(
                f"error: {outdir} already exists and is not empty; "
                "pass --force to split again",
                file=sys.stderr,
            )
            return 2
    outdir.mkdir(parents=True, exist_ok=True)

    width = max(2, len(str(parts)))
    entries = []
    offset = 0
    index = 1
    with src.open("rb") as fh:
        while offset < total:
            take = min(part_size, total - offset)
            blob = fh.read(take)
            if len(blob) != take:
                print(f"error: short read at offset {offset}", file=sys.stderr)
                return 2
            name = f"part-{str(index).zfill(width)}"
            part_path = outdir / name
            if args.prefix:
                part_path = outdir / f"{args.prefix}{name}"
            part_path.write_bytes(blob)
            entries.append(
                {
                    "index": index,
                    "name": part_path.name,
                    "bytes": len(blob),
                    "offset": offset,
                    "sha256": sha256_of(part_path),
                }
            )
            offset += take
            index += 1

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "source_path": str(src),
        "source_bytes": total,
        "source_sha256": sha256_of(src),
        "part_count": len(entries),
        "part_size": part_size,
        "parts": entries,
        "reassembly": f"cat {outdir.name}/part-* > {src.name}",
        "lossless": True,
        "note": (
            "These parts are byte ranges of the exact acquired vendor source, "
            "split only to fit a git host's per-file limit. Concatenating them "
            "in manifest order reproduces the source byte-for-byte; verify with "
            "the recorded source_sha256. They are not a derived or re-encoded "
            "copy and must not be treated as a replacement for the source's "
            "provenance record."
        ),
    }
    (outdir / MANIFEST_NAME).write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )

    print(f"split {src}")
    print(f"  bytes      {total}")
    print(f"  parts      {len(entries)} x {part_size}")
    print(f"  outdir     {outdir}")
    print(f"  source_sha {manifest['source_sha256']}")
    return 0


def do_verify(args: argparse.Namespace) -> int:
    outdir = Path(args.dir)
    mpath = outdir / MANIFEST_NAME
    if not mpath.is_file():
        print(f"error: no manifest at {mpath}", file=sys.stderr)
        return 2
    man = json.loads(mpath.read_text(encoding="utf-8"))

    problems = []
    for entry in man["parts"]:
        p = outdir / entry["name"]
        if not p.is_file():
            problems.append(f"missing part {entry['name']}")
            continue
        actual = p.stat().st_size
        if actual != entry["bytes"]:
            problems.append(f"{entry['name']}: bytes {actual} != {entry['bytes']}")
        digest = sha256_of(p)
        if digest != entry["sha256"]:
            problems.append(f"{entry['name']}: sha256 mismatch")

    h = hashlib.sha256()
    total = 0
    for entry in sorted(man["parts"], key=lambda e: e["index"]):
        p = outdir / entry["name"]
        if not p.is_file():
            continue
        with p.open("rb") as fh:
            while True:
                block = fh.read(1 << 20)
                if not block:
                    break
                h.update(block)
                total += len(block)

    reassembled = h.hexdigest()
    if total != man["source_bytes"]:
        problems.append(f"reassembled bytes {total} != {man['source_bytes']}")
    if reassembled != man["source_sha256"]:
        problems.append(
            f"reassembled sha256 {reassembled} != {man['source_sha256']}"
        )

    print(f"parts        {man['part_count']}")
    print(f"reassembled  {total} bytes")
    print(f"reassembled  sha256 {reassembled}")
    print(f"recorded     sha256 {man['source_sha256']}")
    if problems:
        print("FAIL", file=sys.stderr)
        for p in problems:
            print(f"  {p}", file=sys.stderr)
        return 1
    print("PASS: parts reassemble to the recorded source bytes")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("split", help="split a file into parts")
    s.add_argument("--source", required=True)
    s.add_argument("--parts", type=int, required=True)
    s.add_argument("--dir")
    s.add_argument("--prefix")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=do_split)

    v = sub.add_parser("verify", help="verify parts reassemble correctly")
    v.add_argument("--dir", required=True)
    v.set_defaults(fn=do_verify)

    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
