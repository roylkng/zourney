#!/usr/bin/env python3
"""Serve the modular reader and a read-only, bounded local JSON API."""
from __future__ import annotations

import argparse
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
from pathlib import Path
import re
import sqlite3
import sys
from urllib.parse import parse_qs, unquote, urlsplit

from reading_quality import source_for, reference_text
from build_store import DEFAULT_DATABASE, ROOT, build_store, display_versions, search_normalize, store_is_current, warning_list


class APIError(Exception):
    def __init__(self, message, status=400):
        self.message = message
        self.status = status


def open_store(path):
    connection = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA query_only=ON")
    connection.execute("PRAGMA foreign_keys=ON")
    return connection


def one(params, name, default=""):
    value = params.get(name, [default])
    if isinstance(value, list):
        if len(value) != 1:
            raise APIError(f"Provide {name} only once")
        return value[0]
    return value


def pagination(params, maximum=100, default=25):
    try:
        offset = int(one(params, "offset", 0))
        limit = int(one(params, "limit", default))
    except (TypeError, ValueError) as error:
        raise APIError("offset and limit must be integers") from error
    if not 0 <= offset <= 10_000_000 or not 1 <= limit <= maximum:
        raise APIError(f"offset must be nonnegative and limit must be between 1 and {maximum}")
    return offset, limit


def paged(items, total, offset, limit, **extra):
    return {"items": items, "total": total, "offset": offset, "limit": limit,
            "has_more": offset + len(items) < total, **extra}


def literal_like(value):
    return "%" + value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"


def source_record(connection, source_id):
    row = connection.execute("SELECT record_json FROM sources WHERE id=?", (source_id,)).fetchone()
    if not row:
        raise APIError("Source not found", 404)
    return json.loads(row[0])


def work_summary(row):
    work = {key: row[key] for key in ("id", "title", "title_iast", "family", "passage_count", "reading_count", "narrative_count", "token_ledger_count", "source_view_count", "translation_count", "acquired_source_count")}
    work["availability"] = ("structured" if row["passage_count"] else "source_view" if row["source_view_count"]
                            else "acquired" if row["acquired_source_count"] else "translation" if row["translation_count"] else "catalogued")
    return work


def translation_editions(connection, work_id):
    """Offer only editions with reader content, in the registered reading order."""
    editions = []
    for row in connection.execute("SELECT source_id,count(*) AS record_count,min(ordinal) AS first_ordinal FROM translations WHERE work_id=? GROUP BY source_id", (work_id,)):
        first = connection.execute("SELECT id,reference,translator,edition_title,publication_year FROM translations WHERE work_id=? AND ordinal=?", (work_id, row["first_ordinal"])).fetchone()
        source = source_record(connection, row["source_id"])
        priority = source.get("reader_priority")
        editions.append({"source_id": row["source_id"], "record_count": row["record_count"],
                         "label": source.get("label") or first["edition_title"],
                         "translator": first["translator"], "edition_title": first["edition_title"],
                         "publication_year": first["publication_year"],
                         "reader_priority": priority if isinstance(priority, (int, float)) else 100,
                         "first_id": first["id"], "first_reference": first["reference"]})
    def reading_order(edition):
        year = str(edition["publication_year"] or "")
        return (edition["reader_priority"], int(year) if year.isdigit() else 9999,
                edition["label"].casefold(), edition["source_id"])
    return sorted(editions, key=reading_order)


PASSAGE_SUMMARY = """SELECT p.id,p.work_id,p.source_id,p.ordinal,p.reference,
 substr(p.display_text,1,220) AS excerpt,p.has_warnings,
 CASE WHEN r.status='draft' THEN 'word_draft' WHEN r.passage_id IS NOT NULL THEN 'word_study'
      WHEN l.passage_id IS NOT NULL THEN 'source_token_study'
      WHEN n.passage_id IS NOT NULL THEN 'narrative_study' ELSE 'unread' END AS study_status
 FROM passages p LEFT JOIN readings r ON r.passage_id=p.id
 LEFT JOIN narrative_readings n ON n.passage_id=p.id
 LEFT JOIN word_ledgers l ON l.passage_id=p.id"""


