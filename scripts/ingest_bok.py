#!/usr/bin/env python3
"""
Reusable local Body of Knowledge (BoK) ingestion engine.

Ingests PDF, Markdown, or plain-text documents into a local SQLite FTS5
database with exact printed-page mapping, ligature/hyphen cleanup, SHA-256
deduplication, and domain/epistemic metadata. Designed to be reused across
multiple projects and extended incrementally without storing copyrighted texts
in Git.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = Path(os.environ.get("ESA_BOK_DB", str(REPO_ROOT / "corpus" / "index" / "bok.db")))


def clean_text(text: str | None) -> str:
    if not text:
        return ""
    s = text.replace("\r\n", "\n").replace("\r", "\n")
    s = s.replace("\ufb01 ", "fi").replace("\ufb01", "fi")
    s = s.replace("\ufb02 ", "fl").replace("\ufb02", "fl")
    s = re.sub(r"\bfi\s+([a-z])", r"fi\1", s)
    s = re.sub(r"\bfl\s+([a-z])", r"fl\1", s)
    s = re.sub(r"([a-z])fi\s+([a-z])", r"\1fi\2", s)
    s = re.sub(r"([a-z])fl\s+([a-z])", r"\1fl\2", s)
    s = re.sub(r"([A-Za-z])-\n([a-z])", r"\1\2", s)
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00a0", " ")
    s = s.replace("\ufffd", "")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def chunk_text(text: str, max_chars: int = 1600, overlap: int = 180) -> list[str]:
    text = text.strip()
    if not text:
        return []
    if len(text) <= max_chars:
        return [text]
    chunks: list[str] = []
    start = 0
    n = len(text)
    while start < n:
        end = min(n, start + max_chars)
        if end < n:
            cut = text.rfind("\n\n", start + max_chars // 2, end)
            if cut == -1:
                cut = text.rfind(". ", start + max_chars // 2, end)
                if cut != -1:
                    cut += 1
            if cut != -1 and cut > start:
                end = cut
        part = text[start:end].strip()
        if part:
            chunks.append(part)
        if end >= n:
            break
        start = max(end - overlap, start + 1)
    return chunks


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS documents (
            doc_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT DEFAULT '',
            year INTEGER,
            domain TEXT DEFAULT 'esa-machine-era',
            parent_bok TEXT DEFAULT 'Explicit Security / Cybersecurity at Machine Speed',
            license TEXT DEFAULT 'copyrighted-local-only',
            epistemic_tier TEXT DEFAULT 'reference',
            source_format TEXT NOT NULL,
            source_sha256 TEXT NOT NULL,
            page_count INTEGER DEFAULT 0,
            page_offset INTEGER DEFAULT 0,
            ingested_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_id TEXT NOT NULL REFERENCES documents(doc_id) ON DELETE CASCADE,
            pdf_page INTEGER,
            book_page TEXT,
            section TEXT DEFAULT '',
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
            content,
            section,
            doc_id UNINDEXED,
            book_page UNINDEXED,
            content='chunks',
            content_rowid='id',
            tokenize='porter unicode61'
        );

        CREATE TRIGGER IF NOT EXISTS chunks_ai AFTER INSERT ON chunks BEGIN
            INSERT INTO chunks_fts(rowid, content, section, doc_id, book_page)
            VALUES (new.id, new.content, new.section, new.doc_id, new.book_page);
        END;

        CREATE TRIGGER IF NOT EXISTS chunks_ad AFTER DELETE ON chunks BEGIN
            INSERT INTO chunks_fts(chunks_fts, rowid, content, section, doc_id, book_page)
            VALUES ('delete', old.id, old.content, old.section, old.doc_id, old.book_page);
        END;
        """
    )


def extract_pdf(path: Path, page_offset: int) -> tuple[int, list[tuple[int, str, str, str]]]:
    import fitz  # PyMuPDF

    doc = fitz.open(str(path))
    rows: list[tuple[int, str, str, str]] = []
    current_section = ""
    for i, page in enumerate(doc, start=1):
        raw = clean_text(page.get_text("text"))
        if not raw:
            continue
        first_line = raw.splitlines()[0].strip() if raw.splitlines() else ""
        if 4 <= len(first_line) <= 90 and not first_line.endswith("."):
            current_section = first_line
        book_page = str(i - page_offset) if i > page_offset else f"front-{i}"
        rows.append((i, book_page, current_section, raw))
    page_count = len(doc)
    doc.close()
    return page_count, rows


