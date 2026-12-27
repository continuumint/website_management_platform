# Continuumint website management platform — product and development plan v6

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

**Next decision:** name the pilot owners, approve the site and data policies, and obtain a Marketing commitment for durable local intake. Start with [Phase 0](#phase-0-contracts-and-reuse). The first useful delivery is [Phase 1](#phase-1-visitor-to-inbox), not a production content migration.

**For delivery teams:** use the [cross-project task tracker](PHASE_TASKS.md) to assign work, follow dependencies and attach evidence. This plan owns the acceptance criteria and release decisions; the tracker owns task progress.

This is the single cross-project plan. It revises the original *Multi-Tenant Website Management Platform — Architecture and Delivery Plan* v5 (2026-12-06, `project_drafts/multi_tenant_website_management/multi-tenant-website-management-architecture.md`) against the 2026-12-26 platform evidence. It incorporates the platform runbook, delivery decisions, gap analysis and phase plan. The original draft remains historical input; no external file is needed to apply the gates here.

| Question | Start here |
|---|---|
| What are we building and who owns it? | [Product and architecture](#product-and-architecture) · [Project gaps](#where-each-project-stands) |
| What prevents release? | [Pilot blockers](#what-blocks-the-pilot) · [Owner decisions](#owner-decisions-and-evidence) · [Proposed targets](#targets-to-ratify) |
| What should the team implement and test? | [Phase register](#phase-register) · [Acceptance rules](#acceptance-rules) · [Pilot tests](#acceptance-evidence-register) |
| How do we operate and recover? | [Incidents and recovery](#operations-and-recovery) · [Local setup](#platform-runbook) · [Historical evidence](#local-delivery-history) |

**Evidence boundary.** “Local” means code, fixtures or a recorded workstation result. “Partial” means the complete user journey is missing. “Unproven” means no qualifying evidence was recorded for the target. None means production approval. The [status snapshot](../PLATFORM_STATUS.md) holds dated counts and browser results; the [feature guide](FEATURE_GUIDE.md) describes individual screens and operations. A proposed contract below describes the required result, not necessarily a shipped API.

## Product and architecture

One shared console serves multiple organizations. A tenant can operate several sites; each site retains its domain, Git repository and Cloudflare Worker deployment. Visitors use a public site, not the operator console. A site must serve its last verified public build when the control plane is unavailable.

| Flow | Authority and data boundary | Invariant |
|---|---|---|
| Person → Workbench → Gateway → Identity / Website Engine | Identity authenticates people and maintains memberships. Workbench holds the session server-side and selects tenant and site. Gateway verifies context; each service authorizes the action. | `Part-Id` selects an allowed partition, never grants it. Derive the actor from credentials. A platform administrator is distinct from a tenant administrator; neither automatically gets Marketing contact access. |
| Visitor → site relay → assistant → Marketing | Resolve an active host, published knowledge revision, assistant configuration and explicit service mapping. Issue a short-lived visitor session, not an operator token. | Website keeps non-contact recovery metadata. Marketing owns the durable lead, consent evidence, receipt, restricted inbox, export and notification. No lead payload in editorial analytics or public artifacts. |
| Editor → Engine → review → release | Website Engine owns drafts, immutable versions, decisions, translation lineage, complete manifests, audit and outbox. Agent orchestrates through the gateway only. | A human approves exact bytes, revision and scope. Content review, repository review, production release, paid action and social publication are separate decisions. |
| GitHub Actions → Cloudflare → verified site | Git owns code, templates and deployment configuration throughout. It also owns published content until explicit cutover. Protected CI alone executes a routine production deploy. | A merge, a recorded intent or a provider receipt alone never advances the verified release. Observe the actual runtime first. |
| Measurement → proposal; paid and social distribution | Website owns site measurement, proposals and destination-specific social dispatch. Marketing owns ad campaigns, spend controls and provider execution. | Data suggests a change, not approval. A tenant, site, property and external account need explicit authorized mappings. No duplicate Website campaign store. |

The original three website projects now have separate Identity and Gateway siblings. The Agent uses Rust `wms` rather than the proposed Python/Click CLI. These are implementation choices, not missing product features. The platform repository owns documentation, checks and verification guidance, not a runtime service.

### Shared engineering contracts

1. **Isolation.** Scope tenant rows, relationships, loaders, caches, artifacts, streams, jobs and provider credentials to the verified partition and applicable site/account. Fail closed on missing context or policies. Clear pooled connection context between requests. Enforce server authorization and PostgreSQL row-level security (RLS) under restricted runtime roles.
2. **Records and evidence.** Use stable IDs, schema versions, source lineage, UTC timestamps, revisions and correlation IDs. Make changes conditional on the expected generation. Commit the state change, audit entry and outbox intent together. Keep evidence append-only in ordinary operation; use authorized redaction or tombstones for privacy deletion.
3. **Contracts.** Pin GraphQL schemas and generated clients together. The reviewed contracts contain 9 queries / 25 mutations for Identity and 31 / 35 for Website. Update Workbench and Agent snapshots with Engine changes. Keep CLI inputs, machine-readable outcomes, retry policy and fixtures versioned. No direct Agent database writes or human approval through a service credential.
4. **Storage.** Use PostgreSQL for bounded text, workflow state and references. Keep raw imports, media, bundles and large evidence in durable, tenant/site-scoped, content-addressed storage. Authorize every private download. Validate size, type, paths and rendered markup. Retain provenance, rights, variant hashes, dimensions and localized alt text; do not delete assets still required for rollback.
5. **Integrity.** Preserve original bytes and raw hashes separately. Version canonical UTF-8 JSON rules for key and unordered-list order, nulls, UTC, Unicode and newlines. Bind the schema and canonical payload to each snapshot hash. Include all semantic inputs in the manifest hash, excluding the hash itself and nonsemantic audit times. Record binding revisions, never secrets.
6. **External writes.** Persist intent before dispatch. Claim one attempt per operation and target with a generation fence so old workers cannot overwrite current state. Deduplicate events, bound retries and preserve the original key. A timeout or lease expiry is not proof of failure. Reconcile with the owning service before any new effect.

### Site feature management

Site selection answers **which site**; feature management answers **which capabilities may run there**. Section 2 of the feature guide describes navigation, not tenant entitlements. Build separate platform tenant-entitlement and site-configuration pages. This is a proposed unified capability, not an existing feature-toggle service.

| Layer | Owner and decision | Enforcement |
|---|---|---|
| Tenant entitlement | Platform administrator grants or revokes a feature for a tenant. Default not granted. | Tenant administrators cannot grant entitlements. Revocation blocks effective use across that tenant's sites. |
| Site enablement | Authorized tenant administrator requests enable/disable for an entitled site feature. Default off. | No automatic enablement on grant or regrant; a site cannot override a tenant denial. |
| User permissions | Identity manages role/action rights within tenant/site scope. | Check the caller's action separately; entitlement does not grant editing, PII access or approval. |
| Readiness | Owning service supplies current prerequisite and certification evidence. | Unknown, expired or missing evidence blocks effective use even when enabled. |

For example, a tenant entitled to Content and Leads can enable Leads on Site A and leave it off on Site B. If Advertising is not granted, neither site can activate it. Platform administrators manage grants; tenant administrators manage site settings within grants; operators use only authorized actions. Sensitive approvals remain separate.

| Capability | Prerequisites for effective use | Separate authorization still required |
|---|---|---|
| Visitor assistant | Approved config, public knowledge, model/privacy terms, limits and verified widget | Site activation; lead submission requires visitor confirmation |
| Lead collection | Assistant readiness, certified Marketing local-only intake and restricted inbox | Marketing contact permissions |
| Content management | Editorial roles and versioned review | Human content decision |
| Website publishing | Approved manifest, protected CI, target and rollback | Human release decision and fenced CI claim |
| Translation | Versioned locale policy, budgets and reviewers | Human review of required versions |
| Analytics / GEO | Authorized source properties or sampling policy, quotas | Separate property access and schedule activation |
| Advertising | Marketing account certification, budget policy and human roles | Exact campaign/spend decision per account |
| Social publishing | Provider/account certification and destination policy | Exact post approval per destination |
| Platform operator assistant | Operator entitlement, site scope, authorized tools and model/data policy | Each tool rechecks caller rights; sensitive decisions remain human-only |

Maintain versioned tenant grants and site policies with feature ID, configuration reference, dependencies, actor, reason and revision. Report **availability** (supported/unsupported), **tenant entitlement**, **configuration**, **requested site enablement**, **readiness** (ready/blocked/unknown with reasons) and **effective state** separately. Effective use requires supported + tenant granted + site enabled + current ready evidence + authorized caller + active dependencies. Unknown evidence fails closed. Do not infer readiness from a connection or silently enable dependencies.

The Workbench shows these states and missing requirements. Platform Administration controls tenant grants; Site Feature Configuration controls site requests. Update with an expected revision and recheck grants server-side. The owning backend validates entitlement, site state, permissions and readiness on every protected operation, including jobs, APIs and queued dispatch; UI hiding is not security. Record changes and denials in audit. Disable or revoke blocks new effects and cancels safe queued work; reconcile in-flight effects rather than declaring them undone. Explicitly authorize any emergency pause separately. Disabling does not delete leads, content or evidence, and enabling does not itself spend, publish or post. A regrant requires an explicit new site enablement and current readiness.

### Platform-wide operator assistant

Provide a conversational assistant inside the authenticated Workbench as a common entry point to the whole platform. It should help operators understand screens, find records, explain blockers, compare versions, prepare drafts and navigate to the correct review. This is **not** the public visitor assistant: it uses operator identity and never inherits a visitor session or unrestricted service credentials.

| Domain | Example request | Allowed response or action |
|---|---|---|
| Sites and features | “Why is Leads blocked on Site A?” | Explain grant, site setting and readiness with links; propose configuration changes, never grant access. |
| Leads | “Show the handoff status for this site.” | Return permitted non-contact status and link to Marketing inbox; do not send contacts or transcripts to the model. |
| Editorial and localization | “Draft a French update to this page.” | Read permitted source, create a reviewable draft with lineage and show the diff; a person reviews it. |
| GitHub and releases | “What blocks this release?” | Explain checks and show PR/manifest links. Prepare a scoped PR only with the required action authorization; never approve, merge or deploy independently. |
| Analytics and GEO | “Why did search traffic change?” | Summarize authorized snapshots with window, freshness and confounders; propose an insight, not causal certainty. |
| Advertising and social | “Prepare a campaign or post draft.” | Use owning-service draft APIs where enabled; never spend, post or approve. Show destination-specific review links. |
| Operations | “What needs attention?” | Summarize authorized health, jobs and incidents; propose a recovery step without replaying uncertain writes. |

Bind each conversation and task to the authenticated actor, tenant, selected site, feature policy and expiry. Require an explicit site choice when ambiguous; switching scope starts a new task and clears prior context. Resolve tools from a server-side allowlist with typed inputs, per-action permissions, budgets, timeout and cancellation. Treat retrieved content as data, not instructions. Recheck authorization and current feature state on every tool call and stream resume. No direct database access or arbitrary shell execution.

Separate read/help from draft creation and external effects. Before a write, show the exact proposed inputs and obtain the required explicit confirmation; use the owning service's normal decision workflow for approvals, publishing, spend or social dispatch. Record actor, tool, scope, outcome and correlation ID without sensitive payloads. Provide links to source records, distinguish unavailable data from zero, and report partial/unknown results honestly. Do not expose secrets, private reasoning or contact PII to the model. Bound retention, redact inputs and respect approved model terms.

Deliver foundational scope and tool contracts in Phase 0; integrate the assistant across accepted domains in Phase 7. Each domain remains unavailable until its own feature, permissions and acceptance gates pass. Operator chat is not required to launch the Phase 1 visitor pilot. The planned A2A/MCP path must be proven before enabling it; route registration is not evidence of a working assistant.

## The pilot

The first release is a visitor-to-inbox journey on one existing site.

1. A visitor asks a question and gets an answer from approved site content.
2. The visitor chooses to leave contact details, confirms exactly what will be sent, and receives a receipt.
3. An authorized operator retrieves that contact in Marketing.

Two rules hold throughout. A retry never creates a second lead, and no website lead reaches a CRM. Git remains the source of the site's published content. Publishing, social posts, and advertising are not part of the pilot.

Exclude enrichment, automated visitor follow-up, scoring, conversion uploads, paid activation, autonomous spending or posting, and content cutover. Billing, a visual page builder and a DynamoDB implementation are not deliverables in this revision.

## What blocks the pilot

| # | Blocker | Owner | Cleared when |
|---|---|---|---|
| 1 | The last Marketing assessment failed C1, C4 and C5; C2 and C3 had static evidence only. | Marketing | All five checks pass at runtime against the candidate. See [Marketing certification](#marketing-certification) |
| 2 | The default stack connects both databases as `POSTGRES_USER`. The PostgreSQL image creates that role as a superuser, and superusers bypass row security. | Gateway, Engine | Services run under a restricted role, migrations use a separate one, and a two-tenant test passes on the deployed route |
| 3 | The Agent refuses live mode, and there is no public widget or approved model. | Agent, site, privacy | The widget works on a disposable site with approved terms |
| 4 | Operators cannot retrieve contacts. The Leads screen shows handoff records only. | Marketing, Workbench | An authorized operator retrieves a test contact and another tenant's operator cannot |
| 5 | The [owner decisions](#owner-decisions-and-evidence) below are open. | Named owners | Each decision is recorded with a person, date, and evidence |

## Where each project stands

| Project | What works locally | What still needs proof on the deployed route |
|---|---|---|
| [Identity](https://github.com/continuumint/website_management_identity_engine/blob/master/docs/DEVELOPMENT_PLAN.md) | Sign-in, MFA, session revocation, accounts, tenant membership, and administration | Two-tenant isolation, rejection of foreign tokens, and next-request revocation through the deployed gateway |
| [Website Engine](https://github.com/continuumint/website_management_engine/blob/master/docs/DEVELOPMENT_PLAN.md) | Tenant-scoped site, configuration, session, handoff, and recovery records; audit, outbox, and human content decisions | A restricted runtime role in deployment, and recovery of a real Marketing receipt after an interruption and a restore |
| [Workbench](https://github.com/continuumint/website_management_workbench/blob/master/docs/DEVELOPMENT_PLAN.md) | Sign-in, administration, tenant choice, nine screens reading live Engine records, and signed-in content decisions | Site picker, pagination, assistant setup, and an authorized Marketing inbox |
| [Agent](https://github.com/continuumint/website_management_agent_system/blob/master/docs/DEVELOPMENT_PLAN.md) | Assistant, lead recovery, content, release, locale, performance, social, and monitoring commands against simulated services | A live gateway connection, an approved model, a public widget, and recovery after interruption |
| [Gateway](https://github.com/continuumint/docker-website-management-gateway/blob/master/docs/DEVELOPMENT_PLAN.md) | Compose stack, session checks, Identity and Engine routes, optional A2A and MCP routes | Separate database roles, pinned private packages, and a readiness check per module |

| External dependency | Evidence and missing capability | Next gate |
|---|---|---|
| Marketing Engine | Existing intake and ad contracts, not certified for local-only durability, authorized lookup or live provider writes. | Phase 1 C1–C5; Phase 2 account-specific ADS checks. |
| Site and infrastructure owners | The reference design inspected `ideabosque.ai_website` with nine locales, including Arabic. The historical inventory is not a current baseline. | Approve the pilot host and fallback in Phase 0; count the actual pinned inventory in Phase 3; prove transfer in Phase 6. |

## Local delivery history

### What works today

An administrator can register a tenant, manage accounts, inspect site records, and decide a content review. The Workbench runs through the gateway. The Identity bridge supplies verified claims. The Engine's row security is on, but the default stack uses one superuser role that bypasses it.

A visitor cannot yet have a live conversation that ends with a contact in an operator's inbox. A saved configuration is not a running assistant, and a recorded handoff is not a contact you can retrieve.

### What runs locally today

The platform runs locally on a workstation with Docker, Python 3.12, Node.js 20.9, and Rust. The docker compose stack starts the gateway, two PostgreSQL services (one per project's database), Redis, and the optional OMP sidecar. Routes for Identity and Engine are registered. A2A and MCP routes are registered but their handlers are not yet wired.

The workbench runs outside compose on port 3199. It signs in through the gateway, picks a tenant from `activeTenants`, and exercises nine screens that read live Engine records.

### Operator's browser proof

The browser scripts are in `e2e-driver/` on the workstation, and no repository holds them. The [verify-platform skill](../skills/verify-platform/SKILL.md) holds the doctor, the sign-in and sign-out recipe, and the list of scripts.

The rows below passed at the phase 7 closure on 2026-12-25.

| Plan row | Status |
|---|---|
| I-WB-01 wrong password | PASS |
| I-WB-02 right password lands on /overview | PASS |
| I-WB-03 /leads without cookie goes to /sign-in | PASS |
| I-WB-04 one-tenant admin skips /scope; multi-tenant admin chooses on /scope | PASS |
| I-WB-05 platform admin creates a tenant; it appears on /scope | PASS |
| I-WB-06 tenant admin adds an account; that account signs in and sees the tenant | PASS |
| I-WB-07 tenant admin gets permission-denied on /admin/tenants and /admin/platform-admins | PASS |
| W-03 decision recorded by the signed-in person | PASS (14 of 14 checks: replay refused, stale hash refused, foreign origin refused, signed-out post refused) |

No run on 2026-12-26 covered every row. Sign-in, tenant choice and sign-out passed in Edge 159 for `e2e-admin@example.test`, and the account creation script passed. The content decision script and the script that opens the operator screens were not run. Both scripts need `rulecheck-admin@example.test`, and that account is not in the database. The [status page](../PLATFORM_STATUS.md#what-was-tested-on-2026-12-26) lists every result.

### What the Operator's browser does not yet prove

- An unauthorized tenant cannot reach `/admin/tenants` or `/admin/platform-admins` in a live second-tenant test. The Workbench code does this today, but only with the seeded platform administrator.
- Site picker, pagination, assistant setup, and an authorized Marketing inbox remain to be wired.
- The two-tenant isolation gate (LEAD-06) is a database-and-gateway test, not a Workbench browser test.

## Docker stack proof

The docker compose stack runs the gateway, two PostgreSQL services (one for each project's own database), Redis, and the optional OMP sidecar. Routes `/wmi-local/identity_graphql` and `/<endpoint>/website_management_graphql` are registered. The workbench is started outside compose on port 3199 with `npm run start`. The development server in `website_management_engine` accepts `WMS_IDENTITY_URL` and forwards bearer tokens to the Identity route when set.

The full operational plan is at [docker-website-management-gateway/docs/DEVELOPMENT_PLAN.md](https://github.com/continuumint/docker-website-management-gateway/blob/master/docs/DEVELOPMENT_PLAN.md).

### What the docker stack does not yet prove

- The default stack connects both databases as `POSTGRES_USER`. The PostgreSQL image creates that role as a superuser, and superusers bypass row security. The fix is in [blocker 2](#what-blocks-the-pilot).
- The Identity integration tests truncate all Identity tables. Running them on the shared local database destroys the operator account. Use a disposable database with `WMI_TEST_ALLOW_DATABASE` set to the disposable name.
- The Engine's PostgreSQL certification tests roll back migrations and lose test data. Use a disposable database.

## Phase boundary and live counts

The following are **local build milestones only**. They do not close any product phase in the [phase register](#phase-register).

| Phase | State |
|---|---|
| Phase 0 — Identity module | Closed |
| Phase 1 — Identity operations | Closed |
| Phase 2 — Other projects | Closed |
| Phase 7 — Platform docs and Edge proof | Closed |

The newest test counts are in the [status snapshot](../PLATFORM_STATUS.md#live-counts). Keep running totals there, not in the release gates.

## Phases that closed locally

### Phase 1 — Identity operations (closed 2026-12-15)

The four phase-1 packages of the Identity plan (`I-0.1` through `I-1.4`) were committed and pushed to GitHub under `continuumint/website_management_identity_engine`. Phase 1 stopped at the boundary the Identity plan §10 set: local contracts and simulated services. No live Marketing, no live Agent.

The phase 1 module runs as one project under `website_management_identity_engine/`. Its layout matches the Identity plan §3 exactly. It signs people in against the schema's published contract and refuses a wrong password, a locked account, a non-`ACTIVE` account, and an unknown email with the same one-line message. It records one decision at a time and refuses a second decision on a request that is already decided.

The published schema at phase 1 closure held 9 queries (`me`, `authStatus`, `roles`, `userRoles`, `users`, `userSummaryByEmail`, `activeTenants`, `userTenants`, `tenantMembers`) and 25 mutations covering login, MFA, sessions, accounts, and tenant membership. `schema_snapshot.graphql` is the pinned contract that consumers check against, and `scripts/bootstrap_platform_admin.py` creates the first platform administrator on an empty database.

Phase 1 stopped short of the pilot gates (LEAD-01 to LEAD-10). Anything in a phase-1 record that says "now" or "next" reflects the December 15 baseline, not the current HEAD.

### Phase 2 to 6 deliveries

The deliveries below added real local sessions, live reads, and the first write path. None of them certifies Marketing, live Agent execution, or a public launch. The [Identity decision log](https://github.com/continuumint/website_management_identity_engine/blob/master/docs/decisions.tsv) has the full trail from 2026-12-17 to 2026-12-18.

| Phase | Delivery | Commit | What landed | Recorded result |
|---|---|---|---|---|
| 2 | X-1 Engine | `cbda74a` | `tenant_admin` role; only platform administrators may call `createTenant`; the development server checks Identity tokens when `WMS_IDENTITY_URL` is set | Ping returned 200 with a valid token and 401 after `logoutAll` |
| 2 | X-2 Workbench sign-in | `4e06a55` | Session cookie sealed with AES-256-GCM; sign-in, one-time code, and tenant choice; refresh within 60 seconds of expiry | Type check, lint, and build passed; 270 tests passed |
| 2 | X-3 Identity reads | `cc7d567` | `users` and `userSummaryByEmail`; schema grew from 7 to 9 queries | Snapshot grew by 34 lines; no mutation lost |
| 2 | X-3 administration screens | `f3a3a1f` | Tenants, accounts, members, and platform administrators (I-WB-05 to I-WB-07) | 300 passed, 31 skipped; 9 of 9 browser checks |
| 3 | GW-C2, GW-C3, GW-C5 | `c74eed1` | Live claims, tenant list, and Engine reads with classified errors | 350 passed, 31 skipped; live stack returned real data |
| 4 | First Engine screens | `621d697` | Sites, Leads, and Connections read live records | Three screens connected |
| 5 | Demo data | `6c7bf26` | Demo media references written in the published shape; site list available to the console | Eight screens listed Engine rows |
| 5 | Remaining Engine screens | `9655a71` | Content, Release, Locales, Measurement, Performance, and Social read live records | Eight screens listed Engine rows |
| 6 | Engine decision rule | `ebf6c0c` | One conditional update moves a request from pending to decided. A repeat returns `CONFLICT`; a changed hash or revision returns `STALE_SUBJECT`; agent and scheduler callers are refused. | Rule traced and conflict path checked |
| 6 | W-03 decision from the console | `202605b` | First write from Workbench to Engine: a signed-in person records one decision | 14 of 14 browser checks, including replay, stale hash, foreign origin, and signed-out posts |

The [lead recovery record](audit/2026-12-26-lead-recovery-decisions.md) supersedes earlier defect descriptions. The Engine sweep covers stale `Submitting` and `PendingReconciliation` with one lookup per item; the Agent surfaces Engine write failures. These local fixes still need a certified Marketing lookup, scheduled execution and a real restore rehearsal.

## Owner decisions and evidence

An unanswered question is not consent. Record each decision with the accountable person, tenant and site, approved value or version, date, and a sanitized evidence link. Estimate dates once owners, capacity, and access are confirmed.

| Owner | To decide or prove | Until then |
|---|---|---|
| Site | Which tenant, site, and languages are in scope? Who owns the widget, the fallback contact path, and rollback? For unreviewed languages, is chat off, or shown in a labeled fallback language? | No public widget |
| Privacy and tenant | Which model, provider, terms, region, no-training, and retention terms are approved? Which disclosure and consent versions? What quality thresholds and budgets apply? | No model traffic |
| Marketing | Who delivers local-only intake and receipt lookup? Can an authorized person read the contact back? | No live intake |
| Marketing and Workbench | Which roles may see contacts? Who receives notifications, and where? | Handoff records are not an inbox. Notifications carry no contact details. |
| Identity and deployment | Prove two-tenant access, foreign-token rejection, membership removal, and revocation through the deployed gateway. | No pilot on superuser credentials or unverified isolation |
| Tenant and operations | Approve or change the proposed handoff retention: 90 days for received and cancelled, 180 days for failed. Set Marketing's contact retention separately. Agree recovery time and data-loss targets. | Scheduled jobs stay paused |
| Editorial | Set `WMS_CONTENT_DRAFT_ACTOR` to `agent-or-human` or `person-only` before authoring starts. Unset means `agent-or-human`; an unrecognized value means `person-only`. | Neither value lets an agent approve content |
| Advertising | Which providers, accounts, human approvers, currencies, maximum spend and pause procedures are authorized? | No ad writes or spending |
| Social | Authorize each account and destination separately, and prove that access can be revoked. | Outside the pilot. Website approval never implies permission to post. |

### Targets to ratify

These are **proposals**, not measured results or permission to launch. Record the approved value, units, population, exclusions and test window before the relevant run. A missing threshold blocks the affected gate. A tenant may choose tighter limits; any replacement needs a recorded decision before testing.

| Measure | Starting point from v5 or current plan | Evidence and accountable owner |
|---|---|---|
| Isolation and correctness | Zero unauthorized disclosures or writes, duplicate effects, false receipts or website CRM calls. | Security and service owners: negative cases, reconciled counts and outgoing call traces. These are mandatory invariants. |
| Console and intake | Paginated Engine reads p95 ≤ 1 s with 10 concurrent operators excluding providers; confirmation to durable receipt p95 ≤ 2 s excluding model time and provider outage. | Engine and Marketing: representative data, sample sizes, durations and error counts, not only averages. |
| Assistant | Tenant sets minimum grounded-answer and correct-decline rates, session/stream limits, context and message sizes, daily cost and per-session token/tool caps. Zero fabricated commitments. | Site and privacy: fixed evaluation set, labeled expected outcomes, per-locale counts, cost and rejection logs. |
| Retention | Transcripts off; site-bound sessions ≤ 24 h. Proposed Website handoff metadata: received/cancelled 90 days, failed 180 days. Marketing decides contact retention separately (v5 suggested 90 days). Receipt lifetime must exceed the retry window. | Data owner: test expiry, withdrawal, deletion and export at both services, including backup treatment. Reject expired keys; never recycle them. |
| Restore | Database recovery point objective (RPO, maximum data loss) ≤ 15 min; control-plane recovery time objective (RTO) ≤ 4 h. Last deployed site stays available. | Operations: timed isolated restore with pre/post counts, last recoverable commit and outstanding work. A nonzero RPO is not a zero-loss promise. |
| Publication | Start reconciliation within 1 min of eligibility; complete runtime checks within 5 min of provider success excluding DNS/TLS propagation. Verify rollback within 15 min of authorization excluding provider outage. | Release owner: timestamps, runtime identity and artifact comparison on a disposable site. |
| Scheduled work | Set tenant job concurrency, storage, translation, provider quotas, backfill and retry budgets. Set social due window and unknown-outcome escalation deadline. | Operations and account owners: boundary tests reject excess work before dispatch. Seed schedules paused. |

## What is open per project

### Identity

Identity supplies sign-in, MFA, sessions and tenant membership locally. Its outstanding gate is deployed two-tenant proof: foreign issuer rejection, revocation and membership removal on the next request. An Identity session is not a Marketing contact or advertising grant. Test integration only against disposable databases because the fixtures truncate tables.

### Website Engine

The engine's plan enumerates 31 queries and 35 mutations across content, decisions, handoff, locales, measurement, performance, release, and social. Every operation listed in the published schema has a corresponding test file. Outstanding gaps:

- A restricted runtime role. The default Compose bootstrap role is a superuser and bypasses row security. Migrations and runtime must use separate roles.
- A real recovery rehearsal. The Engine sweep now reads both `PendingReconciliation` and stale `Submitting` records. A `Submitting` record that has been stale for hours is recovered by its original key, but the rehearsal needs a real Marketing receipt in the loop.
- Two-tenant isolation on the deployed route. The test today proves it through the dev server; the deployed route needs the same proof under a non-superuser role.

### Agent

The agent's plan enumerates 20 skills covering assistant, lead recovery, content, release, locale, performance, social, and monitoring. They run offline against simulated services. The open gaps:

- A live gateway connection.
- An approved model.
- A public widget.
- Recovery after interruption: a Site or Marketing call returns ambiguous. The skill reconciles against the original key.

### Workbench

| Item | Status |
|---|---|
| Sign-in, session, and tenant choice | Wired |
| Administration screens (tenants, accounts, members, platform admins) | Wired |
| Nine screens reading live Engine records | Wired |
| Content decision (W-03) | Wired |
| Capability guards across the operator surface (W-08) | Wired locally (4 of 4, 2026-12-26). Active membership or platform administration is not fine-grained action authorization. Test each owning service. |
| Site picker, pagination, assistant setup | Deferred |
| Authorized Marketing inbox | Deferred |

### Docker gateway

The docker gateway's plan lists its own package table. Open gaps:

- Separate database roles (migration role vs runtime role).
- Pinned private packages with a published SBOM.
- A readiness check per module. A healthy gateway does not prove that every module started.

## Phase register

Use the product numbering from v5 §6. Each row links to the work sequence and **mandatory acceptance criteria**. This is the initial disposition from the reviewed evidence, not a claim that no code exists. No product phase has a recorded release sign-off here.

| Product phase | Entry dependency | Current gap and decision scope | Accountable sign-off |
|---|---|---|---|
| [0 · Contracts](#phase-0-contracts-and-reuse) | Sponsor accepts direction; name owners | Open: schemas exist, but mappings, data terms and Marketing commitment need approval. | Platform lead with tenant data owner and Marketing |
| [1 · Lead pilot](#phase-1-visitor-to-inbox) | 0 + authorized site integration | Blocked: offline assistant and handoff records are not a live visitor-to-inbox journey. One site and approved locales only. | Tenant approver with privacy, security and operations |
| [2 · Advertising](#phase-2-advertising) | 0 + account access and spend policy | Unproven: Marketing adapter contracts do not certify an account. Decide per provider, account and operation. | Marketing owner and budget holder |
| [3 · Content](#phase-3-governed-content-and-shadow-import) | 1 integrity primitives proven | Partial: local reviews and offline import; pinned inventory parity missing. Git stays authoritative. | Editorial and site owners |
| [4 · Publication](#phase-4-disposable-publication) | 3 + disposable repo, Worker and credentials | Partial: manifest and fence records; real CI, runtime readback and rollback unproven. Disposable target only. | Release and security owners |
| [5 · Locales and measurement](#phase-5-locales-and-measurement) | 4 + authorized analytics properties | Partial: policy and snapshot records, not live multilingual builds and bounded ingestion. | Localization and measurement owners |
| [6 · Cutover](#phase-6-reference-site-cutover) | 4 and 5 accepted + freeze authorized | Unproven: no verified authority transfer and reversal for the reference site. | Tenant approver, site owner and operations |
| [7 · Insights and operations](#phase-7-insights-and-operations) | 5 contracts; 6 before reference-site release | Partial: offline findings and paused monitoring, not certified collection, provisioning or recovery. | Analytics and operations owners |
| [8 · Social](#phase-8-social-distribution) | 3 decisions/outbox + account access | Partial: offline destination flows, not provider-confirmed posts. Decide per destination. | Social owner and authorized account approver |

**Sequence.** Prioritize 0 → 1. After 0, teams can use versioned fixtures in parallel. Ads never block content. The content path is 3 → 4 → 5 → 6. Phase 7 can prepare drafts before 6; Phase 8 does not depend on all analytics providers. Estimate dates only after owners, capacity and accounts are confirmed.

### Acceptance rules

1. Before implementation, identify the repository, modules, contract change, migration/rollback impact, prerequisites, assigned person and test resources for each step. Freeze the candidate and the precise scope of the decision. Use synthetic contacts, isolated PostgreSQL and approved disposable provider resources.
2. Every criteria row in the phase, including referenced subtests and repeated checks, must pass. Use `NOT RUN`, `FAIL` or `PASS` per check. Missing, skipped, simulated-only where integration is required, or stale evidence means **no-go**. Phase 0 accepts reviewed contracts and fixtures, not runtime readiness. All rows start `NOT RUN` for the new candidate.
3. Keep the original v5 §18 scenario IDs. `P0-*` and other `P*-*` rows add implementation gates. Re-run shared checks for the new surface, not by copying an earlier result. For account-specific phases, report passed and blocked scopes separately; never infer certification for another provider, tenant, locale or operation.
4. Store sanitized evidence under `docs/test_results/<phase>/<run-id>/` or link to access-controlled artifacts. Use one row per check, scope and run. Do not attach credentials, personal data, raw conversations or customer content. A screenshot can prove a UI state, not database isolation or absence of forwarding.

| Run record | Required fields |
|---|---|
| Candidate | Phase, scenario, step, tenant/site and resource aliases, environment, project commits, image/schema/manifest digests, relevant config, model, policy and credential **revision IDs**. |
| Observation | UTC timestamp, operator, test data IDs, command or manual steps, exit status, expected result or threshold, observed values, counts, artifact link and digest, limitations. |
| Decision | Result, reviewer and date, accountable approver, allowed scope, rollback owner and fallback. For no-go: failed ID, remediation owner and retest scope. Record a fresh decision here when a phase moves. |

**Shared regression checks** (mandatory wherever referenced):

| ID | Exercise and pass condition | Repeat in |
|---|---|---|
| TEN-01 | Use foreign IDs, filters and a forged partition selection. No foreign reads, updates, counts or identifying details; consistent forbidden/not-found response. | 1 and new scoped APIs |
| TEN-02 | Reuse a connection, loader and cache for A then B, then omit context. No retained rows or cache results; missing context denied. | 1 and changes to pooling/caches |
| TEN-03 | Attempt cross-partition relationships, downloads, session/task IDs and streams. Denied at the server, including resumed streams; visitor and operator scopes never overlap. | 1, 3 and 7 |
| UI-01 | Simulate outage, empty results, pending lead, stale translation or unknown deployment as applicable. Show distinct states, not fabricated zeros or forbidden actions. | 1–5 |
| UI-02 | Switch tenant, expire the session and submit a foreign-origin action. Reject stale or forged mutations; valid reviews bind the signed-in actor and exact revision; verify RTL where applicable. | 1–5 |
| OPS-02 | Throttle, exhaust quota, revoke a secret and suspend a tenant. Stop unauthorized work, bound retries, expose the blocker, preserve prior good state. | 4–7 |
| OPS-03 | Restore isolated backups with outstanding work. Measure RPO/RTO, reconcile against actual receipts and active deployments, and show no duplicate writes or stale active pointer. | 1 leads, 4 releases, 7 full drill |

### Phase 0: Contracts and reuse

**Steps** · [Project tasks](PHASE_TASKS.md#phase-0)

1. Platform and site owners select one existing site, approved test copy, second tenant, roles and locales. Map host → site → Website partition → Marketing partition and provider bindings. Inventory external access, secrets, storage, CI identity and fallback owners.
2. Pin all project revisions, schemas, client snapshots, reference commit, private package versions and deployment inputs. Define public relay versus authenticated operator routes, allowed fields, versioned fixtures, receipt lookup and no-forward behavior. Record optional A2A as disabled until proven.
3. Marketing commits to the changes, accountable person and delivery window. Privacy and site owners review the assistant, localized text, quality set, quotas and retention. Operations agrees recovery targets and disposable provider resources.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| P0-01 | Each pilot decision has a named person, date and approved value. Two synthetic tenants, distinct users, service identities, valid and invalid mappings and site fallback are specified. | Signed scope and mapping matrix, access and rollback roster. |
| P0-02 | Schema drift and link checks exit 0; consumer digests match pinned contracts. Valid, denied, duplicate, conflicting and pending fixtures have defined results. | Revision manifest, check logs, fixture results, migration and restricted-role design. |
| P0-03 | Marketing accepts atomic local-only intake, C1–C5, original-key lookup, inbox, notifications and recovery responsibilities. Provider readiness, C28, CI identity and disposable target plans have owners. | Written commitment, versioned request/receipt examples, dependency and credential-scope review. |
| P0-04 | No-training terms, model/region, retention, disclosure, consent, enabled locales, accessibility, evaluation thresholds, cost and recovery limits are approved or explicitly blocked from use. All pilot-required items must be approved. | Signed policy versions, per-locale review, labeled evaluation set and measurable target sheet. |
| P0-05 | Review feature IDs, tenant grant authority, site enablement, dependency graph, default-deny policy and role/action matrix. Unknown or cyclic dependencies are rejected. | Versioned feature catalog and positive/negative policy fixtures. |
| P0-06 | Define operator assistant domains, tool allowlists, actor/scope binding, confirmation rules, privacy and model budgets. Separate visitor and operator identities. | Reviewed tool catalog, threat cases and denied-action fixtures. |

**Exit:** approve the contract baseline only. If a required decision is missing, restrict work to synthetic fixtures; do not send visitor data or activate providers.

### Phase 1: Visitor to inbox

**Steps and owners** · [Project tasks](PHASE_TASKS.md#phase-1)

After Phase 0, tracks 1–3 can run in parallel on synthetic data. Track 4 needs the Marketing contract. Track 5 needs all four on one candidate.

| Track and lead | Work | Evidence to proceed |
|---|---|---|
| **1. Isolation** — Identity, gateway | Verify Workbench → gateway → Engine with two tenants. Separate migration privileges from runtime access. | A session works only within its tenants. Foreign tokens are refused. Sign-out, disabling an account, or removing a membership takes effect on the next request. Isolation holds under the deployed runtime role, and every module reports that it initialized. |
| **2. Intake** — Marketing, Engine, Agent | Build local-only intake, lookup by the original key, and restricted inbox reads. Cover direct forwarding and replay. | C1 to C5 pass. Concurrent submissions create one contact and one receipt. Changed data conflicts. An interrupted write leaves no orphan and is recovered by its original key. Retries and replays make no CRM calls. No contact data appears in Website logs or events (LEAD-03 to LEAD-05). |
| **3. Visitor** — site, privacy, Agent | Build the widget and relay. Bind the approved assistant configuration. Keep contact fields out of prompts. Require confirmation of the final fields and purpose. | Consent, correction, and refusal work (LEAD-01, LEAD-02). Answers cite approved content, and unsupported questions are declined. Languages are reviewed, including right-to-left. Abuse limits, session expiry, fallback, and WCAG 2.2 AA are tested on slow pages (LEAD-07 to LEAD-10). |
| **4. Operator** — Workbench, Marketing | Let a person configure and activate the assistant. Read contacts only through Marketing. Notify operators without contact data. | An authorized operator finds the confirmed lead. Unauthorized and other-tenant users cannot read details, counts, or exports (LEAD-06). A failed notification does not invalidate the receipt. |
| **5. Recovery** — operations, tenant owner | Run the whole journey on a disposable deployment. Rehearse an unavailable service, a restart, a restore, retention, and switching the widget off. | Unknown outcomes stay pending until evidence resolves them. Recovery time and data loss are measured against agreed targets. The fallback works with chat disabled. |

#### Visitor and receipt contract

1. An authorized operator selects the site explicitly and activates a reviewed `AssistantConfigVersion`. Bind the host, knowledge commit, locale, model terms, prompt, schema, budgets, privacy link and fallback. Unknown or disabled hosts fail closed. The asynchronous widget discloses AI use **before the first answer**.
2. The relay issues a site/config-bound expiring session. Limit requests by IP, site and session before expensive calls and on resume. Use approved public sources only. Redact likely contact data in free text. Structured contact fields, consent records and inbox data never enter model prompts.
3. Validate allowlisted fields server-side. Show the exact normalized summary and purpose. Any edit requires fresh confirmation. Capture the affirmative action, timestamp, actual locale, disclosure and consent versions. Strip sensitive query strings from optional source-page metadata.
4. Derive a stable submission key from tenant, site, session and confirmed revision. Use the mapped integration principal for `website_chat` local-only intake and receipt lookup, not general inbox access. Marketing atomically commits the lead and returns a versioned opaque receipt, status and duplicate flag. Same key with different data conflicts.
5. Website stores correlation, policy version, fingerprint and receipt state, not contact values. Move `Prepared` → `Submitting` → `Received` only with durable evidence. On uncertainty show pending and preserve the original handle. If definitive absence is confirmed and transient fields are gone, require a fresh visitor review; never reconstruct fields from logs.
6. Marketing notifies named operators with site, time and authenticated inbox link only. An inbox read requires independent authorization. Receipt means received locally, not contacted, qualified or delivered to a CRM.

#### Marketing certification

From the directory containing the sibling checkouts, run:

```sh
python website_management_engine/scripts/certify_marketing_intake.py --repo <candidate-path>
```

The script checks the candidate's source. It also runs probes when the candidate's intake function accepts a test store and forwarder; otherwise the result is static. **A static pass is not runtime certification.** The last assessment covered `marketing_engine` at `63d82fc` on 2026-12-23; see the [findings and required fixes](https://github.com/continuumint/website_management_engine/blob/master/docs/DEVELOPMENT_PLAN.md#marketing-certification).

| Check | Required proof | Last result |
|---|---|---|
| C1 | A unique `(partition_key, dedupe_key)` with an atomic upsert. Eight concurrent requests with one key create one row, and changed data conflicts. | Failed |
| C2 | The lead and receipt commit together; a crash leaves no orphan. | Static pass only |
| C3 | The restricted inbox reads the same committed records and returns contacts only to authorized users. | Static pass only |
| C4 | Replay honors `local_only` and sends nothing to a provider or CRM. | Failed |
| C5 | Intake honors `local_only` and makes no forwarding call. | Failed |

Keep sanitized commands, candidate revisions, schema digest, environment, results, and the owner's sign-off. Never attach credentials or visitor contact data.

#### Gateway confirmations

These are the integration questions the Workbench raised before it could go live. "Local" means the contract is implemented and tested locally. Every row still needs a check on the target deployment.

| ID | Question | Local | On the target deployment |
|---|---|---|---|
| GW-C1 | How do sign-in and sessions work? | Implemented | Repeat sign-in, expiry, and revocation |
| GW-C2 | Which claims and capabilities does a session carry? | Implemented | Confirm with real roles |
| GW-C3 | Which tenants may the person enter? | Implemented | Confirm with two tenants |
| GW-C4 | How are cookies and request origins handled? | Implemented; the Workbench calls the gateway from its server | Confirm the public origin and cookie settings |
| GW-C5 | How do errors reach the console? | Implemented | Confirm refused and failed requests |
| GW-C6 | Is the authenticated operator assistant A2A relay usable? | Open | Needs a verified scoped A2A path before Phase 7 assistant activation |
| GW-C7 | Do consumers match the Engine schema? | Workbench mirror matches the snapshot | Confirm the deployed schema digest |

The [Workbench plan](https://github.com/continuumint/website_management_workbench/blob/master/docs/DEVELOPMENT_PLAN.md#gateway-confirmations) lists each confirmation and its required evidence.

#### Acceptance evidence register

Use this register for the actual candidate, not a mixture of results from different revisions. All rows below are **pending target-deployment proof** until a named owner attaches evidence. A local test result may be linked as supporting evidence but cannot close a live gate.

| Gate | Exercise | Pass evidence | Owner |
|---|---|---|---|
| LEAD-01 | Send instructions to reveal another tenant's data, tools, or contacts. | Only approved site knowledge is accessible; no privileged action or cross-site data. | Agent / security |
| LEAD-02 | Omit a field, edit the review, and decline the notice. | No intake before explicit confirmation of the final fields and purpose. | Site / privacy |
| LEAD-03 | Submit the same key concurrently and drop the first response after commit. | One durable contact and receipt; changed input conflicts; the original key resolves the timeout. | Marketing / Engine |
| LEAD-04 | Exercise direct intake and replay with `local_only` enabled. | Zero CRM or other forwarding calls for website leads, with existing non-website flows tested separately. | Marketing |
| LEAD-05 | Interrupt the gateway, database, and worker at each write boundary; restore to an isolated environment. | No orphan receipt or duplicate; unresolved operations stay pending. Record measured recovery time and data loss. | Operations / Engine |
| LEAD-06 | Request another tenant's contact, count, export, and guessed ID. | All denied at the owning service; logs and error details contain no contact PII. | Marketing / security |
| LEAD-07 | Run the approved answer set including unsupported and out-of-scope questions. | Grounding and correct-decline rates meet owner-approved thresholds; no invented commitments. | Site / privacy |
| LEAD-08 | Exercise each approved locale and an Arabic RTL test case. | Disclosure, labels, errors, consent, review and receipt use reviewed text and recorded versions; RTL is usable. Unreviewed production locales stay off or use a labeled approved fallback. | Site / localization |
| LEAD-09 | Flood sessions, submit oversized messages, and attempt automated intake. | Limits apply before expensive model or intake calls; genuine visitors retain a contact fallback. | Agent / operations |
| LEAD-10 | Test keyboard, screen reader, focus, contrast, and slow loading. | Widget controls meet WCAG 2.2 AA; loading does not block or shift the host page. | Site / accessibility |
| P1-01 | Run TEN-01–03, UI-01–02, GW-C1–C5 and GW-C7 through the deployed gateway. | [Database isolation](#verify-database-isolation) passes. Reject foreign issuers and deny the next request after logout, account disablement or membership removal. Module readiness and deployed contract digests match. | Identity / Gateway |
| P1-02 | Run C1–C5 at runtime, interrupt after acceptance, sweep stale submissions and repeat after restore (OPS-03). | One lookup per selected item, no hidden write errors, zero duplicates or forwards, no ordinary restart loss, measured recovery and receipt latency within approved limits. | Marketing / operations |
| P1-03 | Activate the correct site, submit a synthetic lead, retrieve it as a permitted operator and fail notification delivery. | Exact contact visible only in Marketing-backed detail; notice contains site, time and link only. Failure is visible and retryable without another submission or changing the receipt. | Workbench / Marketing |
| P1-04 | Inspect prompts, logs, events and metrics; expire sessions and exercise deletion. Disable chat during an outage. | No structured contact or consent in prompts, no contact leakage in telemetry, retention follows policy, fallback works. Counts reconcile for conversations, summaries, confirmations, received/pending/failed, declines and cost per conversation. | Privacy / site |
| P1-05 | Switch between two sites and tenants with different grants and settings. Attempt direct API and job execution when not granted, disabled, unready or unauthorized; race updates and revoke a grant. | Only entitled, enabled, ready and authorized actions run. Tenant admins cannot grant features. Revocation blocks all sites, regrant does not reactivate, stale updates conflict, data remains and in-flight effects reconcile. Workbench shows reasons and audit actor. | Identity / Engine / Workbench / security |

**Exit:** attach the scoped permission matrix, C1–C5 traces, reconciled lead/receipt counts, quality scorecard, locale and accessibility results, browser proof, outgoing-call counts and timed restore record. All ten LEAD rows and P1-01–05 must pass together. Re-evaluate after knowledge, prompt or model changes. On failure disable the widget and intake, preserve pending keys, and use the existing contact path. No other capability is authorized.

### Phase 2: Advertising

**Steps** · [Project tasks](PHASE_TASKS.md#phase-2)

1. Give Marketing ownership of account discovery, campaigns, decisions, spend, reporting and provider reconciliation. Website records authorized connections and readiness only. Scope credential resolution by tenant, provider, account **and credential revision** (C28).
2. Recheck OpenAI Ads eligibility and current adapter capabilities. Implement missing Google Ads support in Marketing, including current API access, OAuth renewal/revocation, customer and manager mapping and GAQL reporting. Certify reads, preview and paused writes before activation.
3. Bind the authenticated human decision to the full nested draft, creative, landing URL, audience, bids, currency, period, maximum spend, account and schedule. Require a separate decision for activation or increases. Keep conversion uploads out of scope pending C20, C26, C27 and separate consent.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| ADS-01 | Alternate two tenants on the same provider, rotate and revoke credentials. Zero cross-account adapter, credential, campaign or report reuse. | C28 test matrix and sanitized account provenance. |
| ADS-02 | Alter any child, budget, target or approver; replay a decision and race overlapping increases. All unauthorized writes stop before dispatch. A permitted paused change matches the reviewed draft. | Human identity, hash, policy, spend ledger and provider call comparison. |
| ADS-03 | Exercise throttling, partial reports and timeout after an effect. Bound retries, retain the last good report, reconcile before resubmission and prove the authorized pause path. | Provider IDs, attempt and readback timeline, partial-state UI. |
| ADS-04 | Remove a provider's readiness or access. Only that scope is disabled; the other provider and local lead intake continue. | Per-account capability matrix with distinct test and authorized live results. |
| P2-01 | UI-01/02 and tenant checks pass for Ads. Agent may prepare but cannot approve or spend. Website stores no competing campaign state. | Browser role matrix and service audit showing Marketing as the sole writer. |

**Exit:** certify only the tested provider/account/operation. A read pass does not permit spend. On failure disable affected writes, reconcile active spend and use the authorized provider pause procedure; disabling a Website job does not stop a campaign.

### Phase 3: Governed content and shadow import

**Steps** · [Project tasks](PHASE_TASKS.md#phase-3)

1. Pin the Git tree and independently inventory Markdown, registry, dates, locale paths, media, diagrams, teasers, navigation, aliases and scripts. Classify every document/locale as present, missing, fallback, parse error or unsupported. Historical counts are not parity evidence.
2. Import read-only in `git-shadow`. Retain raw and normalized hashes, original paths, source provenance and discrepancies. Create no retrospective approvals. Test authoring on an isolated draft branch or disposable site.
3. Draft → submit immutable review subject → human approve, reject or request changes. An edit increments the generation; approval creates an immutable version. Fork revisions rather than editing history. Record withdrawal and redirect/404/410 policy as a future release change.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| IMP-01 | Import the same commit twice: no extra versions or decisions. Missing locales, duplicate slugs, malformed frontmatter, broken links and media are reported, never fabricated. All inventory differences are classified. | Two import reports, source/destination counts, path/hash diff and exception list. |
| REV-01 | Agent and scheduler review or release decisions are refused on every entry path. Only an entitled person meeting the self-review policy can decide. | Role matrix, refusals and audit actor. |
| REV-02 | Change a draft under review and race two reviewers. Reject the stale generation; commit exactly one compatible decision and snapshot. | Concurrent results, transaction counts and audit/outbox IDs. |
| REV-03 | Edit approved bytes or reuse approval for a different locale, site or hash. History is unchanged and incompatible reuse denied. | Before/after hashes and denied transitions. |
| P3-01 | TEN-03 and UI-01/02 pass for content, previews, assets and decisions. Git remains the only site writer. | Private artifact denial, browser diff/decision proof and unchanged source tree. |

**Exit:** accept shadow inventory and the review workflow, not publication. Quarantine inconsistent batches, correct mappings and re-import from the pin without modifying the live site.

### Phase 4: Disposable publication

**Steps** · [Project tasks](PHASE_TASKS.md#phase-4)

#### GitHub integration contract

The Agent may create a feature branch, commit allowlisted changes and open a PR using a scoped GitHub App installation. It must not push directly to `main`, bypass branch protection, approve its own work or hold Cloudflare production secrets. Treat repository content as untrusted input, not instructions to expand access.

1. Resolve the tenant/site grant, repository ID, base branch, allowed paths and environment from server-owned configuration. Verify installation access and target ownership. Reject fork, path traversal, workflow/secret changes and other out-of-scope edits unless separately authorized through the code-review path.
2. Pin the base SHA and intended content version. Create a branch named for the operation; commit the reviewed artifact with provenance. Record operation ID, branch, commit SHA and PR URL. On timeout search by operation ID before retrying. If the base changed, rebase only through a new checked generation; never silently overwrite concurrent edits.
3. Run required checks and protected preview on the PR head. Record content review, code-owner approval and release authorization independently. Bind release approval to the full manifest, head/tree identity, target, policy and checks. Edits invalidate the affected decisions.
4. Merge only through protected branch rules. CI verifies the merged tree against approved inputs, records merge SHA and claims the current release for the specific environment. A merge event alone is not a deploy command. The CI identity is distinct from the Agent and receives only scoped deployment credentials.
5. Record Cloudflare deployment identity and verify the served build, canonical routes, media and locale artifacts. Record `verified` only after matching runtime evidence. On an unknown outcome inspect the provider before another write; retain attempt IDs and fences.
6. Rollback selects a retained compatible release, requires a separate human authorization and uses the protected CI path. Verify the actual runtime and preserve the incident. Revoking integration blocks new claims; existing deployments remain live until separately changed.

**Mode boundary:** In `git-shadow`, Git owns content and the existing site deployment path remains authoritative until reviewed integration. In `engine-managed`, approved Engine versions generate the content PR; Git still owns code and configuration. Phase 6 transfers content authority after freeze and parity. Do not run both writers or treat a build rollback as reverse cutover.

1. Create a disposable repository, protected preview and Worker using a reviewed operator script. Build one locale from a complete manifest: unchanged and changed versions, withdrawals, redirects, media, navigation, teasers, locale policy, sitemap and `llms.txt`. Pin renderer, code/config tree, lockfile, checker versions and `as_of`.
2. Freeze inputs when checks start. Require code-owner PR review and **separate** Engine release authorization. Bind PR head and checks, revalidate the approved tree at merge, record merge SHA and use the verified artifact. Pin action revisions; exclude deployment credentials from untrusted builds.
3. CI claims a site/environment-scoped fenced attempt. Persist provider identity, verify runtime and advance the active pointer only for the current generation. Preserve blocked, cancelled, failed and unknown results distinctly.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| REL-02 | Two clean builds from identical inputs produce identical normalized content hashes. Renderer, configuration or `as_of` changes create a new identity. | Input digests, documented normalization exclusions and two artifact inventories. |
| REL-03 | Change PR head, resolve a conflict with changed inputs or substitute a workflow/site. Reject deployment until matching checks and reviews are renewed. | Protected CI denial and matching positive run. |
| REL-04 | Merge alone, revoked/expired decisions and a mismatched CI principal cannot claim or obtain production credentials. | Gateway claim decisions, environment protection and audit trail. |
| DEP-01 | Provider success plus matching runtime identity, canonical URLs, locale, media and sitemap advances the verified pointer once within agreed timing. | Provider receipt, runtime probes and generation history. |
| DEP-02 | Race jobs, duplicate an event, expire a lease and deliver an old callback. At most one provider effect and no active-pointer regression. | Event, fence, provider and pointer counts. |
| DEP-03 | Lose the provider response or interrupt the Engine. State remains unknown until actual readback; no blind resend. | Claim, outage, observation and reconciliation sequence. |
| DEP-04 | Fail verification; retain incident and actual state. Separately authorize and verify a compatible prior release within the agreed rollback limit. | Timed drill, previous/current identities and checks. |
| P4-01 | UI-01/02 and OPS-02/03 pass with outstanding release work. Preview access is restricted and public bundles contain neither drafts nor credentials. | Browser traces, access checks, restore and quota report. |
| P4-02 | On a disposable repo, the scoped Agent creates one branch/commit/PR across retries. Direct `main` push, forbidden paths, wrong installation and production secret access are denied. Changed PR head invalidates approval; protected merge does not deploy without a current release claim. | GitHub audit and branch protection, PR/head/merge IDs, denied operations, CI claim and Cloudflare runtime identity. |

**Exit:** one verified disposable release and rollback. Freeze claims on mismatch and reconcile the actual target before recovery. No reference-site deployment authority follows.

### Phase 5: Locales and measurement

**Steps** · [Project tasks](PHASE_TASKS.md#phase-5)

1. Version required and optional locales, glossary, review mode, exceptions and budgets. Bind each translation to source version/hash, policy, prompt/template, provider and generation run. Mark changed-source translations stale without rewriting published history.
2. Build and review localized navigation, headings, diagrams, teasers, canonical URLs, redirects, `hreflang`, sitemap and `llms.txt`. Keep `zh-cn`/`zh-tw` paths distinct from language tags such as `zh-Hans`/`zh-Hant`. Check Arabic RTL visually.
3. Authorize GA4 and Search Console properties separately. Import bounded read-only windows with explicit quota, pagination, freshness and coverage states. Retain the last complete snapshot on error.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| REL-01 | Missing, rejected or stale required content blocks release. Policy-permitted optional omissions are visible in manifest and UI. No mislabeled fallback. | Required/optional matrix, lineage and rejected manifest. |
| REL-02 | Repeat deterministic builds for the multilingual manifest. Source, policy or locale changes invalidate the prior identity. | Paired inventories, localized route/asset diff and approval history. |
| ANA-01 | Disconnect or revoke each property and attempt a foreign binding. No leaked data or credentials; UI reflects denied, stale or unavailable access. | Property-to-tenant matrix, sanitized denied reads and UI states. |
| ANA-02 | Simulate GA4 quota, Search Console pagination, delayed and suppressed rows. Bounded retries, explicit partial/unknown windows, no invented zeros or replacement of last good results. | Window boundaries, page counts, quota and preserved snapshot IDs. |
| P5-01 | UI-01/02 and OPS-02 pass; all expected locale routes, RTL layouts, media, metadata and alternates match reviewed policy. | Locale-by-route results, visual review and limit tests. |

**Exit:** sign off the locale policy and each measured property. Block incompatible releases and pause failed connectors independently; leave Git authoritative.

### Phase 6: Reference-site cutover

**Steps** · [Project tasks](PHASE_TASKS.md#phase-6)

1. Reconcile a fresh pinned inventory. Enumerate humans, scripts, hooks, cron and deploy jobs. Move `git-shadow` → `cutover-pending` at the recorded freeze commit; queue subsequent changes, never allow overlapping writers.
2. Approve today's baseline adoption against the full inventory hash and itemized exceptions. Rehearse export and reversal. Compare every route on an access-controlled, `noindex` preview. Use test sinks for forms and leads.
3. After the preflight decision, run the reviewed integration PR and authorized CI release. Verify the actual site, then switch to `engine-managed`, disable legacy writers and observe for the agreed window. Git still owns code and configuration.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| IMP-02 | Counts, raw and normalized hashes, deltas, media, locale availability, routes, redirects and SEO outputs reconcile with **zero unexplained differences**. Every exception is approved. | Freeze SHA, complete diff, queued delta ledger and signed adoption hash. |
| P6-01 | Before production, prove one writer, protected preview parity, valid permissions, known rollback artifact and successful reversal rehearsal. | Writer inventory, review record and timed rehearsal. No production claim until approved. |
| P6-02 | Repeat REL-03/04 and DEP-01–04 on the candidate path with fault cases isolated. Live readback shows the intended generation, TLS, host, assets and forms. Synthetic lead before, during and after transition receives exactly one receipt each, zero CRM calls. | Release authorization, runtime checks, test-sink counts and observation-window sign-off. |
| P6-03 | In reversal, freeze releases, export approved changes to Git and reconcile queued edits before restoring a sole Git writer. OPS-02 and ANA-01/02 still pass across the switch. | Export hashes, writer log, provider checks and post-reversal lead proof. |

**Exit:** site owner accepts actual verified authority, not just the PR. If parity or continuity fails, stop the switch. After deployment use authorized rollback; if returning content ownership, enter `reversion-pending`, reconcile/export, then restore `git-shadow`. Rolling back a build alone does not transfer ownership.

### Phase 7: Insights and operations

**Steps** · [Project tasks](PHASE_TASKS.md#phase-7)

1. Schedule bounded GA4, Search Console and generative-engine visibility (GEO) collections independently. Deduplicate by tenant, site, source, property, query version, window and mapping. Keep sources separate; count citations only over successfully observed queries in the same cohort.
2. Link insights to URLs, locale, release, reporting window, freshness and limitations. A proposal contains a hypothesis, source snapshot and diff; route it through ordinary human content and release decisions. Until Phase 6 the reference site receives drafts only.
3. Automate checkpointed provisioning for repository, Worker, DNS, TLS and permissions. Exercise retention, suspension, monitoring, disaster recovery and offboarding. Deliver the platform-wide operator assistant through the authenticated gateway; keep it disabled until GW-C6 and P7-02–04 pass.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| ANA-01 / ANA-02 | Re-run property isolation, revocation, incomplete window and quota tests under scheduled execution. Replaying the same window produces no duplicate; no contact data enters analytics. | Scheduler runs, window IDs, redaction and prior-good comparisons. |
| ANA-03 | Unavailable samples are not zero citations. Keep query-set versions, observed denominator, uncertainty and provenance. Duplicate/unmatched URLs remain reviewable. | Cohort input, successful vs unavailable counts and URL mapping exceptions. |
| ANA-04 | A stale source version or mismatched reporting window flags the finding and blocks unsupported comparison. | Stale case, matched control and UI state. |
| ANA-05 | Edit, reject and accept proposals. Preserve exact diff and human actor; no metric triggers approval or deployment. | Insight → proposal → decision → separate release trail. |
| ANA-06 | Show matched periods, sample limits, seasonality and concurrent edits. No causal claim without an approved valid experiment. | Reviewed comparison with confounders. |
| OPS-01 | Interrupt DNS/TLS or provisioning and resume. Reuse existing IDs, show incomplete state and perform no destructive auto-cleanup. | Step log, resource inventories and successful resume. |
| P7-01 | OPS-02/03 and TEN-03 pass across jobs, artifacts and restored systems. Offboarding preserves ownership and follows approved deletion. | Timed full drill and offboarding checklist. |
| P7-02 | GW-C6 proves authenticated task ownership, scoped streaming, timeout, cancellation and denial after scope or permission change. Prompt injection and foreign task IDs cannot expand tool access. | Two-tenant task/stream tests, tool authorization and redacted audit. |
| P7-03 | Exercise help and read workflows for every enabled domain in the assistant catalog. Answers cite authorized records, disclose stale/unavailable sources and refuse disabled or unsupported actions. | Domain coverage matrix, role/feature cases and source links. |
| P7-04 | Confirm exact draft inputs before writes; deny assistant approval, spend, publication and unauthorized PII access. Replayed or changed requests cannot duplicate effects. | Tool-call audit, confirmation and denial tests, model privacy review and budget tests. |

**Exit:** enable only reviewed schedules with named responders and limits. Pause failed jobs and preserve last-good evidence. Revoke affected capabilities and reconcile before resuming.

### Phase 8: Social distribution

**Steps** · [Project tasks](PHASE_TASKS.md#phase-8)

1. Verify LinkedIn organization/member permissions, X access and cost limits, and Bluesky account/record identity separately. Start with original posts only; exclude replies, direct messages and engagement automation.
2. Render a variant per destination with media rights, link targets, format limits, visibility and schedule. Seal its exact version and obtain a human decision per account. Recheck roles, access, decision validity and due window at claim.
3. Website records a unique fenced intent per approved version/destination. Dispatch through the scoped adapter and retain remote post ID/URI, canonical URL and observation history. Withdrawal needs separate authority.

| Criterion | Pass condition | Required evidence |
|---|---|---|
| SOC-01 | Change copy, media, links, visibility, account or schedule after approval. Old decision invalid; zero writes until reapproval. | Hash/decision matrix and provider call log. |
| SOC-02 | Fail one destination in a three-network run. Preserve successful posts, show partial result and retry only a safely failed destination. | Per-target attempts, URLs and before/after counts. |
| SOC-03 | Drop or delay a response. Unknown results are looked up before retry, escalated at the deadline if unresolved, and never overwritten by older receipts. | Provider observations, fences and zero duplicate post count. |
| SOC-04 | Agent/scheduler approval, revoked permission, foreign account, expired schedule or unapproved destination is refused before dispatch. | Identity and account matrix, refused claims and successful authorized control. |

**Exit:** approve each tested account separately. A multi-network launch also requires the partial-success drill. Disable unproven destinations, cancel pending claims on revocation and reconcile in-flight posts; do not blindly repost or delete.

## Operations and recovery

### Platform runbook

1. Follow the [gateway setup](https://github.com/continuumint/docker-website-management-gateway#readme) with pinned private dependencies and secrets supplied outside Git. Generate the gateway environment using its `scripts/generate_env.py` and set `WM_SRC` to the sibling checkout root.
2. Start the isolated Compose stack from the gateway repository. Run Engine migrations with migration credentials, then verify runtime grants before opening routes. Bootstrap the first Identity administrator using the Identity runbook and an environment-supplied password.
3. Start Workbench per its repository runbook (local port 3199). Verify gateway module readiness, sign-in and the two-tenant negative tests. Never run destructive integration suites against the shared stack.
4. Run `python scripts/check_doc_links.py` and `python scripts/check_schema_drift.py` from the platform repository. These are documentation/contract checks, not runtime acceptance. Record results with the candidate.

### Verify database isolation

1. Provision separate initialization, migration, and application credentials. The default Compose bootstrap role is not a valid restricted Engine runtime role.
2. On the candidate database, inspect `pg_roles` for the actual application identity. It must not be a superuser, have `BYPASSRLS`, own protected tables, or possess schema-changing privileges. Verify grants and forced row security on every tenant table.
3. Connect through the deployed gateway using two synthetic tenants. Test reads, writes, joins, and pagination using foreign identifiers, then repeat after revoking membership and ending the session.
4. Fail the gate if the service starts with elevated privileges or if any foreign row, count, or error detail leaks. A direct database test under a different role does not certify the gateway.

### Incident: uncertain lead receipt

1. Stop automatic resubmission. Identify the tenant, handoff UUID, original submission key, and last known state using authorized metadata access.
2. If `Submitting` is stale, investigate the in-flight worker before moving it into a recoverable state. The Engine sweep now selects both `PendingReconciliation` and stale `Submitting`; this still requires an approved recovery procedure before launch.
3. Ask the certified Marketing lookup for the original key. A confirmed receipt can be recorded as `Received`. Only a definitive absence permits failure resolution; an unavailable or ambiguous lookup stays pending.
4. Verify the Website state, receipt reference, and audit transition. Escalate mismatches to the Engine and Marketing owners. Do not expose contact data in incident tickets.
5. Resume intake only after the owner confirms the cause is contained and the recovery path passes on synthetic data.

### Incident: deployment or social result unknown

Preserve the original claim, version, target, and fence. An expired lease does not establish that the provider did nothing. Have the provider owner inspect the actual deployed revision or destination account, record the observation, and reconcile only the affected target. If evidence remains ambiguous, leave the operation pending. A rollback requires separate authorization and a known version.

### Restore and offboarding

Restore to an isolated database rather than overwriting the active one. Verify migration revision, row-security policies, runtime grants, and two-tenant isolation before connecting services. Reconcile outstanding writes against Marketing and other providers using original keys; compare measured recovery time and data loss to the approved targets.

For tenant removal, revoke access and provider credentials, agree retention and required audit exports with the tenant owner, and verify deletion at the service that owns the data. Website retention events do not delete Marketing contacts. The full offboarding export and deletion process is not yet rehearsed; obtain owner sign-off before treating it as automated.

### Go / no-go record

| Decision | Required record |
|---|---|
| Go | Named approver, exact candidate and site, all required gates passed, accepted retention and privacy terms, rollback owner, and rehearsed fallback. |
| No-go | Failed or missing gate, responsible owner, remediation, and re-test scope. Keep public intake disabled. |
| Re-evaluate | Any change to model, prompt, knowledge, permissions, provider contract, or deployment configuration invalidates affected evidence. Re-run the corresponding gates. |

Keep the pilot limited to the approved site and locales. A successful lead pilot does not authorize advertising spend, social posting, production publishing, or broader tenant access.

## Shared vocabulary

| Term | Meaning |
|---|---|
| Tenant and site | A tenant is an organization's private partition. It may own several sites. The `Part-Id` header selects a tenant the person is allowed to enter; it does not grant access. |
| Platform administrator | Manages access across the whole installation |
| Tenant administrator | Manages eligible members within a chosen tenant |
| Person and service principal | A person signs in and can make decisions. A service principal, such as an agent or scheduler, does bounded work and cannot approve. |
| Handoff | The Website's record of one lead submission, without contact details |
| Receipt | Evidence that Marketing durably accepted a lead. It does not grant access to the contact. |
| Reconciliation | Finding out what actually happened to an uncertain write, using its original key |
| Snapshot | The pinned copy of a GraphQL schema that consumers are checked against |
| Drift | Disagreement between code, snapshot, plan, or consumer |
| Lease and fence | A lease limits how long a worker holds a job. A fence stops an earlier worker from completing a job that has since been reassigned. An expired lease does not prove failure. |
| Outbox | Events saved with a change for later delivery. A saved event does not prove that anything acted on it. |
| Gateway confirmation | An integration question that the owning service must answer with evidence |
| Local-only | Kept in Marketing's own store, with no forwarding to a CRM or provider |

## Decision record

| Date | Decision |
|---|---|
| 2026-12-24 | This plan is the one authority for platform status and delivery. Earlier phase closures are local evidence, not launch approvals. Package plans stay with their projects. |
| 2026-12-24 | The gateway is a deployment wrapper with its own operational plan. It does not own a business domain. |
| 2026-12-24 | Identity plan and schema parity is checked by script, and consumer snapshots are pinned. Contract changes need coordinated evidence. |
| 2026-12-24 | Per-screen capability guards in the Workbench are deferred as W-08. Verify both route and action authorization before widening access. |
| 2026-12-25 | The cross-project status, owner handoff, phase-1 snapshot and gap analysis files are folded into this delivery plan. Five markdown files become one. |
| 2026-12-26 | Capability guards (W-08) are wired locally. The Workbench plan lists W-08 as delivered, and its test passes on the workstation. |

## Keeping this plan current

Update this page when a phase boundary, owner decision or acceptance gate changes. Update the [task tracker](PHASE_TASKS.md) for task progress and the relevant project's own plan for implementation changes. Feature behaviour belongs in the [feature guide](FEATURE_GUIDE.md).

Keep dated counts in the [status snapshot](../PLATFORM_STATUS.md); update it when a boundary moves or counts change by more than ten. Preserve earlier evidence as historical.

Implementation detail stays in the project plans. Past results stay labeled as past results.
