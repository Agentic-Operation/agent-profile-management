# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow SemVer.

## [Unreleased]

### Changed

- **AO-ATP-004 I-0 re-base** (owner decision 2026-12-21; governing mapping `AO-ATP-004-I0-rebase-mapping.md` v0.2.0 *Decided*): spec text, JSON schema, worked example, conformance-kit validators and docs now reference **OpenDEA entity ids with `catalog_ref` blocks only**. Highlights: `component_relationship` + `executing_component_refs` (OP-5), `autonomy_assessment` block assessed with `aocl` (OP-3), guardrail-ref deontic constraints (`dea:guardrail-*`, real active GRD records), core tasks as BP `processes:*` refs, IFI/ISS `integration_interface_ref`s, ratified extension namespace `https://github.com/Agentic-Operation/.github/extensions/` (OP-1). The `delta-vs-TMF443.md` annex is retired into `spec/annexes/MIGRATION-NOTE.md`; the cross-check manifest is extended to C1–C24 (catalog-reference joins enforced by the I-1 gate). Conformance-kit validators replaced with the canonical re-based versions from agent-conformance (+ `opendea_refs.py`); the lint copy had drifted from the canonical validator — drift eliminated by the replacement. **OP-6:** core-task → BP process assignments in the worked example are proposals for owner confirmation (see PR body).

### Added

- Trust-model alignment: README section mapping Spec-443 (Authority & Delegation, Identity & Provenance) to the Agentic Operations Trust Model, with the delegation-assertion figure (CR-AO-ORG-003).
- Phase 0 communication package: triad overview, audience one-pagers, model management authority
  overview, glossary, FAQ, conformance cheat sheet, worked-example walkthrough, references index,
  architecture diagrams (mermaid).
- Repo scaffolding: `docs/`, `spec/`, `schemas/`, `examples/`, `conformance-kit/`, `api/`, `tools/`,
  `integrations/`, `user-tools/`, `tests/`, GitHub templates and docs-lint workflow, pre-commit config.

### Added (Phase 1)

- `spec/SPEC-443.md` normative draft v1.0.0-alpha with extensions (§6.4 topology, §3.1/§9.2 model refs,
  §10.1a per-environment prerequisites, §10.4 per-env autonomy scope) + annexes
  (delta-vs-TMF443, cross-check-manifest C1–C20, self-check).
- `schemas/profile.schema.json`; worked example `examples/loyalty-agent/profile.{md,json}`.
- `conformance-kit/`: `profile_lint.py`, `crosscheck.py`, pytest suite, CI gate template; active
  `.github/workflows/ci-gate.yml`.
- `api/openapi/profile-api.yaml` (publication & validation API).

### Added (Phase 2)

- `tools/cli/spec443.py`: lint / publish / status / report CLI against the profile API
  (`api/openapi/profile-api.yaml`); lint always runs locally via `profile_lint.py` first.
- CI: ci-gate runs profile_lint + CLI lint; new `cross-triad` job runs crosscheck.py across sibling repos.

### Changed (Phase 2 reshape)

- Comms pack moved to **agent-standard-docs** (canonical); `docs/communication/` is now a pointer.
- `cross-triad` CI job uses **agent-conformance** validators; README/REFERENCES link all service repos.
