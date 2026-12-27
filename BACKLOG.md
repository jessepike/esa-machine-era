# Backlog: Enterprise Security Architecture for the Machine Era (ESA-ME)

Owner: **ESA-ME Product Manager** (high-level backlog, prioritization, and public promotion steward; Jesse Pike retains final release, licensing, and strategic direction authority).

## P0: Copyright Hygiene, Boundary & Ownership (Immediate)

- [x] **ESA-001:** Establish public vs. private repository split and document promotion rules in `PUBLIC-BOUNDARY.md`.
- [x] **ESA-002:** Ship automated copyright, trademark, leak, and 18-word local corpus overlap scanner (`scripts/check_public_hygiene.py`), local pre-commit hook, and GitHub Actions CI gate.
- [x] **ESA-003:** Scrub public repo of local PDF ingestion tooling and private draft references; replace raw corpus manifest with scholarly/open `corpus/public-standards.json`.
- [x] **ESA-004:** Create and register dedicated **ESA-ME Product Manager** agent (`esa-me-pm`) via Forge to own ongoing backlog triage, roadmap hygiene, external review coordination, and private-to-public promotion readiness.
- [x] **ESA-005:** Lock public open license at `CC BY 4.0` for prose and diagrams plus `MIT` for schemas and code in `CHARTER.md`, `LICENSE`, and `docs/modern-edition-outline.md`.

## P1: Part I & Part II Normative Specifications (Phase 1 Core)

- [ ] **ESA-010:** Draft Part I (*Foundations & Machine-Era Axioms*), explicitly subordinating ESA-ME to Explicit Security and Cybersecurity at Machine Speed.
- [ ] **ESA-011:** Draft Normative Spec 1: *Config-as-Identity (Behavioral Principals & Drift Invalidation)*.
- [ ] **ESA-012:** Draft Normative Spec 2: *Delegated Authority Envelopes (Task-Scoped, Non-Transitive, Revocable)*.
- [ ] **ESA-013:** Draft Normative Spec 3: *Context-Window Trust Boundaries & Bounded Interpretation vs. Evidence*.
- [ ] **ESA-014:** Draft Normative Spec 4: *Speed-Tiered Destination Gates & Probabilistic/Deterministic Partitioning*.
- [ ] **ESA-015:** Draft Normative Spec 5: *Symmetric Failure Engineering (Actions, Omissions, Wrongful Refusal, Outsider Harm)*.
- [ ] **ESA-016:** Draft Normative Spec 6: *Out-of-Band Independent Trust Signals (TS1 to TS4) & Evidence Decay*.
- [ ] **ESA-017:** Draft Normative Spec 7: *Explicit Understanding & Stale-Assumption Rehearsals*.

## P2: Executable Schemas, Crosswalks & External Validation (Phase 2)

- [ ] **ESA-020:** Author and CI-validate FINOS CALM JSON Schema decorators for ESA-ME authority boundaries and context ingress.
- [ ] **ESA-021:** Author and test Cedar and OPA (Rego) destination-gate reference policies (with automated unit tests in CI).
- [ ] **ESA-022:** Build verifiable 2026 crosswalk tables mapping ESA-ME to NIST NCCoE/CAISI Agent IAM, NIST SP 800-160, OWASP Agentic Top 10 (2026), CSA MAESTRO, Open Zero Trust, and OSA.
- [ ] **ESA-023:** Run independent multi-model council review and 2 to 3 practicing CISO/architect peer reviews on v0.5 RFC; publish resolution log.

## P3: Economics, Worked Cases & Community Release (Phase 3)

- [ ] **ESA-030:** Publish Part IV CFO-grade Value Realization model integrating Open FAIR loss avoidance with safe autonomous throughput and wrongful-refusal economics.
- [ ] **ESA-031:** Publish full worked case playbooks (Flood Relief Lodging, 4-Hour Recovery Bid, $250 Autonomous Refund Agent).
- [ ] **ESA-032:** Publish Road-Trip Single-Value-Stream Adoption Guide and tag ESA-ME v1.0.
