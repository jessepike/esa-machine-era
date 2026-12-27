# Enterprise Security Architecture for the Machine Era (`esa-machine-era`)

An open, extensible **domain Body of Knowledge (BoK)** and proposed modern edition exploring how enterprise security architecture must evolve when autonomous AI agents, software pipelines, and interconnected systems act faster than humans can review, while humans remain accountable for the consequences.

## Governance & Subordination Hierarchy

This repository is an independent domain Body of Knowledge that sits **subordinate to two parent bodies of work**:

1. **Explicit Security** (parent discipline and thesis): *What if the machine age finally gives us the means to practice cybersecurity the way we have understood for decades that it should be practiced, while simultaneously making it increasingly dangerous to do otherwise?* Anchored in four working characteristics (**Explicit**, **Adaptive**, **Verifiable**, **Proportionate**) with **Explicit Understanding** connecting Intent to Value Realization.
2. **Cybersecurity at Machine Speed** (parent operating model): The AI-native cybersecurity operating model defining the 12 core building blocks (including **Action or Omission** and **Interpretation**), speed-tiered authority, destination gates, deterministic hardening, and the `Intention -> Outcomes -> Execution -> Evidence -> Value` chain.

Where a domain architecture convention here conflicts with a durable commitment in the parent operating model, the parent operating model governs. See [CHARTER.md](CHARTER.md) for epistemic rules and contribution standards.

## What Lives Here

- **[docs/esa-primitives-foundation.html](docs/esa-primitives-foundation.html)**: Self-contained, interactive, editable light-theme workbench evaluating 15 classic primitives from SABSA (2005) and the Open Group TOGAF Risk and Security Guide (2016) across four independent axes (Load-Bearing Rigor, External Corroboration, 20-Year Adoption, and AI-Era Leverage) alongside 10 Machine-Age architectural gaps and four interactive SVG reference maps. Open directly in any browser to explore, edit ratings or text, add reviewer challenges, and export updated HTML, Markdown review packets, or JSON.
- **[docs/community-landscape-2026.md](docs/community-landscape-2026.md)**: Verified 2018 to 2026 landscape audit of SABSA, TOGAF 10 and Open Group Security Forum, NIST NCCoE/CAISI Agent IAM, OWASP Agentic Top 10 (2026), CSA MAESTRO, FINOS CALM, Open Security Architecture, and Cedar/OPA.
- **[docs/modern-edition-outline.md](docs/modern-edition-outline.md)**: Proposed 4-part modular and executable blueprint for *Enterprise Security Architecture for the Machine Era (ESA-ME)*.
- **[corpus/manifest.json](corpus/manifest.json)** & **[corpus/README.md](corpus/README.md)**: Bibliographic manifest tracking both local-only copyrighted foundational texts and open public standards so you can build and extend a reusable local Body of Knowledge.
- **[scripts/ingest_bok.py](scripts/ingest_bok.py)** & **[scripts/query_bok.py](scripts/query_bok.py)**: Reusable, domain-agnostic PDF, Markdown, and text ingestion and SQLite FTS5 query CLI (`bm25` ranking, exact book-page offsets, SHA-256 deduplication, metadata filtering). Designed to be reused across projects and extended with new sources.

## Building & Extending Your Local Reusable Body of Knowledge

Copyrighted source books and local search databases are strictly `.gitignore`d and never pushed to GitHub. To build or extend your local reusable index:

```bash
# 1. Ingest a local PDF with an optional printed-page offset
python3 scripts/ingest_bok.py \
  --file /path/to/your-book.pdf \
  --doc-id sabsa_2005 \
  --title "Enterprise Security Architecture: A Business-Driven Approach" \
  --author "Sherwood, Clark, Lynas" \
  --year 2005 \
  --domain esa-machine-era \
  --license copyrighted-local-only \
  --page-offset 25

# 2. Ingest open standards, PDFs, or Markdown notes into the same index
python3 scripts/ingest_bok.py \
  --file /path/to/nist-sp-800-160v2r1.pdf \
  --doc-id nist_800_160_v2r1 \
  --title "NIST SP 800-160 Vol. 2 Rev. 1: Developing Cyber-Resilient Systems" \
  --domain esa-machine-era \
  --license public-domain

# 3. Query your Body of Knowledge from any project or agent
python3 scripts/query_bok.py --search "business attributes traceability" --limit 8
python3 scripts/query_bok.py --stats
```

Point `ESA_BOK_DB=/path/to/your/bok.db` in your environment to share one local index across multiple repositories and AI agent sessions.

## Trademark & Copyright Notice

SABSA is a registered trademark of The SABSA Institute. TOGAF is a registered trademark of The Open Group. This project is an independent research and architectural synthesis effort and is neither affiliated with nor endorsed by The SABSA Institute or The Open Group. All public artifacts in this repository contain original analysis and bibliographic page references only; no copyrighted third-party text is reproduced or stored here.
