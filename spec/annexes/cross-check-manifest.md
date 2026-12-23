# Cross-check manifest — agent profile ↔ bootstrap ↔ card

Mechanical joins enforced by `conformance-kit/validators/crosscheck.py` (CI stage 2) for C1–C20, and by
`validators/check_cross_catalog_refs.py` (AO-ATP-004 I-1 gate) for C21–C24. Failure = non-conformant.
All joins are string-equality unless noted. Identifier shapes and `catalog_ref` blocks are defined in
`validators/opendea_refs.py` (AO-ATP-004 I-0/I-2); every OpenDEA reference resolves against the pinned
catalog clone set.

| # | Profile field | Bootstrap field | Card field | Rule |
|---|---|---|---|---|
| C1 | `id` | `id` | `id` (suffix `-bootstrap`/`-card` allowed on artifact ids; base id must match) | equal |
| C2 | `uuid` | `uuid` | `uuid` | equal, UUID v4 |
| C3 | `version` | `version` | `version` | equal |
| C4 | `provider` | `provider` | `provider.organization` | equal |
| C5 | `content_identifier_cid` | `content_identifier_cid` | `content_identifier_cid` | equal when production-bound |
| C6 | `integrity_wrapper` | `security_config.sigstore_integration` | `integrity_wrapper` | consistent issuer/transparency_log |
| C7 | §4.2 skill ids (OpenDEA entity ids + `catalog_ref`) | `skill_bindings[*].skill_id` (+ `catalog_ref`) | `skills[*].id` (+ `catalog_ref`) | set equality; OpenDEA id shape mandatory (I-0) |
| C8 | §4.1 core tasks (`processes:*` ids + `catalog_ref`) | `skill_bindings[*].bound_core_task` | `skills[*].bound_core_task` | equal per skill_id |
| C9 | §5.2 `integration_interface_ref` (IFI/ISS ids + `catalog_ref`) | `tool_bindings` keys | `defaultDataContracts[*].integration_interface_ref` | join on interface ref |
| C10 | §6.1 posture + protocol | `protocol_handlers` keys | `coordination.coordinationProtocol` | consistent |
| C11 | §6.2 variables | — | `coordination.coordinationVariables` | subset match |
| C12 | §6.4 topology | §4 protocol handlers | `coordination.topology_ref` | topology_ref points at this profile's §6.4 |
| C13 | §8.3 `auth_scheme` | `security_config.auth.provider` | `authentication.schemes` | OAuth2/OIDC maps to oauth2_oidc or keycloak |
| C14 | §8.1 guardrail refs (`dea:guardrail-*` + `catalog_ref`) | — | `deonticConstraints.embargoes/burdens` | subset match; guardrail id shape mandatory (I-0) |
| C15 | §8.4 impact radius | — | `impactRadius` | equal (low/medium/high) |
| C16 | §9 metrics | `testing.acceptance_criteria` | — | metric names + thresholds match |
| C17 | §10.4 `autonomy_case_ref` | `lifecycle_hooks.post_bootstrap` autonomy artifact | `autonomyCaseRef` | same URL; required at L3+ |
| C18 | companion refs | companion refs | `spec443_profile_ref` / `spec444_bootstrap_ref` | **bidirectional** |
| C19 | §3.1/§9.2 model refs | `model_bindings` | `modelGovernance` extension | model id + version + CID equal |
| C20 | §10.1a environments | `environments[*].name` | `environment-instances` extension environments | environment names match |
| C21 | every OpenDEA reference (incl. `component_relationship`/`executing_component_refs`, `autonomy_assessment`) | same | same | resolves in the pinned catalog clone set — I-1 gate, XREF-001 |
| C22 | — | — | — | no reference to retired/deprecated targets — XREF-002 |
| C23 | — | — | — | production-bound artifacts must not reference planned/candidate targets — XREF-003 (`--strict`) |
| C24 | — | — | — | catalog version pins must not drift — XREF-004 (`--expect-version`) |
| C25 | `skills[*].catalog_ref` | `skill_bindings[*].catalog_ref` | `skills[*].catalog_ref` | complete reference block equality for each shared skill id, including catalog, pinned version, entity id, lifecycle status and role |

Classification joins: `autonomy_level` label equal across artifacts; `autonomy_assessment` (aocl) and
`component_relationship`/`executing_component_refs` resolved under C21–C24. Non-TMF protocol fields
(A2A/MCP/WoA/REP) are unchanged by the I-0 re-base.
