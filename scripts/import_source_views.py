#!/usr/bin/env python3
"""Expose captured sources without promoting them to canonical passages or readings."""
from __future__ import annotations

from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = "corpus/source-views/upanishad-source-views.jsonl"
FOOTER = re.compile(r"^(?:={1,6}\s*)?(?:अधिकाध्ययनाय|संबंधित कड़ियाँ|बाहरी कडियाँ|इदं अपि पश्यन्तु)|\[\[(?:वर्गः?|Category):|\{\{टिप्पणी", re.M)
ANNOTATIONS = re.compile(r"<ref\b[^>]*>.*?</ref\s*>|<ref\b[^>]*/\s*>|\[\[(?:File|चित्र|Image):.*?\]\]|-----Page-+[०-९0-9]+--|(?m:^Page[०-९0-9]+\s*$)", re.S | re.I)
KNOWN_INNER_IDENTITIES = {
    "mahat-upanishad": ["महोपनिष"], "maitreyi-upanishad": ["मैत्रेय्युपनिष"],
    "ksurika-upanishad": ["क्षुरिकोपनुष", "क्षुरिकोपनिष"],
    "sarvasara-upanishad": ["सर्वसारॊपनिष", "सर्वसारोपनिष"],
    "yogacudamani-upanishad": ["योगचूडामण्युपनिष"],
    "daksinamurti-upanishad": ["दक्षिणामुर्त्युपनिष", "दक्षिणामूर्त्युपनिष"],
    "ramarahasya-upanishad": ["रमरहस्योपनिष", "रामरहस्योपनिष"],
    "ramatapani-upanishad": ["रामोत्तरतापिन्युपनिष", "रामतापिन्युपनिष"],
    "turiyatitavadhuta-upanishad": ["तुरीयातीतोपनिष"],
    "savitri-upanishad": ["सावित्र्युपनिष"], "devi-upanishad": ["देव्युपनिष"],
    "yogakundalini-upanishad": ["योगकुण्डल्युपनिष"],
    "ganapati-upanishad": ["गणपत्युपनिष"], "gopalatapani-upanishad": ["गोपालोत्तरतापिन्युपनिष"],
    "saubhagyalaksmi-upanishad": ["सौभाग्यलक्ष्म्युपनिष"],
    "aruneya-upanishad": ["आरुणेयॊऽपनिष"],
    "tripuratapini-upanishad": ["त्रिपुरातापिन्युपनिष"],
    "tripadvibhuti-mahanarayana-upanishad": ["त्रिपाद्विभूतिमहानारायणोपनिष"],
    "narayana-upanishad": ["नारायणाथर्वशिरौपनिष"],
    "mantrika-upanishad": ["मन्त्रिकोपनिष"], "vajrasucika-upanishad": ["वज्रसूच्युपनिष"],
    "dhyanabindu-upanishad": ["ध्यानबिन्दूपनिष"], "brahmavidya-upanishad": ["ब्रह्मविद्योपनिष"],
    "sita-upanishad": ["सीतोपनिष"], "yogasikha-upanishad": ["योगशिखोपनिष"],
    "aksamalika-upanishad": ["क्षमालिकोपनिष"], "avyakta-upanishad": ["व्यक्तोपनिष"],
    "ekaksara-upanishad": ["काक्षरोपनिष"], "annapurna-upanishad": ["न्नपूर्णोपनिष"],
    "kundika-upanishad": ["कुण्डिकोपनिष"], "avadhuta-upanishad": ["वधूतोपनिष"],
    "tejobindu-upanishad": ["तेजोबिन्दूपनिष"],
    "amrtabindu-upanishad": ["मृत्बिन्दूपनिष", "अमृतबिन्दूपनिष"],
}
INCIPIT_IDENTITIES = {
    "aksi-upanishad": ["अथ ह सांकृतिर्भगवानादित्यलोकं जगाम"],
    "atma-upanishad": ["अथाङ्गिरास्त्रिविधः पुरुषोऽजायतात्मान्तरात्मा परमात्मा चेति"],
    "tripura-upanishad": ["तिस्रः पुरास्त्रिपथा"],
    "bhavana-upanishad": ["श्रीगुरुः सर्वकारणभूता शक्त्तिः", "नवचक्ररूपं श्रीचक्रम्"],
    "kalisantarana-upanishad": ["द्वापरान्ते नारदो ब्रह्माणं जगाम"],
    "bahvrca-upanishad": ["देवी ह्येकाग्र"],
    "advayataraka-upanishad": ["अथातोऽद्वयतारकोपनिषदं", "जितेन्द्रियाय"],
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load_wiki(root, witness):
    raw = (root / witness["path"]).read_bytes()
    if sha(raw) != witness["sha256"] or len(raw) != witness["bytes"]:
        raise ValueError("Source bytes changed: " + witness["source_id"])
    page = json.loads(raw)["query"]["pages"][str(witness["page_id"])]
    revision = page["revisions"][0]
    if revision["revid"] != witness["revision_id"]:
        raise ValueError("Pinned source revision changed")
    return revision["slots"]["main"]["*"]


def display_text(raw, retain_references=False):
    text = raw
    for match in reversed(list(ANNOTATIONS.finditer(text))):
        if retain_references and match.group().lower().startswith("<ref"):
            body = re.sub(r"</?ref\b[^>]*>", "", match.group(), flags=re.I)
            replacement = "\n[Source commentary/reference: " + body + "]\n"
        else:
            replacement = ""
        text = text[:match.start()] + replacement + text[match.end():]
    text = re.sub(r"\{\{(?:Upanishad|header)\b.*?\}\}", "", text, flags=re.S | re.I)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\[\[(?:[^]|]*\|)?([^]]+)\]\]", r"\1", text)
    text = re.sub(r"\[https?://[^\s\]]+\s+([^]]+)\]", r"\1", text)
    text = re.sub(r"</?(?:poem|span|div|center|big|small|pre|blockquote|font|b|i)\b[^>]*>", "", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"^\s*:+", "", text, flags=re.M)
    text = re.sub(r"^\s*={1,6}\s*(.*?)\s*={1,6}\s*$", r"\1", text, flags=re.M)
    text = re.sub(r"'{2,5}", "", text)
    text = html.unescape(text)
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())


