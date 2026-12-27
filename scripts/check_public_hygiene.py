#!/usr/bin/env python3
"""
Automated copyright, trademark, and public-boundary hygiene gate for
Enterprise Security Architecture for the Machine Era (ESA-ME).

Checks:
1. No forbidden binary/copyrighted/local files tracked or staged (*.pdf, *.db, etc.).
2. No private local filesystem paths, internal scratch markers, or secrets.
3. No trademark-infringing titles or official-affiliation claims for SABSA or TOGAF.
4. Required attribution and non-affiliation notices exist in core public files.
5. Optional n-gram copyright overlap check when ESA_BOK_DB is set locally:
   verifies no tracked public prose copies 18+ consecutive words verbatim from
   any `copyrighted-local-only` document in the local Body of Knowledge index.
"""

from __future__ import annotations

import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_EXTENSIONS = {".pdf", ".epub", ".mobi", ".db", ".sqlite", ".sqlite3", ".wal", ".shm"}
FORBIDDEN_PATH_PREFIXES = ("corpus/raw/", "corpus/index/", "private/", "local/", "drafts/")

SECRET_AND_LEAK_PATTERNS = [
    ("local-mac-path", re.compile(r"/Users/[A-Za-z0-9._-]+/")),
    ("orbstack-mount-path", re.compile(r"/mnt/mac/")),
    ("private-key-header", re.compile(r"BEGIN [A-Z ]*PRIVATE KEY")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("scratch-draft-ref", re.compile(r"scratch/explicit-security-brand")),
]

TRADEMARK_MISUSE_PATTERNS = [
    ("modern-sabsa-title", re.compile(r"(?i)^#.*\bmodern\s+sabsa\b", re.MULTILINE)),
    ("sabsa-2nd-edition-claim", re.compile(r"(?i)^#.*\bsabsa\s+(2nd|second)\s+edition\b", re.MULTILINE)),
    ("official-sabsa-claim", re.compile(r"(?i)\bofficial\s+sabsa\s+(edition|publication|guide)\b")),
]

REQUIRED_ATTRIBUTION_FILES = [
    "README.md",
    "LICENSE",
    "docs/modern-edition-outline.md",
    "docs/esa-primitives-foundation.html",
]

TEXT_EXTENSIONS = {".md", ".html", ".json", ".txt", ".yml", ".yaml"}


def get_tracked_and_staged_files() -> list[str]:
    out = subprocess.check_output(
        ["git", "-C", str(REPO_ROOT), "ls-files", "--cached", "--others", "--exclude-standard"],
        text=True,
    )
    return [line.strip() for line in out.splitlines() if line.strip()]


def strip_html_and_code(text: str, ext: str) -> str:
    if ext == ".html":
        text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<svg[^>]*>.*?</svg>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
    return text


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]{2,}", text.lower())


def check_copyright_overlap(files: list[str], db_path: Path, window: int = 18) -> list[str]:
    errors: list[str] = []
    if not db_path.exists():
        return errors

    conn = sqlite3.connect(str(db_path))
    rows = conn.execute(
        """
        SELECT d.doc_id, c.book_page, c.content
        FROM chunks c
        JOIN documents d ON d.doc_id = c.doc_id
        WHERE d.license LIKE '%copyrighted%'
        """
    ).fetchall()
    conn.close()

    if not rows:
        return errors

    # Build hash set of 18-word windows from copyrighted local books
    copyrighted_ngrams: dict[tuple[str, ...], tuple[str, str]] = {}
    for doc_id, book_page, content in rows:
        toks = tokenize(content)
        if len(toks) < window:
            continue
        for i in range(len(toks) - window + 1):
            gram = tuple(toks[i : i + window])
            if gram not in copyrighted_ngrams:
                copyrighted_ngrams[gram] = (doc_id, str(book_page))

    for rel in files:
        p = REPO_ROOT / rel
        if p.suffix.lower() not in TEXT_EXTENSIONS or not p.is_file():
            continue
        if rel == "scripts/check_public_hygiene.py":
            continue
        raw = p.read_text(encoding="utf-8", errors="replace")
        toks = tokenize(strip_html_and_code(raw, p.suffix.lower()))
        if len(toks) < window:
            continue
        for i in range(len(toks) - window + 1):
            gram = tuple(toks[i : i + window])
            if gram in copyrighted_ngrams:
                doc_id, book_page = copyrighted_ngrams[gram]
                excerpt = " ".join(gram[:12]) + "..."
                errors.append(
                    f"[COPYRIGHT-OVERLAP] {rel} matches {window} consecutive words from "
                    f"{doc_id} p.{book_page}: '{excerpt}'"
                )
                break
    return errors


def main() -> int:
    files = get_tracked_and_staged_files()
    errors: list[str] = []

    for rel in files:
        low = rel.lower()
        p = REPO_ROOT / rel
        if p.suffix.lower() in FORBIDDEN_EXTENSIONS:
            errors.append(f"[FORBIDDEN-FILE] {rel} has forbidden extension '{p.suffix}'")
        for pref in FORBIDDEN_PATH_PREFIXES:
            if low.startswith(pref):
                errors.append(f"[FORBIDDEN-PATH] {rel} sits under private-only prefix '{pref}'")

        if not p.is_file() or p.suffix.lower() not in (TEXT_EXTENSIONS | {".py", ".sh"}):
            continue
        if rel == "scripts/check_public_hygiene.py":
            continue

        content = p.read_text(encoding="utf-8", errors="replace")
        for label, pat in SECRET_AND_LEAK_PATTERNS:
            if pat.search(content):
                errors.append(f"[LEAK:{label}] {rel} matched forbidden pattern")
        for label, pat in TRADEMARK_MISUSE_PATTERNS:
            if pat.search(content):
                errors.append(f"[TRADEMARK:{label}] {rel} matched disallowed trademark title pattern")

    for req in REQUIRED_ATTRIBUTION_FILES:
        p = REPO_ROOT / req
        if not p.exists():
            errors.append(f"[MISSING-CORE] Expected file {req} not found")
            continue
        txt = p.read_text(encoding="utf-8", errors="replace").lower()
        if "not affiliated" not in txt and "trademarks" not in txt:
            errors.append(f"[ATTRIBUTION] {req} is missing required trademark/non-affiliation notice")

    # Optional local copyrighted-corpus overlap scan
    bok_env = os.environ.get("ESA_BOK_DB")
    default_private_db = REPO_ROOT.parent / "esa-machine-era-private" / "corpus" / "index" / "bok.db"
    db_candidate = Path(bok_env) if bok_env else default_private_db
    overlap_checked = False
    if db_candidate.exists():
        overlap_checked = True
        errors.extend(check_copyright_overlap(files, db_candidate, window=18))

    if errors:
        print("PUBLIC HYGIENE CHECK FAILED:")
        for e in errors:
            print("  -", e)
        return 1

    note = f" (including 18-word verbatim overlap scan against {db_candidate.name})" if overlap_checked else " (local BoK DB not present; file/path/trademark/leak checks ran)"
    print(f"PUBLIC HYGIENE CHECK PASSED: {len(files)} files clean{note}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