def study_record(connection, passage_id, kind):
    table = {"word": "readings", "narrative": "narrative_readings", "source_tokens": "word_ledgers"}[kind]
    row = connection.execute(f"SELECT s.status,s.record_json,d.record_json AS document_json,d.canonical_path,d.note_path FROM {table} s JOIN reading_documents d ON d.id=s.document_id WHERE s.passage_id=?", (passage_id,)).fetchone()
    if not row:
        return None
    document = json.loads(row["document_json"])
    document.pop("verses", None)
    document.pop("passages", None)
    reference = {}
    if kind == "word" and passage_id.startswith("rv."):
        _, lines = source_for(passage_id)
        reference = {"gretil_reference": reference_text(lines)}
    return {"record": json.loads(row["record_json"]), "document": document, "effective_status": row["status"], **reference,
            "canonical_path": row["canonical_path"], "note_path": row["note_path"]}


def passage_detail(connection, passage_id, *, view=False):
    table = "source_views" if view else "passages"
    row = connection.execute(f"SELECT * FROM {table} WHERE id=?", (passage_id,)).fetchone()
    if not row:
        raise APIError("Source view not found" if view else "Passage not found", 404)
    record = json.loads(row["record_json"])
    previous = connection.execute(f"SELECT id,reference FROM {table} WHERE work_id=? AND ordinal<? ORDER BY ordinal DESC LIMIT 1", (row["work_id"], row["ordinal"])).fetchone()
    following = connection.execute(f"SELECT id,reference FROM {table} WHERE work_id=? AND ordinal>? ORDER BY ordinal LIMIT 1", (row["work_id"], row["ordinal"])).fetchone()
    result = {"kind": "source_view" if view else "passage", "record": record,
              "display_versions": display_versions(record), "warnings": warning_list(record),
              "provenance": {"canonical_path": row["canonical_path"], "canonical_line": row["canonical_line"]},
              "sources": [source_record(connection, row["source_id"])],
              "previous": dict(previous) if previous else None, "next": dict(following) if following else None,
              "ordinal": row["ordinal"]}
    if not view:
        result["word_reading"] = study_record(connection, passage_id, "word")
        result["narrative_reading"] = study_record(connection, passage_id, "narrative")
        result["word_ledger"] = study_record(connection, passage_id, "source_tokens")
        rows = connection.execute("SELECT DISTINCT a.record_json FROM assertions a JOIN assertion_evidence e ON e.assertion_id=a.id WHERE e.passage_id=? ORDER BY a.id LIMIT 100", (passage_id,)).fetchall()
        result["assertions"] = [json.loads(item[0]) for item in rows]
    return result


def translation_detail(connection, translation_id):
    row = connection.execute("SELECT * FROM translations WHERE id=?", (translation_id,)).fetchone()
    if not row:
        raise APIError("Translation section not found", 404)
    record = json.loads(row["record_json"])
    # An edition retains its own reading sequence. Do not cross silently into a
    # second translator or infer alignment with the Sanskrit passage sequence.
    previous = connection.execute("SELECT id,reference FROM translations WHERE work_id=? AND source_id=? AND ordinal<? ORDER BY ordinal DESC LIMIT 1", (row["work_id"], row["source_id"], row["ordinal"])).fetchone()
    following = connection.execute("SELECT id,reference FROM translations WHERE work_id=? AND source_id=? AND ordinal>? ORDER BY ordinal LIMIT 1", (row["work_id"], row["source_id"], row["ordinal"])).fetchone()
    edition_ordinal = connection.execute("SELECT count(*) FROM translations WHERE work_id=? AND source_id=? AND ordinal<=?", (row["work_id"], row["source_id"], row["ordinal"])).fetchone()[0]
    return {"kind": "translation", "record": record,
            "display_versions": [{"id": "translation", "language": row["language"], "text": row["display_text"]}],
            "warnings": warning_list(record),
            "provenance": {"canonical_path": row["canonical_path"], "canonical_line": row["canonical_line"]},
            "sources": [source_record(connection, row["source_id"])],
            "previous": dict(previous) if previous else None, "next": dict(following) if following else None,
            "ordinal": row["ordinal"], "edition_ordinal": edition_ordinal,
            "counts_as_structured_passage": False, "counts_as_read": False}