def identity_evidence(witness, source, start, end, membership):
    text = source[start:end]
    folded = " ".join(text.split())
    colophons = [m.group(0) for m in re.finditer(r".{0,85}(?:समाप्त[ा:ःंम्]*|इति\s+[^।॥<>]{0,40}उपनिष[तद][्\s]*)[^।॥<>]{0,20}", folded)]
    work = witness["work_id"]
    if work == "narayana-sukta":
        return {"identity_status": "corrected_from_misidentified_upanishad_title", "primary_presence_confidence": "high_for_narayana_sukta_only", "internal_markers": ["सहस्त्रशीर्षं देवं", "विश्वं नारायणं"], "incipit": folded[:450], "colophons": [], "reason": "The actual Sanskrit begins the Narayana-sukta and is interleaved with Marathi explanation. It is not evidence for the Muktika Narayana Upanishad."}
    expected = KNOWN_INNER_IDENTITIES.get(work, [membership[work]["title_deva"]])
    matched = [marker for marker in expected if any(marker in c for c in colophons)]
    incipit = INCIPIT_IDENTITIES.get(work, [])
    incipit_matched = bool(incipit) and all(marker in folded for marker in incipit)
    status = "internal_colophon_match_incipit_recorded" if matched else "distinctive_primary_incipit_match" if incipit_matched else "identity_unverified"
    return {"identity_status": status, "primary_presence_confidence": "provisional_high" if matched or incipit_matched else "unverified", "internal_markers": matched or incipit if incipit_matched else matched, "incipit": folded[:450], "colophons": colophons[-4:], "reason": "This is an AI source-identification check using actual captured Sanskrit and internal labels. It is not independent edition collation or a completeness certificate."}


def select_view(witness, source):
    start, end = 0, len(source)
    notes = []
    kind = "primary_text_block"
    scope = witness.get("source_view_scope")
    if scope:
        heading = scope["start_heading"]
        start = source.index(heading)
        next_heading = re.search(r"^==[^\n]*==\s*$", source[start + len(heading):], re.M)
        end = start + len(heading) + next_heading.start() if next_heading else len(source)
        notes.append("Only the explicitly bounded named section of the multi-work compilation is displayed. Other works in the same acquired page are excluded from this view and retained in the exact source audit.")
    else:
        footer = FOOTER.search(source)
        if footer:
            end = footer.start()
    if witness["source_id"] == "wikisource-surya":
        end = min(end, source.index("== हिन्दी-अनुवादम् =="))
        notes.append("The explicitly headed Hindi translation follows this primary block and is retained in the audit rather than silently included as Sanskrit scripture.")
    if witness["source_id"] == "wikisource-advayataraka":
        kind = "mixed_primary_commentary"
        notes.append("This source explicitly combines primary wording with Upanishad-Brahmayogin and Appayashivacharya commentary. Commentary remains visible and is not classified as a primary passage.")
    if witness["work_id"] == "narayana-sukta":
        kind = "mixed_primary_commentary"
        notes.append("Narayana-sukta Sanskrit and Marathi interpretation are interleaved. This view is a corrected source identity and does not count as the Narayana Upanishad.")
    if witness["source_id"] == "wikisource-savitri":
        notes.append("The source includes inline 'var' readings. They remain visible and are not silently resolved into one canonical wording.")
    if witness["source_id"] == "wikisource-aksi":
        notes.append("The source opens as Akshi and has the distinctive Samkriti/Aditya dialogue, but its final label reads ity alaks(y)upanisat. The inconsistent closing spelling is retained and needs named-edition comparison.")
    if witness["source_id"] == "wikisource-bhavana":
        notes.append("The source title and ending say Bhava, while the distinctive Sriguru/Sricakra wording identifies the Bhavana textual core. This title variation is recorded, not silently normalized in source_text. Full edition comparison remains pending.")
    return start, end, kind, notes


