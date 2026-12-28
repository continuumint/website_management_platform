# Phase 0 evidence — run 2026-12-28 (run-1)

## Scope

This folder holds the Phase 0 evidence artifacts for the candidate
evaluated on 2026-12-28. Each artifact names the gate it supports and
points at the check that produced it.

## Run record

| Field | Value |
|---|---|
| Phase | 0 |
| Scenario | Phase 0 contract baseline |
| Step | Run-1, evidence drafts |
| Tenant and site | `e2e-admin@example.test`, tenant `31e42144-1c5a-4174-9dd2-02e8d215e25e` |
| Resource aliases | `site_001`, `cfgv_0001`, `ep1#part1`, `agent:r1`, `scheduler:s1`, `op#1`, `ap#p1` |
| Environment | Local Docker stack: gateway `127.0.0.1:8000`, Workbench `127.0.0.1:3199`, PostgreSQL `127.0.0.1:5432`, Redis `127.0.0.1:6399` |
| Project commits | See `commits.txt` in this folder |
| Image and schema digests | `docker-website-management-gateway/docs/PHASE_0_PINS.md` |
| Relevant config | `docker-website-management-gateway/.env`, `website_management_identity_engine/env/settings.local.json` |
| Model policy | `website_management_agent_system/config/policy_v1.json` (fixture; no live provider) |
| Policy revision IDs | Phase 0 policy version table at `docs/PHASE_0_POLICY_VERSIONS.md` |
| Credential revision IDs | Local disposable; see `credentials.md` |

## Gates in this run

| Gate | Required evidence | Artifact | Check |
|---|---|---|---|
| P0-01 | Signed scope and mapping matrix | `docs/PHASE_0_MAPPING_MATRIX.md` | `python checks.py p0-01` (table parses) |
| P0-02 | Schema drift and link checks exit 0; fixture set with valid / denied / duplicate / conflicting / pending results | `docs/PHASE_0_FIXTURES.md`, `docs/PHASE_0_FIXTURE_OUTCOMES.tsv` | `python scripts/check_schema_drift.py`, `python scripts/check_doc_links.py`, `python -m pytest website_management_engine/tests/test_fixtures_p0_02.py -q` (from the engine repo) |
| P0-03 | Marketing commitment | Blocked on Marketing. See `docs/PHASE_0_BLOCKERS.md`. | n/a |
| P0-04 | Signed policy versions | Blocked on policy owner. See `docs/PHASE_0_POLICY_VERSIONS.md` and `docs/PHASE_0_BLOCKERS.md`. | n/a |
| P0-05 | Versioned feature catalog and positive/negative policy fixtures | `docs/PHASE_0_FEATURE_CATALOG.md`, `drafts/p0_05_feature_catalog.json`, `drafts/p0_05_policy_fixtures.json` | `python checks.py p0-05` (catalog validates; fixtures parse; dependency check rejects unknown and cyclic) |
| P0-06 | Reviewed tool catalog, threat cases and denied-action fixtures | `docs/PHASE_0_OPERATOR_TOOL_CATALOG.md`, `drafts/p0_06_tool_catalog.json`, `drafts/p0_06_threat_cases.json` | `python checks.py p0-06` (tool catalog parses; threat cases all map to an existing fixture or skill) |

## Observations

The decision trail at `C:/Users/bibo7/e2e-driver/.audit/phase0-complete-2026-12-28/decisions.tsv`
records what changed, why, the evidence and the result for every
unit. The trail is local. It is not committed.

## Decisions

See `docs/PHASE_0_DECISIONS.md` for the Phase 0 decision record. Each
entry names the accountable owner and the approval or blocking status.
