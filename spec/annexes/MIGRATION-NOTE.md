# Migration note — Spec-443 provenance and I-0 re-base (AO-ATP-004)

**Provenance (historical, non-normative):** Spec-443 descends from the TMF443 v1.0.0 alpha
(AI Agent Profile Template). That lineage is recorded here for traceability only; since the
AO-ATP-004 I-0 re-base (owner decision 2026-12-21) no normative reference to it — or to any other
TMF asset (GB1033, OASF-prefixed ids, eTOM, SID, IG1412, TMF Open APIs, ODA, ODP-EL) — remains in
this repository's normative content.

**What changed in the re-base** (governing document: `AO-ATP-004-I0-rebase-mapping.md` v0.2.0,
status *Decided*, in `Agentic-Operation/agent-conformance`):

- Skill and capability identifiers are OpenDEA entity ids (`dea:information-system-function-*`,
  `capabilities:capability-*`) carrying `catalog_ref` blocks; the former `source_taxonomy` enum and
  extension-namespace ids are retired (new entities go through the owning catalog's CR process).
- Core tasks and process mappings reference `dea-catalog-business-processes` (`processes:*` ids);
  integration touchpoints reference IFI/ISS records (`integration_interface_ref`).
- Classification carries `component_relationship` + `executing_component_refs` (OP-5) and an
  `autonomy_assessment` block assessed with `aocl` (OP-3); the L1–L5 label is retained.
- Deontic constraints are `dea:guardrail-*` refs to `dea-catalog-guardrails` with enforcement
  maturity; data inputs reference data products (SLA-backed) and information models/assets.
- Extension URIs use the ratified namespace `https://github.com/Agentic-Operation/.github/extensions/`
  (OP-1). Spec names and `SPEC44X_SCHEMAS` env vars are unchanged (OP-2).
- The former `delta-vs-TMF443.md` annex is retired into this note; extensions **[EXT]** remain
  marked in `SPEC-443.md` and are tracked against the mapping rows instead.

**Cross-checks:** C1–C20 (triad joins) plus C21–C24 (catalog-reference resolution, lifecycle and
pin checks) — see `annexes/cross-check-manifest.md`; enforced by `conformance-kit/validators/`
and the I-1 gate `check_cross_catalog_refs.py`.