def extract_markdown_or_text(path: Path) -> tuple[int, list[tuple[int, str, str, str]]]:
    text = clean_text(path.read_text(encoding="utf-8", errors="replace"))
    sections: list[tuple[str, str]] = []
    cur_heading = path.stem
    buf: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^(#{1,4})\s+(.+)$", line)
        if m:
            if buf:
                sections.append((cur_heading, "\n".join(buf).strip()))
                buf = []
            cur_heading = m.group(2).strip()
        else:
            buf.append(line)
    if buf:
        sections.append((cur_heading, "\n".join(buf).strip()))
    rows: list[tuple[int, str, str, str]] = []
    for idx, (sec, body) in enumerate(sections, start=1):
        if body:
            rows.append((idx, f"sec-{idx}", sec, body))
    return len(rows), rows


def ingest_document(
    db_path: Path,
    file_path: Path,
    doc_id: str,
    title: str,
    author: str = "",
    year: int | None = None,
    domain: str = "esa-machine-era",
    parent_bok: str = "Explicit Security / Cybersecurity at Machine Speed",
    license_name: str = "copyrighted-local-only",
    epistemic_tier: str = "reference",
    page_offset: int = 0,
    max_chars: int = 1600,
) -> dict[str, int | str]:
    file_path = file_path.resolve()
    if not file_path.exists():
        raise FileNotFoundError(f"Source file not found: {file_path}")

    ext = file_path.suffix.lower()
    if ext == ".pdf":
        page_count, page_rows = extract_pdf(file_path, page_offset)
        source_format = "pdf"
    elif ext in (".md", ".markdown", ".txt"):
        page_count, page_rows = extract_markdown_or_text(file_path)
        source_format = ext.lstrip(".")
    else:
        raise ValueError(f"Unsupported format '{ext}'. Use .pdf, .md, or .txt.")

    digest = sha256_file(file_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA foreign_keys = ON;")
    init_db(conn)

    # Replace any prior ingestion of the same doc_id cleanly
    conn.execute("DELETE FROM chunks WHERE doc_id = ?", (doc_id,))
    conn.execute("DELETE FROM documents WHERE doc_id = ?", (doc_id,))

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    conn.execute(
        """
        INSERT INTO documents(
            doc_id, title, author, year, domain, parent_bok, license,
            epistemic_tier, source_format, source_sha256, page_count, page_offset, ingested_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            doc_id,
            title,
            author,
            year,
            domain,
            parent_bok,
            license_name,
            epistemic_tier,
            source_format,
            digest,
            page_count,
            page_offset,
            now,
        ),
    )

    total_chunks = 0
    for pdf_page, book_page, section, body in page_rows:
        for c_idx, piece in enumerate(chunk_text(body, max_chars=max_chars)):
            conn.execute(
                """
                INSERT INTO chunks(doc_id, pdf_page, book_page, section, chunk_index, content)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (doc_id, pdf_page, book_page, section, c_idx, piece),
            )
            total_chunks += 1

    conn.commit()
    conn.close()
    return {
        "doc_id": doc_id,
        "pages": page_count,
        "chunks": total_chunks,
        "sha256": digest[:12],
        "db": str(db_path),
    }


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest a PDF, Markdown, or text file into the local BoK SQLite FTS5 index.")
    parser.add_argument("--file", required=True, type=Path, help="Path to local PDF, Markdown, or text file.")
    parser.add_argument("--doc-id", required=True, help="Stable identifier (e.g., sabsa_2005, nist_800_160_v2r1).")
    parser.add_argument("--title", required=True, help="Human-readable document title.")
    parser.add_argument("--author", default="", help="Author(s) or publisher.")
    parser.add_argument("--year", type=int, default=None, help="Publication year.")
    parser.add_argument("--domain", default="esa-machine-era", help="Domain Body of Knowledge tag.")
    parser.add_argument("--parent-bok", default="Explicit Security / Cybersecurity at Machine Speed", help="Parent BoK hierarchy.")
    parser.add_argument("--license", dest="license_name", default="copyrighted-local-only", help="License/distribution tag.")
    parser.add_argument("--epistemic-tier", default="reference", help="reference | established-consensus | working-hypothesis")
    parser.add_argument("--page-offset", type=int, default=0, help="PDF pages before printed page 1.")
    parser.add_argument("--max-chars", type=int, default=1600, help="Maximum characters per indexed chunk.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="Path to local SQLite BoK database.")
    args = parser.parse_args(list(argv) if argv is not None else None)

    res = ingest_document(
        db_path=args.db,
        file_path=args.file,
        doc_id=args.doc_id,
        title=args.title,
        author=args.author,
        year=args.year,
        domain=args.domain,
        parent_bok=args.parent_bok,
        license_name=args.license_name,
        epistemic_tier=args.epistemic_tier,
        page_offset=args.page_offset,
        max_chars=args.max_chars,
    )
    print(f"Ingested {res['doc_id']}: {res['pages']} pages/sections, {res['chunks']} chunks (sha256:{res['sha256']}) -> {res['db']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
