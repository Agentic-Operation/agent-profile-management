# Integration: Agent Profile Management ↔ Zero-TAF

**Status:** Proposed integration note (lodged by the Zero-TAF programme, 2026-11-29; adoption is the owner's call)
**Provenance:** Zero-TAF Wave 6 binding programme — record: CR-ZTAF-007 in [`Zero-TAF/ztaf-governance`](https://github.com/Zero-TAF/ztaf-governance); binding assertions: [`Zero-TAF/ztaf-bindings/blob/main/mappings/agentic-operation.md`](https://github.com/Zero-TAF/ztaf-bindings/blob/main/mappings/agentic-operation.md)

## What this integration is

The profile carries an agent's **identity and operational metadata**. Zero-TAF — the sibling trust framework — consumes that identity as the **subject binding of a per-task mandate chain**: every action the agent takes is verified against a signed mandate issued to exactly the profile identity, and the binding fails closed on mismatch.

Direction of authority is one-way from each side: Spec-443 owns the profile; Zero-TAF owns the trust semantics that consume it.

## The mapping (implemented and demonstrated)

| Profile concept | Zero-TAF realisation | Reference |
|---|---|---|
| Profile identity (`agent_profile.id`) | The mandate `subject` the chain verifier binds every action to | ZT-NM-IDE-1, mandate format §4 step 6 |
| Managed-by / operating metadata | Oversight attribution context in escalation bundles | ZT-NM-OVR-1 |
| Profile as the registration record | Registry agent entry carrying the mandate binding and required grade | ZT-NM-ASM-2 |

Reference implementation: [`Zero-TAF/ztaf-reference-harness`](https://github.com/Zero-TAF/ztaf-reference-harness) — `ztaf_harness/ao.py` (`profile_to_subject`); demonstrations: [`Zero-TAF/ztaf-examples`](https://github.com/Zero-TAF/ztaf-examples).

## The security property this gives a profiled agent

Identity in the profile becomes *authority-carrying*: the agent cannot act under another subject's mandate, cannot act without a mandate, and cannot persist authority between tasks (task identities expire with the mandate). Mismatch is denied before execution, not detected after.

## Future extension (via the profile spec's own process)

A normative `trust` block on the profile (mandate reference, required grade, registry pointer) would let profile consumers resolve an agent's standing authority directly — proposed here as an integration note only; the normative change belongs to Spec-443's own change process.
