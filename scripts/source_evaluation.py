"""Compare the register, work assignments and actual reader rows. No source promotions."""
from collections import Counter
import json
from pathlib import Path
from urllib.parse import urlsplit

from source_plan import make_plan, require, ROOT

# These cautions supplement the family rule. Recheck them against the named version
# whenever a source is replaced. Other defects live in the acquisition registers.
CAUTIONS = {
    "dcs": "Annotation candidate only. Check automatic mapping and absent RV 10.191.04.",
    "sarit": "Check individual TEI headers and recension before selecting a witness.",
    "ambuda": "Check file metadata, edition and transformations before selecting a witness.",
    "titus": "Collation lead. Resolve source-specific reuse before import.",
    "vedic-heritage": "School and performance lead. Check performer, provenance and permissions.",
    "sanskrit-documents": "Discovery only. Respect the recorded bulk-use restrictions.",
    "vedaweb-rigveda": "Keep Aufrecht and Eichler segment labels separate. Inspect accents and edition variants.",
    "gretil-rigveda-padapatha": "Word division. Resolve the two 9.97.36 occurrences before alignment.",
    "gretil-rigveda-samhita-reference": "Unaccented comparison. Recompute from the preserved HTML.",
    "gretil-rigveda-khilani": "Keep appendix IDs separate. No full Bāṣkala inference.",
    "gretil-prasna": "Resolve PrUp_2.9 and commentary boundary before segmentation.",
    "gretil-samaveda-kauthuma": "Check repeated labels. Verse wording cannot establish melody.",
    "gretil-atharvaveda-paippalada": "Check editorial layers and lines outside verse containers.",
    "wikisource-mahanarayana-taittiriya": "Verify boundaries. Distinct from Muktikā 52.",
    "wikisource-narayana": "Sūkta with Marathi material. Exclude from Upaniṣad identity.",
    "wikisource-jabala-mislabelled-samaveda": "Collate Jābāla by body despite page title.",
    "wikisource-taittiriya-accented": "Resolve font-specific glyphs before phonological claims.",
    "wikisource-satapatha-madhyandina-12": "Book XII. Test both joins to the TextGrid series.",
    "wikisource-satapatha-kanva-excerpts": "Bound the excerpts independently of Mādhyandina.",
    "textgrid-maitrayani-plain": "Mechanically restored sandhi. Dependent on the analytic text.",
    "ia-kanva-samhita-agadi-1915": "Chapter 39–40 scan jump. Seek a second copy.",
    "ia-benfey-samaveda-ranayaniya-1848": "Distinguish duplicate pp. 54–55 from repeated verses.",
    "ia-keith-taittiriya-1914-v2": "Verify actual leaves at VII.4.19 before quoting.",
    "ia-griffith-white-yajurveda-1899": "Check the omission of VS 23.20–31 before alignment.",
    "ia-griffith-atharvaveda-1895-v1": "Resolve physical pagination against printed leaves.",
    "ia-griffith-samaveda-1907": "Check object 221 and recension.",
    "wikisource-rigveda-griffith-1896": "Check placeholder at 1.179 and Latin at 1.126.6–7.",
    "ia-wilson-rigveda-1854-v2": "Bounded supplement. Keep its numbering and translator.",
    "ia-dvivedi-paramahamsa-1897": "Trace the intermediary commentary before attributing wording.",
}


def use(src, counts):
    sid, kind = src["id"], src.get("text_type")
    state = src.get("coverage", {}).get("state")
    if not src["local_files"]:
        return "Discovery", "Check the individual edition and terms."
    if sid == "wikisource-text-rights":
        return "Rights record", "No textual evidence."
    if state == "acquired_index_only":
        return "Index", "Match individual section pages."
    if kind == "commentary_scan_reference":
        return "Commentary only", "Identify quotations separately from the commentator."
    if kind == "abbreviated_edition_reference":
        return "Abbreviated", "Check for fully printed passages. No whole-recension credit."
    if src["status"] == "captured_incomplete_not_promoted":
        return "Defective dump", "Compare missing and duplicated leaves against another scan."
    if kind == "translation":
        return "Published English", "Align the edition and separate translator notes. Check scans for OCR."
    if src["status"] == "acquired_preserved_not_normalized":
        return "Collation", "Verify the reference against its raw file."
    if not sum(counts):
        return "Stored only", "Check identity and boundaries, then account for all spans."
    if kind == "primary_sanskrit_scan":
        return "Scan locator", "Read the image before citing wording. Separate notes."
    if wiki(src):
        return "Community text", "Identify the print edition and check exact wording and close."
    if counts[0]:
        return "Structured text", "Collate print and retain variants, accents and apparatus."
    return "Source view", "Separate primary text and editorial layers before passage claims."


def wiki(src):
    return urlsplit(src["url"]).hostname == "sa.wikisource.org"


def tally(root, sources, rows):
    result = {}
    for layer, lang in (("normalized", "sa"), ("source-views", "sa"), ("translations", "en")):
        pairs = {(r["work_id"], sid) for r in rows for sid in r[lang]}
        counts = Counter()
        for path in sorted((root/"corpus"/layer).glob("*.jsonl")):
            with path.open(encoding="utf-8") as stream:
                for record in map(json.loads, stream):
                    pair = record["work_id"], record["source_id"]
                    work, sid = pair
                    require(pair in pairs and work in sources[sid]["work_ids"]
                            and sources[sid]["status"] == "imported",
                            f"Uncredited or unpromoted source in {layer} {pair}")
                    counts[pair] += 1
        result[layer] = counts
    for r in rows:
        for layer, key, lang in (("normalized", "structured", "sa"), ("source-views", "views", "sa"),
                                 ("translations", "english_records", "en")):
            require(sum(result[layer][r["work_id"], sid] for sid in r[lang]) == r[key],
                    f"Reader total mismatch for {r['work_id']} in {layer}")
    return result


