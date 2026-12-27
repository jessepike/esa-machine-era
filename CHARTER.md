# Charter: Enterprise Security Architecture for the Machine Era

## 1. Purpose

`esa-machine-era` maintains a rigorous, inspectable, and extensible **Enterprise Security Architecture (ESA) Body of Knowledge** built for organizations operating with autonomous AI agents, continuous delivery, and interconnected digital dependencies.

It serves three jobs:

1. **Preserve what endures:** Separate the structurally load-bearing primitives from three decades of security architecture literature (including SABSA, TOGAF Risk and Security, NIST Systems Security Engineering, ISO, OECD, Open FAIR, and control-theoretic safety) from static documentation mechanics that collapsed under manual upkeep.
2. **Name and engineer what is missing:** Define the architectural primitives required for machine-speed, probabilistic, delegated systems that 2005 and 2016 frameworks never had to solve.
3. **Provide a reusable foundation:** Maintain clean indexing scripts, structured schemas, and editable reference artifacts that can feed essays, a proposed modern edition, interactive explorers, and live engineering workbenches.

## 2. Subordination to Parent Bodies of Knowledge

This Body of Knowledge is intentionally **subordinate to**:

- **Explicit Security** (brand thesis and core characteristics: Explicit, Adaptive, Verifiable, Proportionate, with Explicit Understanding linking Intent to Value Realization).
- **Cybersecurity at Machine Speed** (the parent AI-native cybersecurity operating model, including its 12 foundational primitives, speed-tiered governance, destination enforcement gates, and `Intention -> Outcomes -> Execution -> Evidence -> Value` chain).

Subordination means:

- Domain architecture concepts here inherit their vocabulary, accountability boundaries, and human-only decision rules from the parent operating model.
- Technical mechanisms proposed here must honor the parent rule that **narrowing access may happen automatically inside pre-agreed limits, while widening access or accepting risk waits for an authorized person or prior grant**.
- Technical test results here never substitute for human Value Realization judgment.

## 3. Epistemic Standards (Intellectual Honesty)

Every substantive claim, primitive rating, or proposed architectural rule in this repository must carry an explicit epistemic label:

- **Established Consensus:** Backed by published standards, peer-reviewed engineering theory, or verifiable primary sources (with exact citations and dates).
- **Practitioner Estimate:** Structured judgment based on industry experience (for example, 20-year enterprise adoption scores) that is not backed by controlled empirical survey statistics. Always stated plainly as an estimate open to challenge.
- **Working Hypothesis:** New concepts, primitives, or methods proposed for the machine era (such as Interpretation bounds or automated assumption drift checks) that remain subject to testing, counter-examples, and revision.

## 4. Corpus Hygiene & Copyright Boundary

This repository uses a strict two-layer Body of Knowledge model:

- **Public Layer (tracked in Git):** Bibliographic manifests (`corpus/manifest.json`), reusable ingestion and query scripts (`scripts/`), original synthesis, taxonomies, diagrams, case studies, and editable HTML/Markdown review artifacts.
- **Private Local Layer (strictly `.gitignore`d):** Raw copyrighted PDFs (`corpus/raw/`) and full-text SQLite FTS5 chunk databases (`corpus/index/bok.db`).

Contributors and AI agents must never commit copyrighted PDFs, verbatim copyrighted book excerpts, private personal notes, or credentials to this repository.

## 5. Multi-Agent & Human Review Protocol

Artifacts in `docs/` are built to be reviewed by both human practitioners (CISOs, enterprise architects, engineers, CFOs) and independent AI reviewers across multiple model families. When proposing changes:

1. Challenge assumptions with concrete failure scenarios, not abstract preferences.
2. Keep citations verifiable (exact document title, year, section, or page number).
3. Record disagreements visibly rather than smoothing them over.
