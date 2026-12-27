# Public vs. Private Repository Boundary (`esa-machine-era`)

**Enterprise Security Architecture for the Machine Era (ESA-ME)** uses a strict two-repository split so that private research, copyrighted reference books, and internal strategy stay strictly private while only vetted, original, open-licensed work publishes to GitHub.

## What Lives Where

| Layer / Artifact | Private Local Workbench (`esa-machine-era-private`) | Public Open Edition (`esa-machine-era`) |
|---|---|---|
| Raw copyrighted PDFs (books, paywalled guides) | Stored locally in `corpus/raw/` (gitignored) | Strictly forbidden |
| Local SQLite FTS5 full-text search index (`bok.db`) | Stored locally in `corpus/index/` (gitignored) | Strictly forbidden |
| PDF/Markdown ingestion and local BoK query scripts | Yes (`scripts/ingest_bok.py`, `scripts/query_bok.py`) | Not published here |
| Working drafts, unvetted hypotheses, council critiques | Yes (`drafts/`, `reviews/`) | Never until promoted |
| Internal Explicit Security brand memos & commercial plans | Yes (`notes/`) | Never |
| Public Vision, Intention, Roadmap, Backlog, Charter | Drafted and refined privately first | Yes (clean public subset) |
| Original ESA-ME specifications, blueprints & diagrams | Authored and audited privately first | Yes (CC BY 4.0 / CC BY-SA 4.0) |
| Interactive editable HTML workbenches | Tested and scrubbed privately first | Yes (original prose + scholarly citations only) |
| Open executable schemas & policy templates (CALM, Cedar, OPA) | Developed and tested privately first | Yes (MIT / open license) |
| Public standards & scholarly bibliography | Derived from full manifest | Yes (`corpus/public-standards.json`, bibliographic citations only) |
| Automated public hygiene & copyright gate | Run before every promotion | Yes (`scripts/check_public_hygiene.py`, `.githooks/pre-commit`, CI) |

## Five Rules for Promoting Work to the Public Subset

Every file promoted from the private workbench into the public `esa-machine-era` repository must satisfy all five conditions:

1. **100% original expression:** Prose, diagrams, schemas, and policy templates are written originally for ESA-ME. Copyrighted third-party books and standards are cited by title, author, year, and section or page number only, never reproduced verbatim or claimed as our own work.
2. **Explicit attribution and trademark safety:** Third-party trademarks (including SABSA and TOGAF) are acknowledged as intellectual lineage with a standing non-affiliation notice, never used in titles, subtitles, or edition labels.
3. **Epistemic honesty:** Claims carry explicit standing (Established Consensus, Practitioner Estimate, or Working Hypothesis) so readers never mistake practitioner judgment for empirical survey data.
4. **Zero private or local leakage:** No local filesystem paths, scratch draft version numbers, confidential business notes, client names, or credentials appear anywhere in the diff.
5. **Automated hygiene gate passes:** `scripts/check_public_hygiene.py` passes locally (including the 18-word verbatim overlap scan against the local copyrighted corpus index) and in GitHub Actions CI before publication.

## Attribution & Non-Affiliation Notice

SABSA is a registered trademark of The SABSA Institute. TOGAF is a registered trademark of The Open Group. Enterprise Security Architecture for the Machine Era (ESA-ME) is an independent open body of knowledge and is not affiliated with, endorsed by, or derived from copyrighted materials of The SABSA Institute or The Open Group.
