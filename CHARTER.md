# Charter: Enterprise Security Architecture for the Machine Era (ESA-ME)

## 1. Purpose

**Enterprise Security Architecture for the Machine Era (ESA-ME)** maintains an open, inspectable, and extensible **Enterprise Security Architecture Body of Knowledge** built for organizations operating with autonomous AI agents, continuous delivery, and interconnected digital dependencies.

It serves three jobs:

1. **Preserve what endures:** Separate the structurally load-bearing primitives from three decades of security architecture literature (including SABSA, TOGAF Risk and Security, NIST Systems Security Engineering, ISO, OECD, Open FAIR, and control-theoretic safety) from static documentation mechanics that collapsed under manual upkeep.
2. **Name and engineer what is missing:** Define normative, testable primitives for machine-speed, probabilistic, delegated systems that 2005 and 2016 manuals never had to solve.
3. **Ship executable architecture alongside prose:** Pair plain-language specifications with machine-validated schemas (FINOS CALM), deterministic policy templates (Cedar/OPA), and worked enterprise cases.

## 2. Subordination to Parent Bodies of Knowledge

ESA-ME is intentionally **subordinate to**:

- **Explicit Security** (parent thesis and characteristics: Explicit, Adaptive, Verifiable, Proportionate, with Explicit Understanding linking Intent to Value Realization).
- **Cybersecurity at Machine Speed** (parent AI-native cybersecurity operating model, including its 12 foundational primitives, speed-tiered governance, destination enforcement gates, and `Intention -> Outcomes -> Execution -> Evidence -> Value` chain).

Subordination means:

- Domain architecture concepts here inherit their vocabulary, accountability boundaries, and human-only decision rules from the parent operating model.
- Technical mechanisms proposed here must honor the parent rule that **narrowing access may happen automatically inside pre-agreed limits, while widening access or accepting risk waits for an authorized person or prior grant**.
- Technical test results here never substitute for human Value Realization judgment.

## 3. Epistemic Standards (Intellectual Honesty)

Every substantive claim, primitive rating, or proposed architectural rule in this repository must carry an explicit epistemic label:

- **Established Consensus:** Backed by published standards, peer-reviewed engineering theory, or verifiable primary sources (with exact citations and dates).
- **Practitioner Estimate:** Structured judgment based on industry experience (for example, 20-year enterprise adoption scores) not backed by controlled empirical survey statistics. Always stated plainly as an estimate open to challenge.
- **Working Hypothesis:** New concepts, primitives, or methods proposed for the machine era (such as Interpretation bounds or automated assumption drift checks) subject to testing, counter-examples, and revision.

## 4. Strict Public/Private Corpus Boundary

ESA-ME enforces a strict two-repository split documented in [PUBLIC-BOUNDARY.md](PUBLIC-BOUNDARY.md):

- **Private Local Workbench (`esa-machine-era-private`):** Holds local-only copyrighted PDFs (gitignored), local SQLite FTS5 indexes (gitignored), ingestion tooling, raw drafts, council critiques, and internal strategy notes.
- **Public Open Edition (`esa-machine-era`):** Holds ONLY original, vetted public specifications, open standards citations, executable schemas/policies, and automated copyright/hygiene checks.

Contributors and AI agents must never commit copyrighted PDFs, verbatim copyrighted book excerpts, local paths, private notes, or credentials to the public repository.

## 5. Open Licensing Decision (Locked)

- **Original Prose & Diagrams:** Creative Commons Attribution 4.0 International (`CC BY 4.0`), keeping enterprise adoption and community citation frictionless without share-alike barriers.
- **Schemas, Policy Templates & Code:** MIT License (`MIT`), matching [LICENSE](LICENSE).

## 6. Attribution & Non-Affiliation Notice

SABSA is a registered trademark of The SABSA Institute. TOGAF is a registered trademark of The Open Group. ESA-ME is an independent open body of knowledge and is not affiliated with, endorsed by, or derived from copyrighted materials of The SABSA Institute or The Open Group.
