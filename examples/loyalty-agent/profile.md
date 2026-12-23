# Worked example — Loyalty Management Agent (Spec-443 profile instance, AO-ATP-004 I-0 re-based)

Machine-readable instance: [`profile.json`](profile.json) (validated against `schemas/profile.schema.json`).
Companions: Spec-444 bootstrap
([agent-bootstrap-management](https://github.com/Agentic-Operation/agent-bootstrap-management/blob/main/examples/loyalty-agent/bootstrap.yaml)),
Spec-445 card
([agent-discovery-card](https://github.com/Agentic-Operation/agent-discovery-card/blob/main/examples/loyalty-agent/card.json)).
All capability/process/constraint references are OpenDEA entity ids with `catalog_ref` blocks
(AO-ATP-004 I-0/I-2); resolution and lifecycle are enforced by the I-1 cross-catalog gate.

- **Identity:** id `loyalty-management-agent-v1`, uuid `9e3b2f5d-4a8c-4f6e-8b1d-7c9a2e5f3b6d`,
  version `1.0.0-stable`, Sigstore integrity wrapper — identical in all three artifacts (cross-check C1–C6).
- **Classification:** L3 Consultant / Agentic AI / Utility-Based Learning / Worker Agent /
  Cross-Environment / `component_relationship: component-adjacent` with
  `executing_component_refs: [dea:information-system-component-customer-relationship-management-crm-system]`.
  `autonomy_assessment`: aocl L3 (vectors L3/L3/L2), interaction model HOTL, assessment ref + catalog_ref
  to `aocl` (OP-3).
- **Executive summary:** shift from transactional point-tracking to predictive relationship
  management; three outcomes: retention +15–25%, revenue/member +8–12%, campaign setup −70% (§9.3 rows).
- **Capabilities:** 4 core tasks as business-process refs — `processes:process-pr-improve-t6uvan`
  (member lifecycle orchestration), `processes:process-pr-operate-bbe384` (real-time redemption
  validation), `processes:process-pr-design-pxydu3` (tier management and status optimization),
  `processes:process-pr-build-nygvw7` (churn risk intervention / winback) — and 7 skills as ISF entity
  ids with `catalog_ref` blocks (6 owner-admitted loyalty records at `lifecycle_status: planned`, plus the
  existing CRM entitlement-validation function for redemption validation). All seven System Function
  references use the consumer-approved v1.4 catalogue snapshot; planned lifecycle remains planning-only.
- **Coordination:** participates in a hierarchy under `campaign-orchestrator-agent-v1` via A2A JSON-RPC;
  variables `DAILY_REDEMPTION_BUDGET`, `MEMBER_CONSENT_FLAG`; topology block in §6.4 ([EXT]).
- **Security:** OAuth 2.0/OIDC; impact radius Medium; 3 embargo + 3 burden guardrail refs
  (`dea:guardrail-*`, real active records in `dea-catalog-guardrails`: AC-3.1, AC-6, AC-4.8 /
  AU-3.1, AU-2, AC-4.1) replacing the former free-text deontic tokens.
- **Learning models ([EXT]):** `churn-scorer@2.3.1`, `ltv-predictor@1.7.0` — resolved via the Model
  Management Authority in the Spec-444 `model_bindings`.
- **Per-environment prerequisites ([EXT] §10.1a):** dev ≥90% identity-graph coverage, stage ≥95%
  (CRM system component readiness check), prod ≥95% + clean consent audit.