def search_store(connection, params, *, force_fallback=False):
    offset, limit = pagination(params)
    query = one(params, "q").strip()
    if not query or len(query) > 300:
        raise APIError("Search needs 1 to 300 characters")
    normalized = search_normalize(query)
    terms = normalized.split()
    if len(terms) > 16 or not any(char.isalnum() for char in normalized):
        raise APIError("Search needs letters or numbers, with at most 16 terms")
    work_id = one(params, "work_id")
    kind = one(params, "kind", "all")
    if kind not in {"all", "passage", "source_view", "translation"}:
        raise APIError("kind must be all, passage, source_view or translation")
    available_fts = json.loads(connection.execute("SELECT value_json FROM metadata WHERE key='fts5'").fetchone()[0])
    use_fts = available_fts and not force_fallback
    filters = []
    values = []
    if use_fts:
        # Quotes make user terms literals, so query operators cannot become syntax.
        filters.append("passage_fts MATCH ?")
        values.append(" AND ".join('"' + term.replace('"', '""') + '"' for term in terms))
        join = " JOIN passage_fts ON passage_fts.rowid=s.rowid"
        ordering = "bm25(passage_fts),s.work_id,s.rowid"
    else:
        for term in terms:
            filters.append("s.body LIKE ? ESCAPE '\\'")
            values.append(literal_like(term))
        join = ""
        ordering = "s.work_id,s.rowid"
    if work_id:
        filters.append("s.work_id=?")
        values.append(work_id)
    if kind != "all":
        filters.append("s.kind=?")
        values.append(kind)
    where = " WHERE " + " AND ".join(filters)
    total = connection.execute("SELECT count(*) FROM search_documents s" + join + where, values).fetchone()[0]
    rows = connection.execute("SELECT s.id,s.kind,s.work_id,s.reference,w.title AS work_title,substr(coalesce(p.display_text,v.display_text,t.display_text),1,260) AS excerpt,t.translator,t.edition_title FROM search_documents s JOIN works w ON w.id=s.work_id LEFT JOIN passages p ON s.kind='passage' AND p.id=s.id LEFT JOIN source_views v ON s.kind='source_view' AND v.id=s.id LEFT JOIN translations t ON s.kind='translation' AND t.id=s.id" + join + where + " ORDER BY " + ordering + " LIMIT ? OFFSET ?", values + [limit, offset]).fetchall()
    return paged([dict(row) for row in rows], total, offset, limit,
                 query=query, search_mode="fts5_literal_terms" if use_fts else "literal_substring_fallback")


