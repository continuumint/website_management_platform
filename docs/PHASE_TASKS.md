# Cross-project phase task tracker

The [product and development plan](DEVELOPMENT_PLAN.md#phase-register) owns scope, acceptance criteria and go/no-go decisions. This tracker owns implementation tasks, dependencies and evidence references. Phase numbers are product phases, not historical local build milestones.

## Tracking rules

Each ID is stable. All tasks start **OPEN** for the next candidate unless a named owner attaches qualifying evidence. Local implementations can be reused; do not mark deployment tasks complete from offline tests. Use `OPEN`, `IN PROGRESS`, `BLOCKED`, `READY FOR REVIEW`, `DONE`. Record assignee, candidate, evidence link, reviewer and date in the run ledger below. A task is done only when its output is reviewed and its mapped checks pass at the required scope. Phase sign-off remains separate.

Update the **Progress** column in the phase table as work changes:

| Progress | Meaning |
|---|---|
| `OPEN` | Not started for this candidate. |
| `IN PROGRESS` | Assigned and actively being worked on. |
| `BLOCKED` | Cannot proceed; record the blocker and next action in the ledger. |
| `READY FOR REVIEW` | Deliverable and evidence submitted; review still pending. |
| `DONE` | Reviewer accepts the deliverable and required evidence. |

Progress describes task workflow, not a percentage or a phase release decision. Keep the ledger for assignees and evidence; change the phase table when the status changes.

**Project / component** identifies the repositories or platform parts to change; **Owner** identifies the accountable team or role. Multiple entries mean coordinated work, not multiple independent approvals. External Marketing, site and operations work is labeled separately from platform documentation.

| Project label | Repository or scope |
|---|---|
| Identity | `website_management_identity_engine` |
| Website Engine / Engine | `website_management_engine` |
| Agent | `website_management_agent_system` |
| Workbench | `website_management_workbench` |
| Gateway | `docker-website-management-gateway` |
| Marketing / Marketing Engine | External `marketing_engine`; changes require its owner's approval |
| Platform docs | `website_management_platform` |
| Site / deployment / operations | Reference-site repository, CI, cloud resources or operational work; not automatically a Gateway code change |

## Phase 0

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T0-01 | OPEN | Platform docs / site | Platform / tenant | None | Name decision owners; select pilot host, locales, second tenant, fallback and resource aliases. | P0-01 |
| T0-02 | OPEN | Identity / Gateway | Identity / Gateway | T0-01 | Map memberships, roles, service principals, tenant selectors and restricted database/migration identities. | P0-01/02 |
| T0-03 | OPEN | Website Engine / Agent / Workbench | Engine / Agent / Workbench | T0-02 | Pin schema and client revisions; build valid, forbidden, conflict and pending fixtures; check links and schema drift. | P0-02 |
| T0-04 | OPEN | Marketing Engine | Marketing | T0-01 | Agree local-only schema, atomic receipt, lookup, inbox and notification contract with named delivery owner. | P0-03 |
| T0-05 | OPEN | Site / privacy / model policy | Privacy / site | T0-01 | Approve model terms, locale notices, consent, field policy, quality set, budgets, retention and fallback. | P0-04 |
| T0-06 | OPEN | Gateway / deployment | Operations / release | T0-02 | Pin images, reference commit and private packages; record restore targets, CI identity and disposable resources. | P0-02/03/04 |
| T0-07 | OPEN | Platform docs / decisions | Platform lead | T0-03–06, T0-08, T0-09 | Review baseline and record scope-limited decision; leave unresolved integrations disabled. | P0-01–06 |
| T0-08 | OPEN | Platform docs / feature policy | Platform / security | T0-02 | Define feature IDs, platform grant authority, default-deny tenant grants, default-off site settings, dependencies and role/action matrix. Reject unknown and cyclic dependencies in fixtures. | P0-05 |
| T0-09 | OPEN | Agent / tool policy | Agent / security / privacy | T0-08 | Define operator tool catalog across domains, scope and confirmation rules, model terms, redaction and budgets. Separate public visitor sessions. | P0-06 |

T0 tasks above establish the contract baseline. Assign individual people to the role labels before starting. T0-03 through T0-06 may run in parallel after mappings are agreed.

## Phase 1

**Entry:** T0-07. Isolation, Marketing and visitor work may proceed in parallel on synthetic data.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T1-01 | OPEN | Gateway / deployment | Gateway / operations | T0-02 | Separate bootstrap, migration and runtime credentials; restrict ports and pin builds. Inspect actual role grants and module readiness. | P1-01, TEN-01–03 |
| T1-02 | OPEN | Identity / Gateway | Identity | T1-01 | Exercise two tenants, foreign issuer, session revocation, account disablement and membership removal through gateway on next request. | P1-01, GW-C1–C5 |
| T1-03 | OPEN | Website Engine / persistence | Engine | T1-01 | Verify RLS, pooled context, scoped relationships and cache keys; test conditional handoff transitions and audit/outbox atomicity. | TEN-01–03, P1-02 |
| T1-04 | OPEN | Marketing Engine / intake | Marketing | T0-04 | Implement or certify unique partition/key, atomic lead+receipt and changed-payload conflict under concurrent requests. | C1–C2, LEAD-03 |
| T1-05 | OPEN | Marketing Engine / inbox | Marketing | T1-04 | Prove restricted inbox/detail/count/export; exclude website intake and replay from CRM forwarding. Capture outbound call traces. | C3–C5, LEAD-04/06 |
| T1-06 | OPEN | Agent / Website Engine | Agent / Engine | T1-03, T1-05 | Connect scoped live transport; recover original keys after timeout and stale submitting. Surface write failures; keep unknown pending. | P1-02, LEAD-03/05 |
| T1-07 | OPEN | Site widget / Agent | Site / Agent | T0-05 | Implement host-bound relay, async widget, disclosure, approved knowledge and answer/decline evaluation. Limit before model calls; test injection and fallback. | LEAD-01/07–10 |
| T1-08 | OPEN | Site widget / relay | Site / privacy | T1-07 | Validate structured fields outside prompts; require exact revision confirmation and versioned localized consent. Inspect redaction and expiry. | LEAD-02/08, P1-04 |
| T1-09 | OPEN | Workbench / site navigation | Workbench | T1-02, T0-04 | Add explicit site selection, pagination, assistant setup/activation and role-specific controls; block activation without readiness. | UI-01/02, P1-01/03 |
| T1-10 | OPEN | Workbench / Marketing Engine | Workbench / Marketing | T1-05, T1-09 | Read contacts through Marketing authorization; notify named operators with site/time/link only. Fail notifier without affecting receipt. | LEAD-06, P1-03 |
| T1-11 | OPEN | Deployment / recovery | Operations | T1-06, T1-08, T1-10 | Rehearse stop/restart, lost response, restore both services, retention and rollback. Measure RPO/RTO and receipt latency; reconcile counts. | LEAD-03–05, OPS-03, P1-02/04 |
| T1-12 | OPEN | Site widget / accessibility | Security / site | T1-07–11 | Run locale, Arabic RTL, keyboard/screen-reader, slow-load, bot and quality checks on the same candidate. | LEAD-01–10, P1-01–04 |
| T1-13 | OPEN | Platform release decision | Tenant approver | T1-12, T1-17 | Review sanitized evidence and explicitly authorize or refuse one-site intake; retain kill switch and fallback owner. | Phase 1 exit |
| T1-14 | OPEN | Website Engine / Identity | Engine / Identity | T0-08, T1-03 | Add versioned tenant grants and separate site settings, platform-only grant mutations, audit and revision checks. Report entitlement, configuration, readiness and effective state separately. | P1-05 |
| T1-15 | OPEN | Website Engine / Agent / Gateway | Engine / Agent / Gateway | T1-14, T1-06 | Enforce grant, site enablement, readiness and caller rights at API, job and dispatch boundaries. Revoke blocks new work; reconcile in-flight effects. | P1-05 |
| T1-16 | OPEN | Workbench / feature settings | Workbench | T1-14, T1-09 | Add platform tenant grant administration and separate site feature configuration. Show permissions, missing prerequisites and stale updates. Never auto-enable on regrant. | P1-05, UI-01/02 |
| T1-17 | OPEN | Platform integration tests | Security / operations | T1-15, T1-16 | Test two sites and tenants, direct API bypass, concurrent updates, tenant-admin grant denial, revocation and regrant. Verify audit, retained data and safe in-flight handling. | P1-05 |

## Phase 2

**Entry:** T0-07 plus Marketing account access and budget policy. Independent of content work.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T2-01 | OPEN | Marketing Engine / ad registry | Marketing | T0-04 | Fix C28 credential resolution and cache isolation by tenant/provider/account/revision; test rotation and revocation. | ADS-01 |
| T2-02 | OPEN | Marketing Engine / OpenAI Ads | Marketing | T2-01 | Certify OpenAI eligibility, reads, preview, paused writes and account-specific capability. | ADS-04 |
| T2-03 | OPEN | Marketing Engine / Google Ads | Marketing | T2-01 | Implement Google authorization, customer mapping, GAQL reports and independent test/live account certification. | ADS-01/04 |
| T2-04 | OPEN | Marketing Engine / ad decisions | Marketing / security | T2-01 | Bind human decision to nested draft and maximum spend; reject forged actors, changes, replay and overlapping increases. | ADS-02 |
| T2-05 | OPEN | Agent / Website Engine | Agent / Engine | T2-01 | Expose scoped readiness and draft/report references only; no duplicate campaign state or service approval. | P2-01 |
| T2-06 | OPEN | Workbench / advertising | Workbench | T2-04, T2-05 | Add account-specific readiness, exact draft review, spend limits and partial reports with server-side role checks. | UI-01/02, P2-01 |
| T2-07 | OPEN | Marketing Engine / provider execution | Marketing / budget owner | T2-02–06 | Drill timeouts, throttling, pause and readback; sign off per provider/account/operation, separately authorize activation. | ADS-02–04 |
| T2-08 | OPEN | Website Engine / Workbench / Marketing Engine | Engine / Workbench / Marketing | T1-17, T2-07 | Register advertising readiness per account; deny disabled or unready execution and prove enabling alone cannot spend. | ADS-02/04, P2-01 |

## Phase 3

**Entry:** Phase 1 integrity primitives proven; Git remains authoritative.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T3-01 | OPEN | Site / Agent import | Site / Agent | T1-03 | Pin Git tree and independently inventory all paths, locales, media, teasers, navigation and scripts. | IMP-01 |
| T3-02 | OPEN | Website Engine / content storage | Engine | T3-01 | Store raw and normalized hashes, provenance, discrepancies and immutable versions; enforce scoped private artifacts. | IMP-01, TEN-03 |
| T3-03 | OPEN | Agent / import | Agent | T3-02 | Repeat import idempotently; report malformed records and missing translations without inventing approvals. | IMP-01 |
| T3-04 | OPEN | Website Engine / governance | Engine / security | T3-02 | Implement and test review generations, human roles, concurrency, immutable snapshots and withdrawals. | REV-01–03 |
| T3-05 | OPEN | Workbench / content editor | Workbench | T3-04 | Add draft edit, diff and exact-version review with stale/conflict states and origin checks. | UI-01/02, P3-01 |
| T3-06 | OPEN | Site / editorial | Editorial / site | T3-03–05 | Reconcile inventory and approve exceptions; verify no live source writes or publication. | IMP-01, P3-01 |
| T3-07 | OPEN | Website Engine / Workbench | Engine / Workbench | T1-17, T3-04 | Apply content feature policy to edits and review; show blockers and deny disabled actions without deleting versions. | REV-01–03, P3-01 |

## Phase 4

**Entry:** Phase 3 accepted; disposable repo, Worker and credentials available.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T4-01 | OPEN | Site / deployment | Site / operations | T3-06 | Script disposable resource creation, protected preview and least-privilege CI identity. | REL-04, P4-01 |
| T4-02 | OPEN | Agent / site build | Agent / site | T4-01 | Seal complete manifest and build inputs; compare normalized hashes across clean builds. | REL-02 |
| T4-03 | OPEN | Website Engine / releases | Engine | T4-02 | Enforce separate release approval, exact target, fenced claims, observations and guarded active pointer. | REL-03/04, DEP-02/03 |
| T4-04 | OPEN | Site / Gateway CI | Site / gateway | T4-03 | Implement protected PR/merge and CI claim, pinned actions and restricted deployment secrets. Test changed input and revoked approvals. | REL-03/04 |
| T4-05 | OPEN | Agent / deployment verification | Agent / operations | T4-04 | Read provider and runtime identities, verify routes/media, reconcile lost receipts and stale callbacks. | DEP-01–03 |
| T4-06 | OPEN | Workbench / releases | Workbench | T4-03 | Show target, manifest diff, distinct dispatched/verified/unknown states and rollback authorization. | UI-01/02, P4-01 |
| T4-07 | OPEN | Site / release recovery | Release owner | T4-05/06, T4-13 | Run failed-verification and authorized rollback drill, measure time and restore outstanding work. | DEP-04, OPS-02/03 |
| T4-08 | OPEN | Website Engine / Gateway | Engine / Gateway | T1-17, T4-03 | Enforce publishing enablement at CI claim and dispatch; disabling blocks new claims and reconciles in-flight attempts. | REL-04, DEP-02/03 |
| T4-09 | OPEN | Site / GitHub App | Site / security | T4-01 | Configure a disposable GitHub App installation restricted to the repo. Verify site mapping, base branch, path allowlist and denied direct pushes to `main`. | P4-02 |
| T4-10 | OPEN | Agent / Website Engine GitHub | Agent / Engine | T4-09, T4-03 | Implement pinned-base branch creation, scoped commits and PR creation with operation IDs. Reconcile lost responses before retry; detect concurrent base changes. | P4-02, REL-03 |
| T4-11 | OPEN | Site / GitHub Actions | Site / operations | T4-10 | Protect `main`, require code-owner checks and exact-head review, run protected previews and deny untrusted builds production secrets. | REL-03/04, P4-02 |
| T4-12 | OPEN | Website Engine / Workbench | Engine / Workbench | T4-03, T4-10 | Show PR URL, head/merge SHA, diff, checks and separate release authorization. Invalidate stale approvals on changed inputs. | UI-02, REL-03/04 |
| T4-13 | OPEN | Gateway / Cloudflare CI | Gateway / release | T4-08, T4-11, T4-12 | Require scoped CI identity and exact merged tree/manifest claim before Cloudflare deploy. Record provider ID and verify runtime; reconcile timeouts. | P4-02, DEP-01–03 |
| T4-14 | OPEN | Platform integration tests | Security / operations | T4-13 | Test wrong installation, forbidden path, revoked grant, stale PR, merge without release approval and lost deploy receipt. Verify no duplicate effect. | P4-02, REL-03/04, DEP-02/03 |

## Phase 5

**Entry:** Phase 4 release contract; authorized properties and locale owners.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T5-01 | OPEN | Website Engine / locale policy | Engine / localization | T4-07 | Version locale policy, glossary, lineage, required/optional status and stale invalidation. | REL-01 |
| T5-02 | OPEN | Agent / site build | Agent / site | T5-01 | Build multilingual artifacts, check routes, hreflang, canonical, sitemap, media and Arabic RTL. | REL-01/02, P5-01 |
| T5-03 | OPEN | Workbench / locales | Workbench | T5-01 | Display stale, missing and optional omissions; review exact translations and block incompatible releases. | UI-01/02, P5-01 |
| T5-04 | OPEN | Analytics provider connections | Operations / analytics | T0-07 | Authorize GA4 and Search Console properties independently; scope credentials and test revocation and foreign bindings. | ANA-01 |
| T5-05 | OPEN | Agent / Website Engine analytics | Agent / Engine | T5-04 | Ingest bounded paginated windows idempotently; preserve last good on quota, delay or partial data. | ANA-02, OPS-02 |
| T5-06 | OPEN | Site / measurement | Localization / measurement | T5-02/03/05 | Review locale-by-route parity and source coverage; sign off policy and each property separately. | Phase 5 exit |
| T5-07 | OPEN | Website Engine / Agent / Workbench | Engine / Agent / Workbench | T1-17, T5-01, T5-04 | Gate translation and analytics separately by site policy, authorized properties and budgets; show missing dependencies. | REL-01, ANA-01/02 |

## Phase 6

**Entry:** Phases 4–5 accepted; site owner authorizes freeze and observation window.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T6-01 | OPEN | Site / content writers | Site / editorial | T5-06 | Pin fresh source, enumerate writers and queue deltas at freeze; preserve lead path. | IMP-02, P6-01 |
| T6-02 | OPEN | Agent / Website Engine | Agent / Engine | T6-01 | Reconcile full inventory and exceptions; obtain human baseline adoption against exact hash. | IMP-02 |
| T6-03 | OPEN | Site / release | Site / release | T6-02 | Rehearse protected preview, workflow PR and reverse export with no overlapping writers. | P6-01, P6-03 |
| T6-04 | OPEN | Site / deployment | Tenant / release | T6-03 | Approve exact production release; CI verifies runtime before switching to engine-managed and disabling legacy writers. | P6-02 |
| T6-05 | OPEN | Site / operations | Operations / site | T6-04 | Verify TLS, SEO, test-sink forms, synthetic leads and observation window; rehearse reversal to one Git writer. | P6-02/03 |
| T6-06 | OPEN | Site / Website Engine | Site / Engine | T6-01, T4-08 | Verify cutover preserves approved feature policies and lead continuity; authority switch must not enable other capabilities. | P6-01–03 |

## Phase 7

**Entry:** Phase 5 contracts; reference-site release of proposals requires Phase 6.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T7-01 | OPEN | Agent / analytics | Agent / analytics | T5-05 | Schedule bounded independent collections and version GEO query cohorts; report observed denominators and unmatched URLs. | ANA-01–03 |
| T7-02 | OPEN | Website Engine / insights | Engine | T7-01 | Persist evidence-linked insights, matched windows, release lineage, stale flags and confounders. | ANA-04/06 |
| T7-03 | OPEN | Agent / Workbench | Agent / Workbench | T7-02 | Present editable proposal diffs; record human decisions and route accepted drafts to separate release review. | ANA-05, UI-02 |
| T7-04 | OPEN | Gateway / provisioning | Gateway / operations | T0-06 | Implement checkpointed repository/Worker/DNS/TLS provisioning; resume failures without destructive cleanup. | OPS-01/02 |
| T7-05 | OPEN | Website Engine / operations | Engine / operations | T7-04 | Seed paused schedules, set budgets and retention, test tenant suspension, outbox delivery and offboarding. | OPS-02/03, P7-01 |
| T7-06 | OPEN | Gateway / Agent / Workbench | Gateway / Agent / Workbench | T7-05, T0-09 | Implement authenticated A2A task ownership, stream isolation, cancellation and timeout. Keep chat off until certified. | GW-C6, TEN-03, P7-02 |
| T7-07 | OPEN | Deployment / recovery | Operations / security | T7-03/05/06 | Restore isolated services, reconcile provider effects, measure recovery and review responder roster before enabling schedules. | OPS-03, P7-01 |
| T7-08 | OPEN | Website Engine / Agent | Engine / Agent | T1-17, T7-01 | Gate GEO, proposals and scheduled jobs independently; revoke policy during work and verify safe stop and audit. | ANA-03–05, OPS-02 |
| T7-09 | OPEN | Workbench / Agent | Workbench / Agent | T7-06 | Add operator chat with explicit tenant/site scope, source links, cancellation and scope reset; show unavailable and denied states. | P7-02/03 |
| T7-10 | OPEN | Agent / Website Engine | Agent / Engine | T7-06, T1-17 | Implement typed read tools for site settings, leads metadata, content, releases, locales, analytics, ads, social and operations; recheck permission per call. | P7-02/03 |
| T7-11 | OPEN | Agent / Workbench | Agent / Workbench | T7-09, T7-10 | Add preview and explicit confirmation for permitted draft writes. Route human decisions to owning screens; deny direct publish, spend and post. | P7-04 |
| T7-12 | OPEN | Platform integration tests | Security / privacy | T7-11 | Test prompt injection, foreign tasks, revoked grants, sensitive data redaction, budgets and duplicate confirmations. Inspect redacted tool audit. | P7-02/04 |
| T7-13 | OPEN | Platform rollout | Platform lead | T7-12 | Review domain coverage and source accuracy per enabled feature; approve rollout by role and site with kill switch. | P7-03/04 |

## Phase 8

**Entry:** Phase 3 decisions/outbox and independent provider account authorization.

| Task | Progress | Project / component | Owner | Depends on | Deliverable / definition of done | Acceptance |
|---|---|---|---|---|---|---|
| T8-01 | OPEN | Social provider adapters | Social / security | T3-04 | Verify LinkedIn, X and Bluesky access and credential scope independently; test revocation. | SOC-04 |
| T8-02 | OPEN | Agent / Website Engine | Agent / Engine | T8-01 | Seal destination variants, media rights, link targets, visibility and schedule; invalidate changed approvals. | SOC-01 |
| T8-03 | OPEN | Workbench / social | Workbench | T8-02 | Show exact previews, human decisions and per-destination status; reject forged actions. | SOC-01/04 |
| T8-04 | OPEN | Website Engine / Agent | Engine / Agent | T8-02 | Claim one fenced attempt per target; record provider identity, partial success and unknown results. | SOC-02/03 |
| T8-05 | OPEN | Platform integration tests | Social owner | T8-03/04 | Test one rejection, lost response and late callback; reconcile before retry. Sign off each account and multi-target scope separately. | SOC-01–04 |
| T8-06 | OPEN | Website Engine / Agent / Workbench | Engine / Agent / Workbench | T1-17, T8-04 | Gate social publishing per site and destination; disabling blocks new dispatch without claiming an in-flight post was undone. | SOC-01–04 |

## Run ledger

Copy a row for each assigned task/run. Link to sanitized evidence rather than including contacts, credentials or raw prompts. Record phase sign-off in the main plan, not by changing task status alone.

| Task | Assignee | Status | Candidate / run | Evidence | Reviewer / UTC date | Blocker / next action |
|---|---|---|---|---|---|---|
| T0-01 | Unassigned | OPEN | — | — | — | Name pilot owners and site |