def build(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / "data/upanishad-witnesses.json").read_text())
    membership = {e["work_id"]: e for e in json.loads((root / "data/upanishad-scope-108.json").read_text())["entries"]}
    normalized = {json.loads(line)["work_id"] for path in (root / "corpus/normalized").glob("*.jsonl") for line in path.read_text().splitlines() if line.strip()}
    targets = set(membership) - normalized
    rows, audits = [], []
    for witness in manifest["witnesses"]:
        if not witness.get("counts_as_acquired_primary") or witness["work_id"] not in targets | {"narayana-sukta"}:
            continue
        source = load_wiki(root, witness)
        start, end, kind, notes = select_view(witness, source)
        evidence = identity_evidence(witness, source, start, end, membership)
        if evidence["identity_status"] == "identity_unverified":
            kind = "scope_unresolved"
            notes.append("The captured text is available for inspection, but this check did not establish its intended work identity. It must not increase an identity-verified coverage total.")
        raw_text = source[start:end]
        text = display_text(raw_text, retain_references=kind != "primary_text_block")
        if re.search(r"\{\{|<ref\b|</?(?:poem|span|div|font)\b", text, re.I):
            kind = "scope_unresolved"
            notes.append("Unresolved display markup remains visible. This is a raw source view rather than a cleaned primary edition.")
        identifier = "sourceview." + witness["source_id"]
        annotations = [{"start": start + m.start(), "end": start + m.end(), "source_text": m.group(), "kind": "source_reference_or_editorial_markup"} for m in ANNOTATIONS.finditer(raw_text)]
        row = {"id": identifier, "work_id": witness["work_id"], "source_id": witness["source_id"],
               "reference": witness["display_name"] + " · qualified whole-source view", "script": witness["script"],
               "text": text, "source_text": raw_text, "source_span": {"start": start, "end": end},
               "source_path": witness["path"], "source_sha256": witness["sha256"], "source_url": witness["url"],
               "source_revision_id": witness["revision_id"], "source_page_id": witness["page_id"],
               "view_type": kind, "text_type": "primary_with_ancillary_material" if kind == "primary_text_block" else "mixed_source" if kind == "mixed_primary_commentary" else "unresolved_source",
               "unit_kind": "whole_source_view_not_canonical_passage", "counts_as_structured_passage": False,
               "counts_as_read": False, "independently_reviewed": False,
               "identity_status": evidence["identity_status"], "primary_presence_confidence": evidence["primary_presence_confidence"],
               "source_edition_status": witness.get("source_edition_status", "edition_unverified"),
               "license": witness["license"], "license_url": witness["license_url"],
               "source_annotations": annotations,
               "source_notes": ["This is a display of captured source content, not verse segmentation, translation, word analysis or completion of reading. Invocations, titles and colophons are retained as ancillary source material.", *witness.get("notes", []), *notes],
               "source_warnings": ["Community source spelling and edition remain unverified. No apparent Sanskrit error has been silently corrected."]}
        rows.append(row)
        parts = []
        if start:
            parts.append({"start": 0, "end": start, "kind": "other_source_material", "source_text": source[:start]})
        parts.append({"start": start, "end": end, "kind": kind, "view_id": identifier, "source_text": raw_text})
        if end < len(source):
            parts.append({"start": end, "end": len(source), "kind": "other_source_material_including_translation_or_navigation", "source_text": source[end:]})
        audits.append({"view_id": identifier, "source_id": witness["source_id"], "work_id": witness["work_id"],
                       "source_sha256": witness["sha256"], "source_projection_sha256": sha(source.encode()),
                       "source_chars": len(source), "source_partition": parts, "identity_assessment": evidence,
                       "independent_human_review_count": 0})
    if targets - {r["work_id"] for r in rows}:
        raise ValueError("A raw-only Muktika member lacks a source view: " + ", ".join(sorted(targets - {r['work_id'] for r in rows})))
    return rows, {"schema_version": 1, "as_of": "2026-12-13", "output_path": OUTPUT,
                  "scope_note": "Whole-source views are separate from normalized canonical passage records and reading records. Identity statuses are provisional AI source checks, not independent reviews.",
                  "views": audits, "counts": {"views": len(rows), "muktika_works_with_source_views": len(targets),
                  "view_types": dict(Counter(r['view_type'] for r in rows)), "identity_statuses": dict(Counter(r['identity_status'] for r in rows))}}


def main():
    rows, audit = build()
    output = ROOT / OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))
    (ROOT / "data/source-view-audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(audit["counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
