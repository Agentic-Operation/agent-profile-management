# Delta annex — Spec-443 vs TMF443 v1.0.0

Spec-443 = TMF443 v1.0.0 (alpha) + the extensions below. Everything else is carried over unchanged.

| Spec-443 location | Extension | TMF443 origin | Class | Rationale |
|---|---|---|---|---|
| Front Matter › Identity & Integrity | companion refs renamed `spec444_bootstrap_ref` / `spec445_agent_card_ref` (were `tmf444_bootstrap_ref` / `tmf445_agent_card_ref`) | TMF443 Front Matter › Companion Artifacts | [M] | align pointer names with Spec-44X |
| §3.1 | Learning Module entries reference Model Management Authority `model_id` + `version` | TMF443 §3.1 (no model ref) | [M-cond: Learning Module present] | model lineage for autonomy cases |
| Front Matter › Classification › agency_class | Learning Module [M] → [M-cond] (mandatory when `intelligence_class` ∈ {Learning, Utility-Based Learning} or §9.2 metrics declared; otherwise justified absence); Reasoning & Decision-Making + Planning remain [M] active | TMF443 Front Matter › Classification (all three modules mandatory for Agentic AI) | [M-cond] | Learning double-counted `intelligence_class`; non-learning goal-directed agents were structurally capped at L2 (Phase 0 decision D1, agent-standard-docs#9) |
| §3.1 | mechanical module-activeness definition ("active, non-stub" = `present: true` + evidence: Reasoning `sub_functions`, Planning `logic_structure`, Learning §9.2 model refs); absent Learning Module requires non-empty `justification` | TMF443 §3.1 (narrative only) | [M] | makes the agency_class rule machine-checkable (Phase 0 decision D1, agent-standard-docs#9) |
| §6.4 | machine-readable `topology` block (swarm/hierarchy/pipeline, members, per-agent autonomy) | TMF443 §6 (narrative only) | [M-cond: posture ≠ Solo] | swarm/hierarchical management needs a declarative topology |
| §9.2 | learning-metric rows reference `model_id` + `version` | TMF443 §9.2 | [R] | drift metrics join to authority records |
| §10.1a | per-environment prerequisites table | TMF443 §10.1 | [M-cond: mobility = Cross-Environment] | multi-environment rollout support |
| §10.4 | per-environment autonomy-certificate scope (`autonomyCaseRef` per environment) | TMF443 §10.4 | [M-cond: autonomy ≥ L3 and Cross-Environment] | impact radius can differ per environment |

Carried-over fixes noted for upstream TM Forum: worked-example version consistency, single canonical
skillDiscovery URI (fixed in Spec-445), and informative-until-GA conformance caveat retained.