def query_api(connection, path, params=None):
    """Pure read API shared by HTTP handling and validation."""
    params = params or {}
    if path == "/api/meta":
        result = {row[0]: json.loads(row[1]) for row in connection.execute("SELECT key,value_json FROM metadata WHERE key!='input_manifest'")}
        manifest = json.loads(connection.execute("SELECT value_json FROM metadata WHERE key='input_manifest'").fetchone()[0])
        result["fingerprint"] = manifest["fingerprint"]
        result["canonical_input_files"] = len(manifest["files"])
        next_row = connection.execute("SELECT p.id FROM passages p LEFT JOIN readings r ON r.passage_id=p.id WHERE p.work_id='rigveda-samhita-sakala' AND (r.passage_id IS NULL OR r.status='draft') ORDER BY p.ordinal LIMIT 1").fetchone()
        result["next_word_study"] = next_row[0] if next_row else None
        return result
    if path == "/api/works":
        offset, limit = pagination(params, maximum=200, default=200)
        clauses, values = [], []
        query, family, available = one(params, "query").strip(), one(params, "family"), one(params, "available")
        if len(query) > 300:
            raise APIError("Work query is too long")
        if query:
            clauses.append("(title LIKE ? ESCAPE '\\' OR title_iast LIKE ? ESCAPE '\\' OR id LIKE ? ESCAPE '\\')")
            values += [literal_like(query)] * 3
        if family:
            clauses.append("family=?")
            values.append(family)
        availability = {"structured": "passage_count>0", "source_view": "source_view_count>0", "translation": "translation_count>0", "studied": "(reading_count+narrative_count+token_ledger_count)>0", "acquired": "acquired_source_count>0", "catalogued": "acquired_source_count=0 AND passage_count=0 AND source_view_count=0 AND translation_count=0"}
        if available:
            if available not in availability:
                raise APIError("Unknown availability filter")
            clauses.append(availability[available])
        where = " WHERE " + " AND ".join(clauses) if clauses else ""
        total = connection.execute("SELECT count(*) FROM works" + where, values).fetchone()[0]
        rows = connection.execute("SELECT * FROM works" + where + " ORDER BY ordinal LIMIT ? OFFSET ?", values + [limit, offset])
        return paged([work_summary(row) for row in rows], total, offset, limit)
    if path.startswith("/api/works/"):
        work_id = path[len("/api/works/"):]
        row = connection.execute("SELECT * FROM works WHERE id=?", (work_id,)).fetchone()
        if not row:
            raise APIError("Work not found", 404)
        return {**work_summary(row), "record": json.loads(row["record_json"]),
                "translation_editions": translation_editions(connection, work_id),
                "sources": [json.loads(item[0]) for item in connection.execute("SELECT s.record_json FROM sources s JOIN work_sources w ON w.source_id=s.id WHERE w.work_id=? ORDER BY s.id", (work_id,))]}
    if path == "/api/passages":
        offset, limit = pagination(params)
        work_id = one(params, "work_id")
        if not work_id:
            raise APIError("Choose work_id when listing passages. Use /api/search to search the whole corpus.")
        study = one(params, "study", "all")
        study_filter = {"all": "", "word": " AND r.status!='draft'", "draft": " AND r.status='draft'", "tokens": " AND l.passage_id IS NOT NULL", "narrative": " AND n.passage_id IS NOT NULL", "unread": " AND r.passage_id IS NULL AND n.passage_id IS NULL AND l.passage_id IS NULL"}
        if study not in study_filter:
            raise APIError("study must be all, word, draft, tokens, narrative or unread")
        sql = PASSAGE_SUMMARY + " WHERE p.work_id=?" + study_filter[study]
        total = connection.execute("SELECT count(*) FROM (" + sql + ")", (work_id,)).fetchone()[0]
        rows = connection.execute(sql + " ORDER BY p.ordinal LIMIT ? OFFSET ?", (work_id, limit, offset))
        return paged([dict(row) for row in rows], total, offset, limit)
    if path.startswith("/api/passages/"):
        return passage_detail(connection, path[len("/api/passages/"):])
    if path == "/api/source-views":
        offset, limit = pagination(params)
        work_id = one(params, "work_id")
        if not work_id:
            raise APIError("Choose work_id when listing source views")
        total = connection.execute("SELECT count(*) FROM source_views WHERE work_id=?", (work_id,)).fetchone()[0]
        rows = connection.execute("SELECT id,work_id,source_id,ordinal,reference,view_type,has_warnings,substr(display_text,1,220) AS excerpt FROM source_views WHERE work_id=? ORDER BY ordinal LIMIT ? OFFSET ?", (work_id, limit, offset))
        return paged([dict(row) for row in rows], total, offset, limit, counts_as_structured_passage=False, counts_as_read=False)
    if path.startswith("/api/source-views/"):
        return passage_detail(connection, path[len("/api/source-views/"):], view=True)
    if path == "/api/translations":
        offset, limit = pagination(params)
        work_id, source_id = one(params, "work_id"), one(params, "source_id")
        if not work_id:
            raise APIError("Choose work_id when listing translation sections")
        where, values = " WHERE work_id=?", [work_id]
        if source_id:
            where += " AND source_id=?"
            values.append(source_id)
        total = connection.execute("SELECT count(*) FROM translations" + where, values).fetchone()[0]
        rows = connection.execute("SELECT id,work_id,source_id,ordinal,language,reference,translator,edition_title,publication_year,has_warnings,substr(display_text,1,220) AS excerpt FROM translations" + where + " ORDER BY ordinal LIMIT ? OFFSET ?", values + [limit, offset])
        return paged([dict(row) for row in rows], total, offset, limit, counts_as_structured_passage=False, counts_as_read=False)
    if path.startswith("/api/translations/"):
        return translation_detail(connection, path[len("/api/translations/"):])
    if path.startswith("/api/sources/"):
        return source_record(connection, path[len("/api/sources/"):])
    if path == "/api/search":
        return search_store(connection, params)
    if path == "/api/knowledge":
        offset, limit = pagination(params, maximum=200, default=100)
        rows = connection.execute("SELECT e.record_json,(SELECT count(*) FROM assertions a WHERE a.entity_id=e.id) AS assertion_count FROM knowledge_entities e ORDER BY e.id LIMIT ? OFFSET ?", (limit, offset))
        items = [{**json.loads(row[0]), "assertion_count": row[1]} for row in rows]
        return paged(items, connection.execute("SELECT count(*) FROM knowledge_entities").fetchone()[0], offset, limit,
                     policy="Assertions preserve scope, source evidence and uncertainty. Textual attestation is not a declaration of universal or empirical truth.")
    if path == "/api/assertions":
        offset, limit = pagination(params)
        clauses, values = [], []
        for field in ("entity_id", "status", "assertion_type"):
            value = one(params, field)
            if value:
                clauses.append(field + "=?")
                values.append(value)
        where = " WHERE " + " AND ".join(clauses) if clauses else ""
        total = connection.execute("SELECT count(*) FROM assertions" + where, values).fetchone()[0]
        rows = connection.execute("SELECT record_json FROM assertions" + where + " ORDER BY id LIMIT ? OFFSET ?", values + [limit, offset])
        return paged([json.loads(row[0]) for row in rows], total, offset, limit)
    if path.startswith("/api/assertions/"):
        assertion_id = path[len("/api/assertions/"):]
        row = connection.execute("SELECT record_json FROM assertions WHERE id=?", (assertion_id,)).fetchone()
        if not row:
            raise APIError("Assertion not found", 404)
        return {"record": json.loads(row[0]), "relations": [json.loads(item[0]) for item in connection.execute("SELECT record_json FROM assertion_relations WHERE from_id=? OR to_id=? ORDER BY id", (assertion_id, assertion_id))]}
    raise APIError("API route not found", 404)


class ReaderServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, root, database, *, quiet=False):
        self.root = Path(root).resolve()
        self.database = Path(database).resolve()
        self.quiet = quiet
        super().__init__(address, ReaderHandler)


class ReaderHandler(BaseHTTPRequestHandler):
    server_version = "JourneyLocalReader/1"

    def log_message(self, message, *args):
        if not self.server.quiet:
            super().log_message(message, *args)

    def reply(self, status, body, content_type="application/json; charset=utf-8", *, head=False):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        self.end_headers()
        if not head:
            self.wfile.write(body)

    def do_HEAD(self):
        self.do_GET(head=True)

    def do_GET(self, head=False):
        try:
            requested_host = urlsplit("http://" + self.headers.get("Host", "")).hostname
            if requested_host not in {"127.0.0.1", "localhost"}:
                raise APIError("This reader accepts loopback hosts only", 403)
            if len(self.path) > 8192:
                raise APIError("Request URL is too long", 414)
            url = urlsplit(self.path)
            path = unquote(url.path)
            params = parse_qs(url.query, keep_blank_values=True, max_num_fields=20)
            if path.startswith("/api/"):
                with closing(open_store(self.server.database)) as connection:
                    self.reply(200, query_api(connection, path, params), head=head)
                return
            allowed = {"/": "index.html", "/index.html": "index.html", "/app.js": "app.js", "/styles.css": "styles.css"}
            if path in allowed:
                target = self.server.root / "web/library" / allowed[path]
            elif path.startswith("/notes/") and path.endswith(".md"):
                target = (self.server.root / path.lstrip("/")).resolve()
                notes_root = (self.server.root / "notes").resolve()
                if not target.is_relative_to(notes_root):
                    raise APIError("Not found", 404)
            else:
                raise APIError("Not found", 404)
            if not target.is_file():
                raise APIError("Not found", 404)
            mime = "text/plain" if target.suffix == ".md" else mimetypes.guess_type(target.name)[0] or "application/octet-stream"
            self.reply(200, target.read_bytes(), mime + "; charset=utf-8", head=head)
        except APIError as error:
            self.reply(error.status, {"error": error.message}, head=head)
        except ValueError:
            self.reply(400, {"error": "Invalid URL or query parameters"}, head=head)
        except sqlite3.DatabaseError:
            self.log_error("Database query failed: %s", sys.exc_info()[1])
            self.reply(500, {"error": "The derived index could not answer this query. Rebuild it with python scripts/build_store.py."}, head=head)

    def method_not_allowed(self):
        self.reply(405, {"error": "This local reader is read-only. Edit canonical files and rebuild to change records."})

    do_POST = method_not_allowed
    do_PUT = method_not_allowed
    do_PATCH = method_not_allowed
    do_DELETE = method_not_allowed
    do_OPTIONS = method_not_allowed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1", choices=("127.0.0.1", "localhost"), help="Loopback interface only")
    parser.add_argument("--port", default=8000, type=int)
    parser.add_argument("--db", type=Path, help="Derived SQLite database")
    parser.add_argument("--rebuild", action="store_true", help="Rebuild before starting")
    parser.add_argument("--no-build", action="store_true", help="Require a current index instead of rebuilding it automatically")
    args = parser.parse_args()
    database = args.db or ROOT / DEFAULT_DATABASE
    current = store_is_current(ROOT, database)
    if args.rebuild or not current:
        if args.no_build:
            parser.error("The index is missing or stale. Run python scripts/build_store.py.")
        result = build_store(ROOT, database)
        print(f"Built derived index: {result['counts']['structured_passages']:,} structured passages, {result['counts']['source_views']:,} separate source views", flush=True)
    with ReaderServer((args.host, args.port), ROOT, database) as server:
        print(f"Journey reader: http://{args.host}:{server.server_port}/", flush=True)
        print("Local read-only API. Press Ctrl+C to stop.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nReader stopped.")


if __name__ == "__main__":
    main()