def route_check(task):
    if task.get("candidate"):
        spans = task["candidate"]["spans"]
        if any(not s.get("credit_as_ocr") for s in spans):
            return "Compilation · missing OCR credit", "Identify translator and original publication first."
        return "Compilation · credit in OCR", "Confirm printed credit, reuse, identity and extent."
    if task.get("links"):
        return "Specific route", "Check actual body, edition and terms."
    return "Search only", "Find a bibliographic record and the translation body."


def render(root):
    def read(key):
        return json.loads((root/"data"/(key+".json")).read_text(encoding="utf-8"))
    register = read("source-register")["sources"]
    sources = {s["id"]: s for s in register}
    require(len(register) == len(sources), "Duplicate source ID")
    rows, tasks = make_plan(root)
    layers = tally(root, sources, rows)
    paths = {f["path"] for s in register for f in s["local_files"]}
    local = sum(bool(s["local_files"]) for s in register)
    only_wiki = [r for r in rows if r["sa"] and all(wiki(sources[i]) for i in r["sa"])]
    single = sum(len({sources[i]["translator"] for i in r["en"] if layers["translations"][r["work_id"], i]}) == 1
                 for r in rows)
    english = sum(bool(r["english_records"]) for r in rows)
    no_view = [r["work_id"] for r in rows if r["sa"] and not (r["structured"] or r["views"])]
    lines = ["# Source inventory and evidence limits", "",
             "Generated by `scripts/source_evaluation.py`. See [decisions and future materials](research-programme.md), "
             "[source register](../data/source-register.json) and [assignments](source-plan.md).", "",
             f"- {len(register)} registrations include {local} with files and {len(register)-local} discovery records. "
             f"Shared batch files count once across {len(paths)} unique paths.",
             f"- {len(only_wiki)} active identities rely solely on Sanskrit Wikisource in current primary mappings. "
             f"These include {sum(bool(r['muktika']) for r in only_wiki)} of the Muktikā 108.",
             f"- {single} of {english} identities with English reader rows have one distinct translator credit string. "
             "Multiple credits do not guarantee an overlapping passage or independent translation.",
             "- Sanskrit captured without a structured record or view for the work — " + (", ".join(no_view) or "none") + ".",
             "", "## Registered material", "",
             "Each row uses the registered source ID and links to its origin. Counts are structured Sanskrit records, "
             "whole-source views and English pages or sections, in that order. Zero means no rows in that layer. "
             "The use column describes a role. It grants no reading, accuracy, independence or reuse certification. "
             "Consult the register by ID for the individual files, rights notices, qualifications and attribution.",
             "", "| Source | Use | Sanskrit / views / English | First check |", "|---|---|---:|---|"]
    for sid, src in sorted(sources.items()):
        counts = [sum(c[w, sid] for w in src.get("work_ids", [])) for c in layers.values()]
        role, default = use(src, counts)
        note = CAUTIONS.get(sid, default)
        if "/publicdomain/mark/" in (src.get("license_url") or ""):
            require("uploader dedication" not in src["license"].lower(),
                    f"Public Domain Mark misdescribed as a dedication for {sid}")
            note += " Verify edition rights beyond the archive mark."
        if src.get("translator"):
            note = src["translator"].rstrip(".") + ". " + note
        if src.get("coverage", {}).get("partial_work_ids"):
            note += " Known partial extent."
        lines.append(f"| [{sid}]({src['url']}) | {role} | {' / '.join(map(str, counts))} | {note.replace('|','/')} |")
    lines += ["", "## Acquisition and supplement leads", "",
              "For each missing language and recorded English gap, inspect the full task with "
              "`python3 scripts/source_plan.py --task TASK_ID`. Specific routes may lead only to references. "
              "Catalogue context is separate. The [defect queue](source-plan.md) covers repairs to captured material.",
              "", "| Task | Evidence available | Before import |", "|---|---|---|"]
    for t in tasks:
        if (t["operation"] == "find" and not t["sources"]) or (t["operation"] == "gap" and t["gaps"]):
            kind, check = route_check(t)
            lines.append(f"| `{t['id']}` | {kind} | {check} |")
    lines += ["", "## Additional Upaniṣad identities", "",
              "From the [extended register](../data/upanishad-extended-scope.json). These include aliases and "
              "relationships. Recheck older acquisition notes against the register above before acting.",
              "", "| Identity | Kind | Next evidence |", "|---|---|---|"]
    for e in read("upanishad-extended-scope")["entries"]:
        check = e["next_evidence_needed"]
        if e["id"] == "jaiminiya-upanishad-brahmana-relationship":
            check = "Use the acquired Sanskrit Library witness to locate Kena and check the exact embedded extent."
        lines.append(f"| `{e['id']}` | {e['relation_type'].replace('_',' ')} | {check} |")
    return "\n".join(lines)+"\n"


def update(root=ROOT, write=False):
    path = root/"docs/source-evaluation.md"
    report = render(root)
    if write:
        path.write_text(report, encoding="utf-8")
    else:
        require(path.read_text(encoding="utf-8") == report, "Stale source evaluation. Rebuild.")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    update(write=parser.parse_args().write)
    print("Source evaluation verified")
