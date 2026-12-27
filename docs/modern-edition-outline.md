# Proposed Modern Edition: Enterprise Security Architecture for the Machine Era (ESA-ME)

Subtitle: *An Open Body of Knowledge for Explicit Security at Machine Speed*  
Status: Proposed Edition Blueprint v0.2 (updated with 2018 to 2026 community landscape synthesis)  
Parent Bodies of Knowledge: **Explicit Security** and **Cybersecurity at Machine Speed**

## 1. Naming, Lineage, and Trademark Posture

- **Proposed Name:** *Enterprise Security Architecture for the Machine Era (ESA-ME)*.
- **Why this name:** "Enterprise Security Architecture" is the established discipline name recognized by CISOs and architects without touching registered third-party trademarks (`SABSA` of The SABSA Institute or `TOGAF` of The Open Group). Avoiding labels such as "Modern SABSA" or "SABSA 2nd Edition" prevents trademark confusion while making clear that the architecture was rebuilt from first principles for autonomous, machine-speed systems rather than lightly patched.
- **Standing Attribution & Non-Affiliation Notice:** This work honors the foundational business-driven architecture lineage of Sherwood, Clark, and Lynas (SABSA, 2005) and The Open Group (TOGAF Risk and Security Guide, 2016). It is an independent open body of knowledge and is not affiliated with, endorsed by, or derived from copyrighted materials of The SABSA Institute or The Open Group.

## 2. Why This Edition Exists Now

Our [2018 to 2026 community landscape audit](community-landscape-2026.md) confirms two decisive facts:

1. No second edition of the 2005 SABSA textbook or agentic rewrite of the 2016 TOGAF Risk and Security Guide has been published through 2026.
2. Active 2024 to 2026 efforts split cleanly into two disconnected camps: top-down human-speed governance (SABSA, TOGAF 10, NIST AI RMF) and bottom-up technical threats or code (OWASP Agentic Top 10 2026, CSA MAESTRO, FINOS CALM, OPA, Cedar, OSA).

ESA-ME bridges that exact divide by combining the **13 enduring load-bearing primitives** from classic enterprise security architecture with the **10 machine-age architectural extensions** required when machines prepare, decide, and act faster than people can review.

## 3. Proposed 4-Part Modular & Executable Structure

Rather than shipping a static 36-cell document matrix, ESA-ME is organized into four modular, versioned, executable parts:

### Part I. Foundations & Machine-Era Axioms
- Explicit subordination to **Explicit Security** (Explicit, Adaptive, Verifiable, Proportionate, and Explicit Understanding) and **Cybersecurity at Machine Speed** (12 core primitives and `Intention -> Outcomes -> Execution -> Evidence -> Value`).
- Clear separation of what endures from 2005 and 2016 (13 load-bearing primitives, including the 6 dormant goldmines unlocked by living graphs) versus what must be inverted (static 6x6 deliverable matrices and slow monthly Architecture Review Boards).
- Epistemic tagging standard distinguishing Established Consensus, Practitioner Estimates, and Working Hypotheses.

### Part II. Normative Machine-Age Architectural Primitives
One crisp, testable specification per structural gap:
1. **Config-as-Identity (Behavioral Principals):** Versioned configuration hashes covering model, prompt, memory, and tool manifests where drift automatically invalidates or re-scopes authority.
2. **Delegated Authority Envelopes:** Narrow, task-scoped, spend/rate-bounded, non-transitive, rapidly revocable grants anchored to named human grantors.
3. **Context-Window Trust Boundaries & Bounded Interpretation:** Treating RAG, MCP, and tool outputs as untrusted ingress and separating verified **Evidence** from probabilistic **Interpretation** (which may trigger pre-agreed narrowing once checked, never widen access or self-prove).
4. **Speed-Tiered Destination Gates & Probabilistic/Deterministic Split:** Enforcing hard invariants in code at the destination (seconds: pre-authorized caps; minutes: pause + on-call; hours: business/legal/risk; days: executive appetite; narrowing fast, widening waits for a human).
5. **Symmetric Failure Engineering (Actions & Omissions):** Modeling wrongful refusal, delayed legitimate service, missing work, and outsider harm symmetrically alongside breaches.
6. **Independent Out-of-Band Trust Signals (TS1 to TS4) & Decay:** Collector-signed evidence generated outside the agent's execution plane, forbidding self-certification and automatically reopening decisions when dependencies shift or evidence expires.
7. **Explicit Understanding & Stale-Assumption Detection:** Linking high-consequence claims to their hidden operational assumptions and triggering rehearsals when shared dependencies change.

### Part III. Executable Architecture & 2026 Ecosystem Crosswalks
Working code and schemas shipped alongside prose so platform engineers can adopt them directly:
- **FINOS CALM** architecture decorators and JSON Schemas encoding authority boundaries, context ingress, and control loops in Git/CI.
- **Cedar and OPA (Rego)** reference destination-gate templates enforcing spend caps, non-transitive delegation, and narrow-only automatic responses.
- **MCP & Living Graph Contracts** separating read/check tools for agents from authenticated human-only decision endpoints.
- **Explicit Crosswalks** to NIST NCCoE/CAISI Agent IAM Tenets (2026), NIST SP 800-160 Vol. 1 & 2, NIST AI RMF / AI 600-1, OWASP Top 10 for Agentic Applications (2026), CSA MAESTRO (2025), Open Group Zero Trust Commandments, and Open Security Architecture (OSA) patterns.

### Part IV. CFO-Grade Value Realization, Worked Cases & Adoption Route
- **Value Realization Economics:** Separating Outputs, Results, Outcomes, and human Value Realization; integrating Open FAIR loss avoidance with safe autonomous throughput unlocked, build/run/governance cost, leakage, and wrongful-refusal cost.
- **Worked End-to-End Cases:** Flood relief emergency lodging (hidden "confirmed" assumption and proportionality), 4-hour recovery contractual bid (separating target, scoped test evidence, commitment authority, and disclosure authority), and the $250 autonomous refund agent (design exposure versus unverified live exposure).
- **Road-Trip Adoption Method:** Starting with one consequential value stream, verifying baseline efficacy before trusting legacy controls, planning the next leg in detail while keeping later stops adaptive, and replacing periodic Architecture Review Boards with continuous conformance checks.

## 4. Open Licensing & Governance Proposal

- **Prose & Diagrams:** Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0) or CC BY 4.0 (aligned with repository `LICENSE`, open for Jesse's final choice).
- **Schemas, Policy Templates & Reference Code:** MIT or Apache 2.0.
- **Versioning:** Semantic versioning in Git with multi-model and peer-practitioner review packets tracked openly.
