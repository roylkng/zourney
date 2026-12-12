"""Extract the acquired GRETIL Kaṭha witness without losing verse fragments.

The vendored XML remains unchanged. The source_text field preserves the text
of every TEI line, including the source reference. The text field changes only
whitespace and removes the trailing source-reference label.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_RELATIVE = "corpus/vendor/gretil/sa_kathopaniSad.xml"
SOURCE = REPO_ROOT / SOURCE_RELATIVE
OUTPUT = REPO_ROOT / "corpus/normalized/katha-upanishad.jsonl"
SOURCE_SHA256 = "ac31945118366350dfed03e90d6c605e8d9750a5677afc8ae36f9260d9769dc7"
LICENSE = "CC-BY-NC-SA-4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
SOURCE_URL = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_kathopaniSad.xml"
NS = {"tei": "http://www.tei-c.org/ns/1.0"}
REFERENCE = re.compile(r"\bKaU_(\d+)\.(\d+)\b")
SECTION_LENGTHS = (29, 25, 17, 15, 15, 18)


def extract_katha(source: Path = SOURCE) -> list[dict]:
    """Return all 119 numbered verses of this pinned digital witness.

    KaU_2.15 has its final line outside the preceding lg element. Accumulating
    all l elements in document order until their reference avoids dropping it.
    This checks the acquired witness's numbering, not all textual recensions.
    """
    data = source.read_bytes()
    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != SOURCE_SHA256:
        raise ValueError(f"GRETIL source bytes changed: {actual_hash}")

    root = ET.fromstring(data)
    license_node = root.find(".//tei:publicationStmt/tei:availability/tei:licence", NS)
    if license_node is None or license_node.get("target") != LICENSE_URL:
        raise ValueError("The acquired source's expected licence was not found")
    body = root.find(".//tei:body", NS)
    if body is None:
        raise ValueError("The acquired source has no TEI body")

    fragments: list[str] = []
    records: list[dict] = []
    for line in body.findall(".//tei:l", NS):
        fragment = "".join(line.itertext())
        fragments.append(fragment)
        matches = list(REFERENCE.finditer(fragment))
        if not matches:
            continue
        if len(matches) != 1:
            raise ValueError("A line contains more than one Kaṭha source reference")
        match = matches[0]
        section, verse = (int(value) for value in match.groups())
        source_ref = match.group(0)
        source_text = "\n".join(fragments)
        if not re.search(rf"{re.escape(source_ref)}\s*//\s*$", source_text):
            raise ValueError(f"Unexpected text follows {source_ref}")
        text = re.sub(rf"\b{re.escape(source_ref)}\s*//\s*$", "", source_text)
        text = " ".join(text.split())
        if not text:
            raise ValueError(f"Empty text at {source_ref}")
        records.append({
            "id": f"katha.{section:02d}.{verse:02d}",
            "work_id": "katha-upanishad",
            "source_id": "gretil-katha",
            "source_ref": source_ref,
            "source_path": SOURCE_RELATIVE,
            "source_url": SOURCE_URL,
            "source_sha256": SOURCE_SHA256,
            "text_type": "primary",
            "text": text,
            "source_text": source_text,
            "language": "sa",
            "script": "Latn",
            "license": LICENSE,
            "license_url": LICENSE_URL,
        })
        fragments = []

    if fragments:
        raise ValueError("Unassigned Sanskrit lines remain after the final verse")
    expected_ids = [
        f"katha.{section:02d}.{verse:02d}"
        for section, length in enumerate(SECTION_LENGTHS, start=1)
        for verse in range(1, length + 1)
    ]
    if len(records) != 119 or [record["id"] for record in records] != expected_ids:
        raise ValueError("Kaṭha numbering differs from the 119-verse source inventory")

    # The standalone line is the concrete source-markup exception this importer
    # must preserve. Checking both fragments protects against lg-only parsing.
    verse_215 = next(record for record in records if record["source_ref"] == "KaU_2.15")
    if "sarve vedā yat padam āmananti" not in verse_215["text"] or "om ity etat" not in verse_215["text"]:
        raise ValueError("KaU_2.15 lost one of its source fragments")
    return records


def main() -> None:
    records = extract_katha()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
        encoding="utf-8",
    )
    print(f"Kaṭha: {len(records)} source verses written to {OUTPUT.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
