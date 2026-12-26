# Continuumint delivery plan

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

This page is the single source for cross-project status, decisions, owners, evidence, and release gates. The [feature guide](docs/FEATURE_GUIDE.md) explains what each feature does. Each project's own plan covers its design and tests.

Last reviewed: 2026-12-26.
Last tested: 2026-12-26. `python scripts/check_doc_links.py` exited with 0.
Last tested in a browser: 2026-12-26. The results are in [What was tested on 2026-12-26](PLATFORM_STATUS.md#what-was-tested-on-2026-12-26) on the status page.

A reviewer checks this page when a phase boundary moves, when the live counts change by more than ten, or after a tested delivery.

## The pilot

The first release is a visitor-to-inbox journey on one existing site.

1. A visitor asks a question and gets an answer from approved site content.
2. The visitor chooses to leave contact details, confirms exactly what will be sent, and receives a receipt.
3. An authorized operator retrieves that contact in Marketing.

Two rules hold throughout. A retry never creates a second lead, and no website lead reaches a CRM. Git remains the source of the site's published content. Publishing, social posts, and advertising are not part of the pilot.

## What blocks the pilot

| # | Blocker | Owner | Cleared when |
|---|---|---|---|
| 1 | The Marketing Engine fails three of five intake checks: C1, C4, and C5. | Marketing | All five checks pass at runtime against the candidate. See [Marketing certification](#marketing-certification) |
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

## What works today

An administrator can register a tenant, manage accounts, inspect site records, and decide a content review. The Workbench runs through the gateway. The Identity bridge supplies verified claims. The Engine's row security is on, but the default stack uses one superuser role that bypasses it.

A visitor cannot yet have a live conversation that ends with a contact in an operator's inbox. A saved configuration is not a running assistant, and a recorded handoff is not a contact you can retrieve.

## What runs locally today

The platform runs locally on a workstation with Docker, Python 3.12, Node.js 20.9, and Rust. The docker compose stack starts the gateway, two PostgreSQL services (one per project's database), Redis, and the optional OMP sidecar. Routes for Identity and Engine are registered. A2A and MCP routes are registered but their handlers are not yet wired.

The workbench runs outside compose on port 3199. It signs in through the gateway, picks a tenant from `activeTenants`, and exercises nine screens that read live Engine records.

## Operator's browser proof

The browser scripts are in `e2e-driver/` on the workstation, and no repository holds them. The [verify-platform skill](skills/verify-platform/SKILL.md) holds the doctor, the sign-in and sign-out recipe, and the list of scripts.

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

No run on 2026-12-26 covered every row. Sign-in, tenant choice and sign-out passed in Edge 159 for `e2e-admin@example.test`, and the account creation script passed. The content decision script and the script that opens the operator screens were not run. Both scripts need `rulecheck-admin@example.test`, and that account is not in the database. The [status page](PLATFORM_STATUS.md#what-was-tested-on-2026-12-26) lists every result.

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

The local build phases are 0, 1, 2, and 7. Phases 0 to 2 brought the operations up. Phase 7 closed the gap between the platform docs and reality. The architecture rollout phases 2 to 8 live in [After the pilot](#after-the-pilot); they are not the same numbering.

| Phase | State |
|---|---|
| Phase 0 — Identity module | Closed |
| Phase 1 — Identity operations | Closed |
| Phase 2 — Other projects | Closed |
| Phase 7 — Platform docs and Edge proof | Closed |

The test counts of each project are in the [live counts of the status page](PLATFORM_STATUS.md#live-counts). That page holds the only copy. Update the counts there.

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

## Latest local evidence

The counts below come from the most recent run on the workstation. They prove only what they ran. SQLite does not test PostgreSQL row security, and simulated services do not certify real providers.

| Check | Result |
|---|---|
| Engine, offline | 159 passed, 57 skipped (PostgreSQL cert tests skipped for lack of a disposable database) |
| Engine, with PostgreSQL | 212 passed, 3 skipped (cross-engine identity tests skipped) |
| Workbench, excluding live documents | 428 passed; type check passed |
| Agent, offline | Passed |
| Compose configuration | Valid |
| Identity plan and schema | Match (9 queries, 25 mutations) |
| Identity integration tests | Not run on the local database — they truncate all Identity tables |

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
| Social | Authorize each account and destination separately, and prove that access can be revoked. | Outside the pilot. Website approval never implies permission to post. |

## What is open per project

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
| Capability guards across the operator surface (W-08) | Wired locally. The Workbench plan lists W-08 as delivered, and its test passes (4 of 4, 2026-12-26). |
| Site picker, pagination, assistant setup | Deferred |
| Authorized Marketing inbox | Deferred |

### Docker gateway

The docker gateway's plan lists its own package table. Open gaps:

- Separate database roles (migration role vs runtime role).
- Pinned private packages with a published SBOM.
- A readiness check per module. A healthy gateway does not prove that every module started.

## Pilot delivery order

Agree the pilot tenant, site, and languages first. Tracks 1 to 3 can then run in parallel on synthetic data. Track 4 needs the Marketing contract, and track 5 needs all four. The leads are areas of responsibility, not staffing commitments.

| Track and lead | Work | Evidence to proceed |
|---|---|---|
| **1. Isolation** — Identity, gateway | Verify Workbench → gateway → Engine with two tenants. Separate migration privileges from runtime access. | A session works only within its tenants. Foreign tokens are refused. Sign-out, disabling an account, or removing a membership takes effect on the next request. Isolation holds under the deployed runtime role, and every module reports that it initialized. |
| **2. Intake** — Marketing, Engine, Agent | Build local-only intake, lookup by the original key, and restricted inbox reads. Cover direct forwarding and replay. | C1 to C5 pass. Concurrent submissions create one contact and one receipt. Changed data conflicts. An interrupted write leaves no orphan and is recovered by its original key. Retries and replays make no CRM calls. No contact data appears in Website logs or events (LEAD-03 to LEAD-05). |
| **3. Visitor** — site, privacy, Agent | Build the widget and relay. Bind the approved assistant configuration. Keep contact fields out of prompts. Require confirmation of the final fields and purpose. | Consent, correction, and refusal work (LEAD-01, LEAD-02). Answers cite approved content, and unsupported questions are declined. Languages are reviewed, including right-to-left. Abuse limits, session expiry, fallback, and WCAG 2.2 AA are tested on slow pages (LEAD-07 to LEAD-10). |
| **4. Operator** — Workbench, Marketing | Let a person configure and activate the assistant. Read contacts only through Marketing. Notify operators without contact data. | An authorized operator finds the confirmed lead. Unauthorized and other-tenant users cannot read details, counts, or exports (LEAD-06). A failed notification does not invalidate the receipt. |
| **5. Recovery** — operations, tenant owner | Run the whole journey on a disposable deployment. Rehearse an unavailable service, a restart, a restore, retention, and switching the widget off. | Unknown outcomes stay pending until evidence resolves them. Recovery time and data loss are measured against agreed targets. The fallback works with chat disabled. |

Architecture v5, saved as `multi-tenant-website-management-architecture.md`, defines the LEAD requirements in sections 6, 18 and 21.5. That file is in no repository. On the workstation it sits in the `project_drafts` folder beside the `continuumint` folder.

### Release decision

Record LEAD-01 to LEAD-10 for one candidate. For each, keep the environment, revisions, schema digest, commands, expected and observed results, sanitized artifacts, owner, and date.

Do not open public intake with a failed or skipped gate, or on simulated results. Repeat the answer-quality evaluation after any change to the model, prompts, or knowledge.

## Marketing certification

From the repository root, run:

```sh
python website_management_engine/scripts/certify_marketing_intake.py --repo <candidate-path>
```

The script checks the candidate's source. It also runs probes when the candidate's intake function accepts a test store and forwarder; otherwise the result is static. **A static pass is not runtime certification.** The last assessment covered `marketing_engine` at `63d82fc` on 2026-12-23; the [full report](https://github.com/continuumint/website_management_engine/blob/master/docs/MARKETING_CERTIFICATION.md) has the findings.

| Check | Required proof | Last result |
|---|---|---|
| C1 | A unique `(partition_key, dedupe_key)` with an atomic upsert. Eight concurrent requests with one key create one row, and changed data conflicts. | Failed |
| C2 | The lead and receipt commit together; a crash leaves no orphan. | Static pass only |
| C3 | The restricted inbox reads the same committed records and returns contacts only to authorized users. | Static pass only |
| C4 | Replay honors `local_only` and sends nothing to a provider or CRM. | Failed |
| C5 | Intake honors `local_only` and makes no forwarding call. | Failed |

Keep sanitized commands, candidate revisions, schema digest, environment, results, and the owner's sign-off. Never attach credentials or visitor contact data.

## Gateway confirmations

These are the integration questions the Workbench raised before it could go live. "Local" means the contract is implemented and tested locally. Every row still needs a check on the target deployment.

| ID | Question | Local | On the target deployment |
|---|---|---|---|
| GW-C1 | How do sign-in and sessions work? | Implemented | Repeat sign-in, expiry, and revocation |
| GW-C2 | Which claims and capabilities does a session carry? | Implemented | Confirm with real roles |
| GW-C3 | Which tenants may the person enter? | Implemented | Confirm with two tenants |
| GW-C4 | How are cookies and request origins handled? | Implemented; the Workbench calls the gateway from its server | Confirm the public origin and cookie settings |
| GW-C5 | How do errors reach the console? | Implemented | Confirm refused and failed requests |
| GW-C6 | Is the optional A2A chat relay usable? | Open | Needs a verified A2A path |
| GW-C7 | Do consumers match the Engine schema? | Workbench mirror matches the snapshot | Confirm the deployed schema digest |

The [Workbench checklist](https://github.com/continuumint/website_management_workbench/blob/master/docs/GATEWAY_CONFIRMATION_CHECKLIST.md) holds the detail.

## Architecture decisions

1. **Ownership.** Identity verifies people and membership. The Engine owns tenant-scoped website records. The gateway supplies verified context and routes requests. The Workbench acts for a signed-in person. Marketing owns contacts and advertising approvals.
2. **People decide.** Agents and schedulers may prepare and check work. They cannot approve it. A decision is tied to the exact subject hash and revision, and the approver always comes from the session, never from the request.
3. **Tenant scope is enforced on the server and again in PostgreSQL.** The database check counts only under a role that is not the owner, not a superuser, and has no `BYPASSRLS`. The default stack does not meet this yet (blocker 2).
4. **Contracts are pinned.** Consumers are checked against GraphQL snapshots. The reviewed snapshots hold 9 queries and 25 mutations for Identity, and 31 queries and 35 mutations for the Engine. When the Engine contract changes, update the Workbench and Agent copies with it.
5. **A timeout is not a failure.** Keep the original submission key, park the uncertain write, look for the durable receipt, then reconcile. Never resend first.
6. **The gateway is wiring, not business logic.** Pin its images and packages, keep generated secrets out of Git, and run migrations under separate privileges. A healthy gateway does not prove that every module started.

## Acceptance evidence register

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
| LEAD-08 | Exercise each approved locale, including RTL where in scope. | Disclosure, labels, consent, review, and receipt use the approved locale and recorded versions. | Site / localization |
| LEAD-09 | Flood sessions, submit oversized messages, and attempt automated intake. | Limits apply before expensive model or intake calls; genuine visitors retain a contact fallback. | Agent / operations |
| LEAD-10 | Test keyboard, screen reader, focus, contrast, and slow loading. | Widget controls meet WCAG 2.2 AA; loading does not block or shift the host page. | Site / accessibility |

For each row record candidate commit and image digests, environment, schema digest, test data identifiers, command or procedure, expected versus observed outcome, timestamp, reviewer, and a sanitized artifact link. Record `not run`, `failed`, or `passed` explicitly. A failure or missing artifact blocks the pilot; never include credentials, tokens, or contact values in evidence.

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

## After the pilot

| Phase | Scope | Gate |
|---|---|---|
| 2 | Advertising | Marketing owns campaigns, decisions, and spend. Certify each provider and account separately. Does not block content work. |
| 3–4 | Content and publishing | Reconcile a pinned import with Git, bind approvals to exact versions and build inputs, then prove deployment, readback, and rollback on a disposable target. |
| 5–6 | Languages and cutover | Require current approved translations. Check routes, media, redirects, and measurement. Rehearse the switch and its reversal without interrupting lead collection. |
| 7 | Operations and insights | Verify provider ingestion, freshness, and recovery jobs. A missing source is not zero. Proposals stay drafts until a person accepts them. Operator chat needs GW-C6. |
| 8 | Social | Prove each destination on its own, including stale approvals, partial delivery, and uncertain results. Reconcile before retrying. |

These numbers follow the architecture's rollout phases. They are not the same as the local build phases in the evidence table above.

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

Update this page when a phase boundary moves or when the live counts change by more than ten. Update this page and the relevant project's `docs/DEVELOPMENT_PLAN.md` when a tested delivery lands. Do not edit this page when only a feature's behaviour changes; that goes in the [feature guide](docs/FEATURE_GUIDE.md).

When the live counts drift from the snapshot above by more than ten, update the [Phase boundary and live counts](#phase-boundary-and-live-counts) section and add a new "Last reviewed" date.

Implementation detail stays in the project plans. Past results stay labeled as past results.
