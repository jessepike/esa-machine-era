# Enterprise Security Architecture for the Machine Era (ESA-ME)

Subtitle: *An Open Body of Knowledge for Explicit Security at Machine Speed*

An open, extensible **domain Body of Knowledge (BoK)** and proposed modern edition exploring how enterprise security architecture must evolve when autonomous AI agents, software pipelines, and interconnected systems act faster than humans can review, while humans remain accountable for the consequences.

## Governance & Subordination Hierarchy

ESA-ME is an independent domain Body of Knowledge that sits **subordinate to two parent bodies of work**:

1. **Explicit Security** (parent discipline and thesis): *What if the machine age finally gives us the means to practice cybersecurity the way we have understood for decades that it should be practiced, while simultaneously making it increasingly dangerous to do otherwise?* Anchored in four working characteristics (**Explicit**, **Adaptive**, **Verifiable**, **Proportionate**) with **Explicit Understanding** connecting Intent to Value Realization.
2. **Cybersecurity at Machine Speed** (parent operating model): The AI-native cybersecurity operating model defining the 12 core building blocks (including **Action or Omission** and **Interpretation**), speed-tiered authority, destination gates, deterministic hardening, and the `Intention -> Outcomes -> Execution -> Evidence -> Value` chain.

Where a domain architecture convention here conflicts with a durable commitment in the parent operating model, the parent operating model governs.

## Public Subset Only

This public repository holds **only the vetted, original, open-licensed subset** of the ESA-ME effort. Copyrighted reference PDFs, local full-text search indexes, PDF ingestion tooling, unvetted drafts, and internal strategy notes stay strictly in a separate private local workbench. See [PUBLIC-BOUNDARY.md](PUBLIC-BOUNDARY.md) for the exact split and promotion checklist.

## Founding Program Artifacts

- **[VISION.md](VISION.md)**: 3-to-5-year destination and core thesis for ESA-ME.
- **[INTENTION.md](INTENTION.md)**: Target outcomes, outputs, shelfware counter-metrics, and human value realization criteria.
- **[ROADMAP.md](ROADMAP.md)**: Three-phase road-trip plan from normative specifications through executable CALM/Cedar/OPA artifacts to v1.0.
- **[BACKLOG.md](BACKLOG.md)**: Prioritized P0 to P3 work queue stewarded by the ESA-ME Product Manager role.
- **[CHARTER.md](CHARTER.md)** & **[PUBLIC-BOUNDARY.md](PUBLIC-BOUNDARY.md)**: Epistemic standards, subordination rules, copyright boundaries, and promotion gates.

## Specifications, Landscape & Reference Workbenches

- **[docs/modern-edition-outline.md](docs/modern-edition-outline.md)**: Proposed four-part modular and executable blueprint for *Enterprise Security Architecture for the Machine Era (ESA-ME)*.
- **[docs/community-landscape-2026.md](docs/community-landscape-2026.md)**: Verified 2018 to 2026 landscape audit of SABSA, TOGAF 10 and Open Group Security Forum, NIST NCCoE/CAISI Agent IAM, OWASP Agentic Top 10 (2026), CSA MAESTRO, FINOS CALM, Open Security Architecture, and Cedar/OPA.
- **[docs/esa-primitives-foundation.html](docs/esa-primitives-foundation.html)**: Self-contained, interactive, editable light-theme workbench evaluating 15 classic primitives across four independent axes alongside 10 Machine-Age architectural gaps and four interactive SVG reference maps.
- **[corpus/public-standards.json](corpus/public-standards.json)**: Scholarly lineage citations and open/public standards index.

## Automated Copyright & Hygiene Gate

Every commit and pull request is checked by [scripts/check_public_hygiene.py](scripts/check_public_hygiene.py) (enforced via `.githooks/pre-commit` and `.github/workflows/public-hygiene.yml`) to block forbidden file types (`.pdf`, `.db`, `.sqlite`), leaked local paths or secrets, trademark-infringing titles, missing attribution blocks, and (when run locally against a private BoK index) verbatim n-gram overlap against copyrighted third-party texts.

```bash
python3 scripts/check_public_hygiene.py
```

## Attribution & Non-Affiliation Notice

SABSA is a registered trademark of The SABSA Institute. TOGAF is a registered trademark of The Open Group. Enterprise Security Architecture for the Machine Era (ESA-ME) is an independent open body of knowledge and is not affiliated with, endorsed by, or derived from copyrighted materials of The SABSA Institute or The Open Group. All prose, diagrams, and code in this repository are original works with scholarly attribution only; no copyrighted third-party books or standards PDFs are reproduced or stored here.
