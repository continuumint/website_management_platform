# Phase 0 blockers

A blocker names the decision a person must make, the person who
owns it, and what unblocks once it is made. Nothing here is resolved
by code or by a draft.

See the [issue review and owner actions](PHASE_0_REVIEW.md) for
the proposed evidence and dependency order.

## Open blockers

| ID | Gate | Task | Owner | What is needed | What it unblocks |
|---|---|---|---|---|---|
| B1 | P0-01 | T0-01 | Platform lead | Pilot tenant and site are approved (ideabosque.com). The second synthetic tenant and resource aliases are also approved on 2026-12-28. The access and rollback roster remain unapproved. | T0-02, T0-06, T0-07 |
| B2 | P0-01 | T0-01 | Site | Approve the widget fallback contact path, the rollback owner, and the languages shown in fallback | T0-07 |
| B3 | P0-03 | T0-04 | Platform: bibow (admin) | [Platform-owned Marketing scope](PHASE_0_REVIEW.md#platform-owned-marketing-scope) supersedes external Marketing Engine integration. Define the native protected store, authorization, receipt, notification and recovery contract. Deployment verification belongs to Phase 1. | T1-04, T1-05, T0-07 |
| B4 | P0-04 | T0-05 | Privacy | Approve the model, provider, region, no-training terms, disclosure version and consent version. The plan calls them approved or explicitly blocked; the current record is blocked from use. | T1-07, T1-08, T0-07 |
| B5 | P0-04 | T0-05 | Privacy and site | Approve the quality thresholds, budgets and the labeled evaluation set. The current record is blocked from use. | T1-07, T0-07 |
| B7 | P0-06 | T0-09 | Agent, security and privacy | Review the operator tool catalog and record the review | T0-07, Phase 7 |
| B8 | P0-05 | T0-08 | Platform and security | Review the feature catalog and the role/action matrix and record the review | T0-07, T1-01 |
| B9 | P0-02/03 | T0-06 | Site and operations | Disposable volumes and bind mounts are assigned to bibow (admin); isolated rebuild and timed restore rehearsal are recorded. CI principal and reference commit remain pending Phase 1 deployment certification. | T0-07 |

## Resolved blockers

| ID | Gate | Task | Owner | What was decided | Evidence |
|---|---|---|---|---|---|
| B1 | P0-01 | T0-01 | Platform lead | Second synthetic tenant `tenant-b` at `ep2#part2` mapped to site `https://second.example.test`; resource aliases `storage-b`, `preview-b` approved. Pilot remains ideabosque.com. Access and rollback roster remain unapproved. | `docs/PHASE_0_DECISIONS.md#b1-second-synthetic-tenant` |
| B1 | P0-01 | T0-01 | Platform lead | Pilot tenant and site approved as ideabosque.com | `docs/PHASE_0_DECISIONS.md#b1-pilot-tenant-and-site` |
| B9 | P0-02/03 | T0-06 | Site and operations | Disposable volumes and bind mounts assigned; isolated rebuild took 110s; `pg_dump`+`pg_restore` rehearsal restored 43 tables in 1.9s; the `wme_runtime` role cannot bypass RLS. CI principal and reference commit remain Phase 1. | `docs/PHASE_0_DEPLOYMENT_EVIDENCE.md` |
| B6 | P0-04 | T0-06 | Tenant and operations | Handoff retention is 90 days for received and cancelled and 180 days for failed. Recovery point is at most 15 minutes and recovery time is at most 4 hours. | `docs/PHASE_0_DECISIONS.md#b6-retention`, `docs/PHASE_0_DECISIONS.md#b6-recovery` |

## Not a blocker

| Item | Why it is recorded here |
|---|---|
| Restricted database role for the deployed gateway | Phase 1 task T1-01 owns it. The test role `wme_runtime` already exists in the certification suite. |
| Foreign-token rejection through the deployed gateway | Phase 1 task T1-02 owns it. |
| Image digest pins | The current pins record what the stack runs. Moving from tags to digests is Phase 1 task T1-01. |

## Resolving a blocker

1. The owner records the decision with a date and a sanitized evidence link in `PHASE_0_DECISIONS.md`.
2. The row here moves to "Resolved" with the same link.
3. The task's GitHub issue moves out of the blocked state.
