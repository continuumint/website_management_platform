# Phase 1 exit record

This file assembles the Phase 1 evidence the tenant approver reviews to
authorize one-site intake. It does NOT record an approval. An
approval must come from a named tenant approver against this evidence.

Date assembled: 2026-12-28.
Source: PHASE_TASKS.md (T1-01 through T1-17), the acceptance evidence
register at `docs/DEVELOPMENT_PLAN.md#acceptance-evidence-register`,
and the unit/integration tests in each sibling repository.

## Phase 0 base (already closed)

Phase 0 closed all nine tasks (#6 through #14) on 2026-12-28. The
record at `docs/PHASE_0_DECISIONS.md` names the decisions; the
evidence at `docs/PHASE_0_DEPLOYMENT_EVIDENCE.md` records the
disposable resource owners, isolated rebuild time, timed restore
rehearsal and restricted-role RLS check.

## Phase 1 evidence

| Task | Evidence | Live verification still required |
|---|---|---|
| T1-01 separate credentials, restricted ports, pin builds | PR #2 in docker-website-management-gateway: postgres and redis images pinned by digest. PR merged. | none |
| T1-02 multi-tenant isolation through gateway | PR #2 in website_management_identity_engine: extended scripts/e2e_gateway.py with foreign-token rejection, forged-partition refusal, cross-tenant list denial, post-logout denial. PR merged. | run script against live stack to capture pass/fail |
| T1-03 RLS, scoped relationships, audit/outbox atomicity | PR #2 in website_management_engine: two new tests for conditional transition and outbox atomicity. 5 passed offline. Migration 0002 enforces FORCE ROW LEVEL SECURITY. | PG certification of RLS in tests/test_postgres_certification.py |
| T1-04 unique partition/key, atomic lead+receipt | PR #3 in website_management_engine: three new tests for replay, changed-payload conflict, sweep recovery by original key. 3 passed offline. PG concurrent test in tests/test_postgres_certification.py | run PG concurrent test live |
| T1-05 restricted inbox/detail/count/export | PR #4 in website_management_engine: documented existing tests cover C3-C5 and LEAD-04/06. 10 passed offline. | PG certification of native marketing |
| T1-06 scoped live transport, recovery | PR #2 in website_management_agent_system: documented existing tests cover P1-02, LEAD-03, LEAD-05. 15 phase_1_acceptance passed offline. | live transport certification when gateway is certified |
| T1-07 host-bound relay, async widget | PR #3 in website_management_agent_system: documented LEAD-01/07/09 covered by existing assistant_eval + phase_1_acceptance. 19 tests passed. | browser evidence (LEAD-10) on the workbench side |
| T1-08 validate structured fields outside prompts | PR #4 in website_management_agent_system: documented LEAD-02/08 covered. 15 phase_1_acceptance passed. | prompt/log inspection against live stack |
| T1-09 site selection, activation gating | PR #2 in website_management_workbench: documented UI-01/02, P1-01/03 covered. 155 vitest passed across cited files. | Edge browser run with the live stack |
| T1-10 contacts through Marketing auth | PR #3 in website_management_workbench: documented LEAD-06, P1-03 covered. | delivery retry noted by reviewer |
| T1-11 stop/restart, restore, RPO/RTO | PR #5 in website_management_engine: documented LEAD-03/05 covered; OPS-03/P1-02/P1-04 require live drill. RPO ≤ 15 min, RTO ≤ 4 h from Phase 0 B6. | full live-stack drill with interruption at every write boundary |
| T1-12 locale, RTL, a11y, slow-load, bot | PR #4 in website_management_workbench: 6 new a11y tests + notes for the rest. | full WCAG 2.2 AA scan with axe-core, Arabic RTL manual run, slow-load and bot detection on live stack |
| T1-13 platform release decision | this file | tenant approver authorizes one-site intake |
| T1-14 versioned tenant grants, site settings | not yet closed | code review |
| T1-15 enforce at boundaries | not yet closed | code review |
| T1-16 platform tenant grant admin UI | not yet closed | code review |
| T1-17 two sites and tenants test | not yet closed | live-stack run |

## Reviewer slot

The named tenant approver records authorization against the scoped
permission matrix, the C1-C5 traces, the reconciled lead and receipt
counts, the quality scorecard, the locale and a11y results, browser
proof, outgoing-call counts and the timed restore record. The
authorization names one site, one scope and one revision. A refusal
keeps intake off.

The kill switch, the existing contact fallback and the named rollback
owner are recorded at `docs/PHASE_0_DECISIONS.md` (B9) and at
`docs/PHASE_0_DEPLOYMENT_EVIDENCE.md`.

Re-evaluate after any knowledge, prompt or model change. No other
feature is implicitly enabled.
