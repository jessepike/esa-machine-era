#!/usr/bin/env python3
"""
Reusable CLI query tool for the local Body of Knowledge SQLite FTS5 index.
Supports BM25 full-text search, exact page lookup, corpus statistics, and JSON
output for both human practitioners and AI agents.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = Path(os.environ.get("ESA_BOK_DB", str(REPO_ROOT / "corpus" / "index" / "bok.db")))


def sanitize_fts_query(raw: str) -> str:
    tokens = re.findall(r"[A-Za-z0-9_]+", raw)
    if not tokens:
        return '""'
    return " AND ".join(f'"{t}"' for t in tokens)


def query_stats(conn: sqlite3.Connection) -> dict[str, Any]:
    docs = [
        dict(r)
        for r in conn.execute(
            """
            SELECT d.doc_id, d.title, d.author, d.year, d.domain, d.parent_bok,
                   d.license, d.epistemic_tier, d.page_count, COUNT(c.id) AS chunk_count
            FROM documents d
            LEFT JOIN chunks c ON c.doc_id = d.doc_id
            GROUP BY d.doc_id
            ORDER BY d.year ASC, d.doc_id ASC
            """
        ).fetchall()
    ]
    return {
        "document_count": len(docs),
        "total_chunks": sum(d["chunk_count"] for d in docs),
        "documents": docs,
    }


def search_bok(
    conn: sqlite3.Connection,
    query: str,
    doc_id: str | None = None,
    domain: str | None = None,
    limit: int = 8,
) -> list[dict[str, Any]]:
    fts_q = sanitize_fts_query(query)
    sql = """
        SELECT c.id, c.doc_id, d.title, d.year, d.license, c.pdf_page, c.book_page,
               c.section, snippet(chunks_fts, 0, '[', ']', '...', 32) AS snippet,
               bm25(chunks_fts) AS rank
        FROM chunks_fts
        JOIN chunks c ON c.id = chunks_fts.rowid
        JOIN documents d ON d.doc_id = c.doc_id
        WHERE chunks_fts MATCH ?
    """
    params: list[Any] = [fts_q]
    if doc_id:
        sql += " AND c.doc_id = ?"
        params.append(doc_id)
    if domain:
        sql += " AND d.domain = ?"
        params.append(domain)
    sql += " ORDER BY rank ASC LIMIT ?"
    params.append(limit)
    rows = conn.execute(sql, params).fetchall()
    return [dict(r) for r in rows]


def fetch_page(conn: sqlite3.Connection, doc_id: str, book_page: str) -> list[dict[str, Any]]:
    rows = conn.execute(
        """
        SELECT c.doc_id, d.title, c.pdf_page, c.book_page, c.section, c.chunk_index, c.content
        FROM chunks c
        JOIN documents d ON d.doc_id = c.doc_id
        WHERE c.doc_id = ? AND c.book_page = ?
        ORDER BY c.chunk_index ASC
        """,
        (doc_id, book_page),
    ).fetchall()
    return [dict(r) for r in rows]


def main() -> int:
    parser = argparse.ArgumentParser(description="Query the local Body of Knowledge FTS5 database.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="Path to local bok.db.")
    parser.add_argument("--stats", action="store_true", help="Show indexed documents and chunk counts.")
    parser.add_argument("--search", help="Full-text search query.")
    parser.add_argument("--doc", help="Filter search or page lookup by doc_id.")
    parser.add_argument("--domain", help="Filter search by domain tag.")
    parser.add_argument("--page", help="Fetch all chunks for a printed book_page (requires --doc).")
    parser.add_argument("--limit", type=int, default=8, help="Max search results.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    args = parser.parse_args()

    if not args.db.exists():
        raise SystemExit(f"BoK index not found at {args.db}. Run scripts/ingest_bok.py first.")

    conn = sqlite3.connect(str(args.db))
    conn.row_factory = sqlite3.Row

    if args.stats:
        out = query_stats(conn)
        if args.as_json:
            print(json.dumps(out, indent=2))
        else:
            print(f"Documents: {out['document_count']} | Total chunks: {out['total_chunks']}")
            for d in out["documents"]:
                print(f"- {d['doc_id']} ({d['year'] or 'n/a'}): {d['title']} [{d['page_count']} pp, {d['chunk_count']} chunks, {d['license']}]")
        return 0

    if args.page:
        if not args.doc:
            raise SystemExit("--page requires --doc <doc_id>")
        rows = fetch_page(conn, args.doc, args.page)
        if args.as_json:
            print(json.dumps(rows, indent=2))
        else:
            for r in rows:
                print(f"=== {r['doc_id']} p. {r['book_page']} (pdf {r['pdf_page']}) | {r['section']} ===")
                print(r["content"])
                print()
        return 0

    if args.search:
        hits = search_bok(conn, args.search, doc_id=args.doc, domain=args.domain, limit=args.limit)
        if args.as_json:
            print(json.dumps(hits, indent=2))
        else:
            if not hits:
                print("No matches.")
            for i, h in enumerate(hits, start=1):
                print(f"{i}. [{h['doc_id']} p. {h['book_page']}] {h['title']} ({h['section']})")
                print(f"   {h['snippet']}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
