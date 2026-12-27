# Continuumint feature guide

**Public pilot: not approved.** Each feature is described by what runs today, the code path that proves it, and what to verify before the pilot opens intake.

Last reviewed: 2026-12-26.
Last tested: 2026-12-26. `python scripts/check_doc_links.py` exited with 0.
Last tested in a browser: 2026-12-26. The browser checks of that day are in [What was tested on 2026-12-26](../PLATFORM_STATUS.md#what-was-tested-on-2026-12-26). The features below were not each tested on that day.

## Worked workflows and edge cases

These are illustrative acceptance scenarios, not claims that live integrations have passed. The feature inventory below identifies the implemented interface for each step. Use synthetic tenants and contacts when exercising them.

### Accounts and access: remove one tenant's access

1. A platform administrator creates tenants North and South. A user belongs to both; a tenant administrator for North has no platform role.
2. The user signs in and chooses North. The Workbench seals the session and sends the selected partition on server-side requests. Identity validates the session and current membership.
3. The North administrator suspends that membership. On the next request, North must be denied even if the browser still holds its session cookie. South remains available if membership is active.
4. Attempt to change a platform administrator from the North admin screen and directly through the API. Both must refuse the action. Verify the audit trail records the acting person, not a form-supplied actor.

**Failure handling:** expired or revoked sessions require sign-in; a missing membership is permission denied, not an empty tenant. If Identity cannot be reached, show service unavailability rather than trusting old claims.

### Site setup: distinguish connected from ready

1. Register a tenant and create a site with its origin and source locale. A tenant may contain several sites; the current console resolves the first site, so verify the selected site explicitly before interpreting results.
2. Create and activate an assistant configuration version with approved knowledge, model terms, disclosure and consent policy. Connect the intended Marketing partition and record the contract version.
3. Read `siteReadiness`. A connection can exist while intake certification is missing. The screen must identify the unmet requirement rather than reporting the site ready.
4. Revoke the provider or disable the connection. Check the recorded readiness again after updating connection evidence.

**Boundary:** recording a credential reference does not create or validate a provider credential. An owner must provision and revoke it in the secret store or provider account.

### Visitor assistant: answer, decline, then offer follow-up

1. A visitor starts a session on the approved origin. The session is bound to the site and configuration version; disclose that the assistant is AI.
2. For “What are your support hours?”, retrieve the approved support-hours entry and return the answer with its source. For an unrelated question, say that approved knowledge does not answer it.
3. Offer the approved contact fallback without automatically submitting anything. The visitor can decline, correct fields or leave.
4. If the session expires, the budget is exhausted or the site is disabled, stop model requests and show the approved alternative contact path.

**Current boundary:** the Agent demonstrates this with fixtures; the public widget, live model and deployed relay remain pending. Test grounding and disclosure in each reviewed locale, including slow or unavailable services. Do not put structured contact fields into model prompts.

### Lead delivery: recover a lost receipt

1. The visitor reviews the exact fields and purpose. Editing any field invalidates the previous confirmation. Only the confirmed values may enter the restricted Marketing intake.
2. Prepare the Website handoff with a stable submission key and payload fingerprint. Persist `Submitting` before sending. A failed local transition must prevent the remote send.
3. Marketing commits one contact and receipt under the key, but the response is lost. The Website must not claim a confirmed receipt or generate a new key. Park the outcome for reconciliation.
4. Look up the original key. A durable receipt permits `Received`; a definitive absence permits `Failed`; a timeout or inconclusive lookup stays pending. A worker crash while still `Submitting` needs a recovery path too.
5. The authorized Marketing operator reads the contact. The Website handoff contains metadata and the receipt reference only. A notification can fail independently of the durable receipt.

**Expected evidence:** parallel same-key requests create one contact; changed input conflicts; neither intake nor replay forwards to CRM. This sequence describes the required behavior, not a certified live flow.

### Editorial work: reject stale approval

1. Import a pinned Git revision as shadow content. An editor or permitted agent proposes a draft, and the Engine records an immutable version.
2. Request review of that version. The reviewer sees the source, locale, exact text, hash and revision before approving or rejecting.
3. If the subject changes before the decision, reject the stale decision and request a new review. If two reviewers act concurrently, only one decision may win.
4. An approval makes the specific subject eligible for a separately authorized release. It does not publish it. Rejection leaves the editor free to revise and request review again.

**Current boundary:** the console supports decisions, but the complete editing and per-document history experience is not delivered. Draft authoring permissions are an owner decision.

### Releases: a timeout is not a failed deployment

1. Freeze a manifest containing the approved content versions, hashes, build inputs and target. Verify every reference belongs to the intended site and is current.
2. Obtain a human decision for that exact manifest. A worker claims the run with a lease and fence token. Another worker cannot complete the claim with an obsolete token.
3. The provider times out after receiving the request. Record uncertainty; do not immediately dispatch again. Check the provider's actual deployed revision and append verified evidence.
4. If the revision matches, reconcile the run to the observed outcome. If evidence is incomplete, leave it pending. Rollback is a separately authorized change to a known version, not an automatic retry.

**Current boundary:** the console reads manifests and runs; the Agent exercises coordination offline. Prove provider behavior on a disposable target before production.

### Languages and search: detect an outdated translation

1. A site policy requires English and French and marks another locale optional. Record the source version and hash for each translation.
2. Change the English source after French was approved. The old French artifact still exists but is stale for the new release. Require a refreshed translation and review for the required locale.
3. Generate sitemap and language-alternate references from the intended release. Compare canonical URLs, redirects and language routes. Record hashes and provenance.
4. Before cutover, verify required pages and right-to-left layout where applicable. Record optional omissions explicitly and rehearse reversal.

**Boundary:** a generated artifact or successful preflight does not establish linguistic quality, approval or a live DNS change.

### Measurement and improvement: do not turn missing data into zero

1. Register an authorized analytics property by reference. Record a snapshot with its reporting window, timezone, completeness and missing sources.
2. Compare equivalent windows. If one source is unavailable, label the comparison incomplete rather than claiming traffic fell to zero.
3. Record GEO observations for a defined query cohort, locale and answer surface. Distinguish a completed query without citations from a provider that did not answer.
4. Link a proposed improvement to its baseline, evidence and confounders. Human acceptance creates a draft; versioning, review and release remain separate.

**Current boundary:** stored snapshots and offline observations are not proof of live provider ingestion or of causal impact from a content change.

### Social and advertising: partial delivery

1. Create a platform-specific social draft and freeze its text and destination. A person authorizes the exact version for each account.
2. LinkedIn returns a confirmed result; X times out. Preserve LinkedIn's success and mark only X uncertain.
3. Check the X provider account for the original post. Record the observation under the original claim. Retry only when absence is established and authorization still applies.
4. If copy or destination changes, require a new decision. Advertising spend requires a separate Marketing-owned approval and is not implied by the social or website decision.

**Current boundary:** social views and offline contracts exist; live providers and paid campaigns are not delivered by this platform.

### Operations: restore without repeating external writes

1. During an outage, inspect readiness and the recorded transition history. Keep unknown handoffs, deployments and publications pending. Check for stale `Submitting` handoffs as well.
2. Restore backups to an isolated environment. Verify migrations, row-security policies and access under the restricted runtime role before connecting a service.
3. Reconcile each uncertain operation against its owning provider using its original key or claim. Do not mint a replacement merely because the local record is old.
4. Compare measured recovery time and data loss with owner-approved targets. Verify retention and access revocation separately; a flagged retention event is not proof of deletion at Marketing.

**Current boundary:** scheduled jobs are paused and need a deployment scheduler; the receipt sweep needs an injected certified lookup. A healthy HTTP endpoint alone does not prove module readiness.

This guide lists the platform's 52 features. For each one it says what happens today and what to check next. For launch status, blockers and owner decisions, see the [platform plan](DEVELOPMENT_PLAN.md).

**What works today:** an administrator can register a tenant, manage accounts, inspect site records and decide a content review.

**What does not:** a visitor cannot yet have a live conversation that ends with a contact in an operator's inbox. A saved configuration is not a running assistant, and a recorded handoff is not a contact you can retrieve.

## Find what you need

| You want to… | Go to |
|---|---|
| Set up an organization or change access | [1. Accounts and access](#1-accounts-and-access) |
| Configure a site or check readiness | [2. Site management and feature configuration](#2-site-management-and-feature-configuration) |
| Answer a visitor or collect a lead | [3. Visitor assistant](#3-visitor-assistant) and [4. Lead delivery](#4-lead-delivery) |
| Review a change and publish it | [5. Editorial work](#5-editorial-work), [6. Releases](#6-releases) and [7. Languages and search](#7-languages-and-search) |
| Understand traffic or improve content | [8. Measurement and improvement](#8-measurement-and-improvement) |
| Distribute a post or run ads | [9. Social and advertising](#9-social-and-advertising) |
| Operate the platform or handle failures | [10. Operations and integrations](#10-operations-and-integrations) |
| Test a complete pilot journey | [Pilot walkthrough](#pilot-walkthrough) |

## How to read the tables

Each feature has one or more status labels. **A label describes what exists, not approval for production.**

| Status | Meaning |
|---|---|
| **Console** | An operator can perform the action in the Workbench |
| **View** | The Workbench shows the records but cannot perform the action |
| **API** | The backend operations exist without a complete console workflow |
| **Offline** | The Agent runs the flow against simulated services |
| **Setup** | A script or configuration exists |
| **Pending** | The user journey is missing or blocked |

The last column recommends a check. It does not claim the check has passed.

## Who owns what

| Component | Owns | Does not own |
|---|---|---|
| [Identity](https://github.com/continuumint/website_management_identity_engine/blob/master/schema_snapshot.graphql) | Authentication, sessions, accounts, roles and tenant membership | Website content, or access to contacts in Marketing |
| [Website Engine](https://github.com/continuumint/website_management_engine/blob/master/schema_snapshot.graphql) | Site configuration, business records, decisions, handoffs, audit and outbox | The contact inbox, CRM dispatch or provider credentials |
| [Workbench](https://github.com/continuumint/website_management_workbench/tree/master/src/app) | Operator administration, tenant-scoped views and explicit human decisions | Automatic approvals, or service credentials in the browser |
| [Agent](https://github.com/continuumint/website_management_agent_system/blob/master/src/cli.rs) | Bounded drafting, checking and reconciliation | Human approval, unrestricted database access, or live execution today |
| [Gateway](https://github.com/continuumint/docker-website-management-gateway/blob/master/addons/README.md) | Routing, session checks and deployment | Business rules that belong to the services |
| Marketing (external) | Local lead intake, restricted contact retrieval and advertising decisions | Website approval, or forwarding leads to a CRM by default |

## 1. Accounts and access

**Who:** platform administrators manage the installation; tenant administrators manage eligible accounts and memberships within their organization. A tenant is the organization boundary. A site is a website inside that boundary.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 01 | First administrator · **Setup** | A deployment operator runs the [bootstrap script](https://github.com/continuumint/website_management_identity_engine/blob/master/scripts/bootstrap_platform_admin.py) to establish the first platform administrator. This is not open registration. | Repeat bootstrap on an initialized, disposable installation. It must not create another privileged account. |
| 02 | Sign-in and lockout · **Console** | `/sign-in` uses `login`. `me` and `authStatus` identify the current account and sign-in state. Unsuccessful login uses a generic refusal. An administrator can unlock an account. | Check wrong password, locked and disabled accounts, then unlock and retry. |
| 03 | Multi-factor authentication · **Console + API** | `/sign-in/mfa` completes a challenge with `loginWithMfa`. Identity also supports `enableMfa`, `verifyMfa`, `disableMfa` and `adminDisableMfa`. The sign-in page is not a full enrollment or recovery center. | Enroll a factor, sign in, verify the challenge cannot be reused and audit administrator-assisted recovery. |
| 04 | Session management · **Console + API** | Workbench keeps the selected tenant and session credentials in a sealed server-managed cookie. `refreshToken` rotates credentials; `logout`, `logoutAll` and `forceLogout` end different sets of sessions. | Sign in on two devices. Compare single-session logout with global revocation through the deployed gateway. |
| 05 | Accounts and profiles · **Console + API** | `/admin/accounts` lists permitted users and offers creation, enable, disable, unlock, password reset and deletion. Identity exposes `users`, `userSummaryByEmail`, `createUser`, `enableUser`, `disableUser`, `unlockUser`, `adminResetPassword`, `deleteUser`, `updateUserByAdmin`, `updateUserProfile` and `changePassword`. Not every API has a self-service screen. | Verify changes affect only eligible accounts and that disabling an account ends access on the next request. |
| 06 | Tenant registration · **Console** | `/admin/tenants` provisions a Website Engine partition with `createTenant`, then registers it in Identity with `registerTenant`. The retry path preserves the partition identifier. | Interrupt the second operation. Retrying must finish the same tenant rather than create another partition. |
| 07 | Tenant selection · **Console** | `/scope` lets an administrator choose an accessible tenant. `activeTenants` and `userTenants` expose tenant associations. The console sends the selected partition on service requests. | Switch between two tenants and remove membership while a session is active. Confirm stale selection does not show the old tenant's data. |
| 08 | Membership lifecycle · **Console** | `/admin/members` lists members, adds existing or new accounts, suspends, reactivates and removes membership. Operations: `tenantMembers`, `addUserToTenant`, `updateUserTenantStatus`, `removeUserFromTenant`. | Suspend one membership of a multi-tenant user. Access to the other tenant should remain intact. |
| 09 | Platform roles · **Console** | `/admin/platform-admins` grants or revokes the platform role. Identity exposes `roles`, `userRoles`, `assignUserRole` and `revokeUserRole`. This is distinct from adding a tenant member. | Confirm a tenant administrator cannot manage platform roles. Verify the audit record names the acting administrator. |

**Evidence:** [Identity access tests](https://github.com/continuumint/website_management_identity_engine/blob/master/website_management_identity_engine/tests/test_i_ten_01_tenant_access.py) · [Workbench admin actions](https://github.com/continuumint/website_management_workbench/blob/master/tests/admin-actions.test.ts) · [Session tests](https://github.com/continuumint/website_management_workbench/blob/master/tests/session.test.ts). Run the Identity suite only against disposable services: its [fixture](https://github.com/continuumint/website_management_identity_engine/blob/master/website_management_identity_engine/tests/conftest.py) truncates tables.

## 2. Site management and feature configuration

**Who:** an operator checking whether a particular site is ready to accept visitors. For a new tenant, site creation and configuration still need backend work before the console has records to display.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 10 | Overview · **Pending** | `/overview` shows the selected tenant and a change-tenant link. Pilot health, pending work and service totals are not populated. | Populate each panel from an authorized source. An unavailable source must not appear as zero outstanding work. |
| 11 | Site registration and selection · **API + View** | `createSite`, `siteList` and `site` manage or retrieve site records. `/sites` shows origin, source and allowed languages, authority mode, active configuration, revision and update information. The console always uses the tenant's first site; an operator cannot choose another. | Add a site picker with pagination. Test two sites in one tenant and more than one page of memberships or sites. |
| 12 | Readiness · **View** | `siteReadiness` combines recorded configuration and Marketing evidence with open requirements. `/sites`, `/connections` and `/leads` show readiness. An active connection alone does not establish intake certification. | Compare an unconfigured site, a connected but uncertified site and one with valid evidence. Each must explain the next action. |
| 13 | Marketing connections · **View** | `/connections` uses `marketingConnectionsBySite` to show mapped endpoint and partition, permitted operations, contract version and evidence. The screen does not provision the integration. | Prove the mapping points to the correct Marketing tenant and names the certified contract version. |
| 14 | Error and availability states · **View** | `/states` is a reference gallery for not connected, not available, loading, empty, stale, permission denied, failed, blocked and pending reconciliation. These examples are not live service measurements. | Test each real page with a refused request, an unavailable service and a successful empty result. Keep them visually distinct. |

**Evidence:** [Overview implementation](https://github.com/continuumint/website_management_workbench/blob/master/src/app/%28operator%29/overview/page.tsx) · [Site scope](https://github.com/continuumint/website_management_workbench/blob/master/src/server/gateway-scope.ts) · [Membership and site pagination](https://github.com/continuumint/website_management_workbench/blob/master/src/server/identity-gateway.ts) · [Readiness rules](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/queries/site_readiness.py).

### Tenant entitlements and site feature configuration (planned)

The navigation above selects the site. The planned configuration workflow controls which features can run there:

| Control | Who controls it | Example |
|---|---|---|
| Tenant entitlement | Platform administrator | Grant Leads to IdeaBosque; deny Advertising. |
| Site enablement | Authorized tenant administrator | Enable Leads on Site A, leave it off on Site B. |
| User permission | Identity role/action policy | An operator may view permitted leads only with separate Marketing contact access. |
| Readiness | Owning services and certification | Block Leads until local-only intake, privacy and other prerequisites pass. |

Under Platform Administration → Tenants → Feature Entitlements, a platform administrator grants or revokes features. Under the selected site → Feature Configuration, a tenant administrator configures and requests enablement of entitled features. Show grant, requested setting, readiness reasons and effective state separately. A grant does not activate a site; an enabled but unready feature remains blocked.

Revoking a grant blocks new actions for all tenant sites. Regranting requires a fresh site enablement. Existing records remain subject to access and retention policy; reconcile in-flight effects. Enabling a feature never approves a release, spend or social post. The existing site/readiness views do not yet provide this unified entitlement management. See the [platform plan](DEVELOPMENT_PLAN.md#site-feature-management) and [Phase 1 tasks](PHASE_TASKS.md#phase-1).

## 3. Visitor assistant

**Who:** a site owner defines what the assistant may answer. A visitor asks a question and may choose to request follow-up. This is separate from operator chat in the Workbench.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 15 | Configuration versions · **API + View** | `putAssistantConfigVersion` records a configuration; `assistantConfigVersionsBySite` lists versions; `activateAssistantConfig` selects one. `/sites` displays the active reference, not a complete editor or activation wizard. | Configure knowledge, provider terms, locale, disclosure and consent for one disposable site. Confirm the selected version is visible and reversible. |
| 16 | Visitor session · **API + Offline** | `createAssistantSession` and `expireAssistantSession` manage visitor sessions. The Agent binds a session to site and configuration details so a conversation can use a consistent policy. | Change configuration during a conversation. Check the original session's policy, new sessions, expiration and site isolation. |
| 17 | Knowledge answers · **Offline** | `wms assistant answer` uses approved fixture entries and deterministic keyword matching. The result carries disclosure and citations when supported. Unsupported questions get a fallback offering human follow-up. | Evaluate approved answers, ambiguous questions and fallback in each pilot language using the intended provider. |
| 18 | Usage limits and input controls · **Offline** | The sample policy limits message count, question length and accepted lead fields. It specifies six messages and 2,000 characters per question. These are fixture settings, not approved customer limits. | Establish site-specific limits and cost ceilings. Test accessible fallback when a limit is reached. |
| 19 | Public widget and model · **Pending** | Backend session operations and an offline assistant exist. The checked-in CLI refuses live transport. There is no completed public widget-to-approved-model workflow here. | On a disposable site, demonstrate disclosure, cited answers, fallback, consent, session expiry and an operator-controlled shutdown. |

**Example:** the sample policy contains support hours and a returns policy. “When is support open?” can be answered from that material. For an unsupported question, the intended result is an honest fallback, not an invented answer or automatic lead submission.

**Evidence:** [Sample policy](https://github.com/continuumint/website_management_agent_system/blob/master/config/policy_v1.json) · [Answer selection](https://github.com/continuumint/website_management_agent_system/blob/master/src/assistant/knowledge_answer.rs) · [Assistant tests](https://github.com/continuumint/website_management_agent_system/blob/master/tests/assistant_flow.rs).

## 4. Lead delivery

**Who:** a visitor confirms what they want to send; an operator monitors delivery; an authorized Marketing user retrieves the contact. These are three different actions.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 20 | Review and consent · **Offline** | `wms leads review` prepares a review of permitted fields. The fixture allows name, email, phone and message. Confirmation is tied to the reviewed values and policy. The visitor must confirm again after edits. | Change a field after review and require fresh confirmation. Confirm no contact is sent before consent. |
| 21 | Stable submission key · **API + Offline** | `prepareLeadHandoff` creates a `Prepared` record. A retry with the same key and matching confirmed data can reuse it; changed data conflicts. Website Engine stores identifying metadata and a fingerprint rather than a contact inbox. | Send concurrent identical submissions, then a changed payload with the same key. Check both Website and Marketing stores for duplicates. |
| 22 | Local-only intake · **Offline + Pending** | `wms leads submit` coordinates the handoff. `recordLeadHandoffOutcome` records progress. Marketing must retain the contact locally and return a durable receipt without forwarding to CRM. The external certification remains open. | Require one durable Marketing record, one receipt, authorized readback and no outbound CRM calls, including on replay. |
| 23 | Receipt recovery · **API + Offline** | `reconcileLeadHandoff` and `wms leads reconcile` use the original key. A found receipt resolves to `Received`; confirmed absence resolves to `Failed`; insufficient evidence stays pending. The scheduled sweep requires an injected lookup. | Interrupt every write boundary. Recover stale `Submitting` records, use one lookup per attempt and preserve the original key. |
| 24 | Operator handoff history · **View** | `/leads` reads `leadHandoffList`; `leadHandoff` supports an individual lookup. Visible fields include site, connection, time, receipt state, reference and consent version. The page's “Lead inbox” label describes metadata, not contact access. | Rename the screen to “Lead handoffs.” Make pending records actionable and keep contact values out of Website logs and displays. |
| 25 | Contact retrieval and notifications · **Pending** | Marketing must provide the separately authorized contact inbox. Receiving a receipt does not prove the operator can retrieve the lead. Notification recipients and retention require owner decisions. | Have an authorized operator retrieve the synthetic contact, verify another operator is denied and check the approved notification route. |

**Evidence:** [Engine recovery sweep](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/rules/receipt_reconciliation.py) · [Handoff state machine](https://github.com/continuumint/website_management_agent_system/blob/master/src/marketing/handoff.rs) · [Marketing certification criteria](https://github.com/continuumint/website_management_engine/blob/master/docs/DEVELOPMENT_PLAN.md#marketing-certification) · [Leads view](https://github.com/continuumint/website_management_workbench/blob/master/src/features/leads/read.ts).

## 5. Editorial work

**Who:** an editor or Agent proposes content; an authorized person reviews the exact version. For the initial pilot, Git remains the source of published site content.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 26 | Shadow import · **API + Offline** | `importShadowContent` and `wms content import` record existing site content and source lineage for comparison. Import does not take over the live website. | Re-import the same source revision and compare document, locale and path inventories with Git. |
| 27 | Drafting and amendments · **API + Offline** | `putContentDraft` supports proposed edits. The Agent can propose or amend a draft. `/content` reads `contentDocumentList`; `contentDocument` provides an individual lookup. There is no complete browser editor. | Choose a draft ownership policy and test simultaneous edits without silently losing changes. |
| 28 | Version history · **API + Offline** | `createContentVersion` captures a version; `contentDocumentVersionsByDocument` retrieves lineage. The current `/content` page explicitly defers its per-document history view. | Add a side-by-side comparison of source, locale, exact text and version before review. |
| 29 | Review and decision · **Console + API** | `requestContentReview` creates a request; `/content` reads `decisionRequestList`. A signed-in person approves or rejects with `recordContentDecision`. The decision is tied to the subject hash and revision, not an approver supplied by the form. | Have two reviewers act on the same request. Only one decision should succeed. A changed subject must require a new review. |

**Important distinction:** approving a page does not deploy the website, approve advertising spend or authorize a social post.

**Evidence:** [Content screen](https://github.com/continuumint/website_management_workbench/blob/master/src/app/%28operator%29/content/page.tsx) · [Decision tests](https://github.com/continuumint/website_management_workbench/blob/master/tests/content-decision.test.ts) · [Engine governance tests](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/tests/test_content_governance.py).

## 6. Releases

**Who:** a release manager checks a proposed build and an authorized deployment worker records what actually happened. `/release` is a read-only view.

### 6.1 GitHub repository management and publishing

**Planned / partially implemented.** Repository mappings, release records and offline Agent checks exist. A live branch-to-production workflow has not been certified. The Agent should propose changes through a PR, never push directly to `main` or hold Cloudflare production credentials.

| Capability | Operator experience and behavior |
|---|---|
| Connect repository | An authorized operator selects the site, repository, base branch, allowed paths and environment. Verify repository ownership, GitHub App installation scope and target mapping. A saved mapping is not proof of access. |
| Prepare change | The Agent reads the pinned base SHA, checks site entitlement and permissions, then creates a uniquely named branch. Edit only allowlisted content paths; code, workflows, secrets and deployment configuration require separate review and scope. |
| Commit and open PR | Commit to the feature branch with a change summary and source/version references. Open or update one PR for the operation; after a timeout find the existing branch/PR before retrying. Show the PR URL and head SHA in the release view. |
| Preview and review | Required checks build the exact head, validate content, links, locales, media and SEO, and provide a protected preview. An authorized person reviews the diff. Content approval is distinct from code-owner review and production release authorization. |
| Merge | Branch protection requires reviews and checks. An authorized human or protected merge mechanism merges into `main`; the Agent cannot bypass protection. Changed head or merge inputs invalidate affected approvals. A merge alone is not permission to deploy. |
| Publish and verify | Protected GitHub Actions checks the exact manifest, merged tree, site, environment and current release decision before claiming a fenced deployment. CI deploys to the configured Cloudflare Worker. Show the provider ID and verify runtime release identity, routes and assets before marking verified. |
| Recover | If the response is lost, inspect the actual Worker and reconcile before retrying. A release owner separately authorizes rollback to a retained compatible release; verify the restored runtime. Keep incident and attempt history. |

**Permissions:** Platform administrators grant GitHub integration and publishing entitlements; tenant administrators enable the permitted site capabilities. The Agent needs scoped repository read/branch/PR rights, not approval or production deploy rights. The CI principal needs a separate site/environment claim and protected deployment secrets. Enabling GitHub access alone cannot publish. Revocation blocks new work; reconcile any in-flight effect.

**Example:** An editor requests a change to the French support page. The Agent opens a branch and PR against the pinned base. A reviewer checks the French diff and preview. After protected merge, CI deploys only if the exact release is authorized; the console distinguishes merged, deploying, unknown and verified. If a reviewer edits the PR after approval, run checks and obtain fresh authorization.

**Authority:** Before cutover, Git remains authoritative for site content and the existing publishing path must be explicitly reviewed; do not claim platform-controlled deployment until the protected workflow is integrated. After cutover, approved Engine content generates the PR and manifest; Git still owns code and configuration. Freeze legacy writers at cutover. A build rollback does not itself reverse content authority.

**Acceptance:** On a disposable repository and Worker, demonstrate branch/PR deduplication, rejected direct pushes and unauthorized paths, stale approval denial, protected CI and target isolation, verified runtime and authorized rollback. Test lost responses and revocation without duplicate deploys. See [Phase 4](DEVELOPMENT_PLAN.md#phase-4-disposable-publication) and [task tracker](PHASE_TASKS.md#phase-4).

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 30 | Repository and domain mapping · **API** | `linkGithubRepository`, `githubRepositoryList`, `assignDomain` and `domainAssignmentList` store site-to-repository and domain references. These rows do not provision a repository, change DNS or prove ownership. | Verify permissions, domain ownership, provisioning, recovery and removal against a disposable property. |
| 31 | Release manifest · **API + View** | `freezeReleaseManifest` captures a fixed item set. `releaseManifestList`, `releaseManifest` and `releaseItemsByManifest` expose versions and hashes. Changing inputs should require fresh authorization. | Resolve every item against an approved version. Include code, dependencies, build settings, assets, redirects, locales and target in the release check. |
| 32 | Deployment ownership · **API + View** | `beginDeployRun`, `renewDeployLease` and `completeDeployRun` control a time-limited worker claim. `deployRunsByManifest` shows history. The console does not launch deployments. | Simulate two workers. A worker with an obsolete claim must not complete another worker's deployment. |
| 33 | Provider evidence and recovery · **API + Offline** | `appendProviderDeployment` records signed deployment observations. `wms release` includes preflight, observation and reconciliation. Expiry or an unknown result is not proof that deployment failed. | Lose the provider response after deployment. Look up the actual deployed version before retrying and rehearse rollback. |

**Evidence:** [Release mutations](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/mutations/release.py) · [Agent release tests](https://github.com/continuumint/website_management_agent_system/blob/master/tests/release_flow.rs) · [Workbench release tests](https://github.com/continuumint/website_management_workbench/blob/master/tests/features/release-read.test.tsx).

## 7. Languages and search

**Who:** a localization owner sets language requirements and a publisher checks that the release satisfies them. `/locales` displays recorded policies and artifacts.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 34 | Translation policy · **API + View** | `putTranslationPolicyVersion` and `translationPolicyForSite` define required and optional locales. The Agent can read and write policy versions offline. A listed locale is not evidence that translation is complete. | Require a current, approved translation for each mandatory locale and explain omissions of optional ones. |
| 35 | Search and discovery artifacts · **API + Offline + View** | `wms locales artifact` generates outputs such as sitemaps, language-alternate references and `llms.txt`. `putArtifact` and `artifactList` store and retrieve output hashes and provenance. | Compare generated URLs, languages and canonical references against the exact release. Repeated generation should be consistent. |
| 36 | Cutover preflight · **Offline** | `wms locales preflight` checks coverage without publishing. It does not switch domains or guarantee parity with the old site. | Rehearse language routes, right-to-left layouts where applicable, redirects, missing pages and a reverse cutover. |

**Evidence:** [Locale tests](https://github.com/continuumint/website_management_agent_system/blob/master/tests/locales_flow.rs) · [Workbench locale tests](https://github.com/continuumint/website_management_workbench/blob/master/tests/features/locales-read.test.tsx).

## 8. Measurement and improvement

**Who:** an analyst interprets recorded data; an editor decides whether to turn a proposal into a draft. `/measurement` reports data inputs; `/performance` reports observations and proposals.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 37 | Analytics connections · **API + View** | `createAnalyticsConnection` and `analyticsConnectionList` store source, property and credential references. A reference is not a working Google Analytics 4 or Search Console synchronization. | Verify ownership and read access for a test property, then retrieve a known reporting window. |
| 38 | Metrics snapshots · **API + View** | `recordMetricsSnapshot` and `metricsSnapshotList` preserve reporting windows, timezone, completeness, missing sources and recorded values. The screen does not compute a certified aggregate. | Compare the same period with the source. A missing feed should display as unavailable, not zero traffic. |
| 39 | AI search visibility · **API + Offline + View** | `recordGeoObservation` and `geoObservationList` record observations by query group, locale, answer surface and citations. GEO means generative engine optimization: visibility in generated answers, not geographic traffic. | Repeat a fixed set of queries. Distinguish a completed observation with no citations from a service that did not answer. |
| 40 | Content insights · **API + Offline + View** | `createContentInsight`, `contentInsightList` and `insightEvidenceForInsight` connect findings to baseline and comparison windows, evidence and other possible explanations. | Trace a finding back to the snapshots. Flag incomplete windows and avoid inferring causation from a traffic change alone. |
| 41 | Enhancement proposals · **API + Offline + View** | `createEnhancementProposal` and `enhancementProposalList` capture suggested changes with their evidence and limitations. A person's `acceptEnhancementProposal` creates a reviewable draft, not a version or release. The Performance page is read-only. | Add a human acceptance screen with a diff. Reject proposals based on outdated content and send accepted drafts through normal review. |

**Example:** a decline in search clicks can motivate a proposed title change. An analyst first checks source completeness and seasonality. An editor may accept the suggestion as a draft. Publishing still requires versioning, review and release authorization.

**Evidence:** [Measurement read logic](https://github.com/continuumint/website_management_workbench/blob/master/src/features/measurement/read.ts) · [Performance read logic](https://github.com/continuumint/website_management_workbench/blob/master/src/features/performance/read.ts) · [Proposal acceptance](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/mutations/accept_enhancement_proposal.py).

## 9. Social and advertising

**Who:** a social owner authorizes posts per destination. Marketing separately owns paid advertising. `/social` displays records; it does not publish.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 42 | Social accounts · **API + View** | `linkSocialAccount` and `socialAccountsBySite` record account associations. The Agent models LinkedIn, X and Bluesky. Linking a row does not prove provider permission. | Verify account ownership, allowed destinations, revocation and provider-specific permissions separately. |
| 43 | Draft and freeze · **API + Offline + View** | `createSocialPostDraft`, `socialPostDraftsBySite`, `freezeSocialPostVersion` and `socialPostVersionsByDraft` separate editable text from the exact platform-bound version. | Change the copy or destination after approval. Require a new decision rather than reusing the old one. |
| 44 | Publication and reconciliation · **API + Offline + View** | `beginSocialPublication` claims a destination, `recordSocialPublicationObservation` records the result, `socialPublicationsByVersion` lists outcomes and `reconcileSocialPublication` resolves uncertainty. Live posting is not established. | Simulate one successful destination and one timeout. Never resend the successful post; investigate the uncertain one first. |
| 45 | Paid advertising · **Pending** | Website Engine holds Marketing connection information. There is no delivered campaign editing, budget approval, spend execution or reporting workflow here. | Keep ads outside the visitor pilot. Require Marketing-owned account, approval, budget and provider checks before adding controls. |

**Evidence:** [Agent social flow](https://github.com/continuumint/website_management_agent_system/blob/master/tests/social_flow.rs) · [Engine social tests](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/tests/test_social.py) · [Agent delivery plan](https://github.com/continuumint/website_management_agent_system/blob/master/docs/DEVELOPMENT_PLAN.md).

## Platform operator assistant (planned)

The authenticated Workbench assistant should help operators across the platform, not just answer public visitor questions. It uses the signed-in person's tenant, selected site and permissions. It is not a platform administrator and cannot bypass a feature entitlement, readiness check or human decision. The current protocol routes and offline Agent flows do not establish a live operator assistant.

| Ask the assistant | Expected behavior |
|---|---|
| “Why is this site's Leads feature blocked?” | Explain the tenant grant, site setting and missing readiness evidence; link to configuration. |
| “Help me update the French support page.” | Read the permitted source, prepare a draft and translation with lineage, show the diff and link to review. |
| “Can we publish this release?” | Explain checks, PR head and release authorization. Do not approve, merge or deploy. |
| “What changed in search performance?” | Summarize authorized reporting windows and missing data; distinguish observations from causal claims. |
| “Prepare a social post or ad draft.” | Prepare only through an enabled owning-service draft API; show destination and review links. Never post or spend. |
| “What needs attention?” | Summarize permitted incidents, pending receipts and jobs without exposing contact details or secrets. |

Select a tenant and site before starting. A scope switch starts a new task; it must not carry prior context into the new scope. The assistant shows source links, distinguishes unavailable data from zero, and asks for clarification when the target is ambiguous. A write requires a preview and explicit confirmation of exact inputs plus the owning service's authorization. Human-only decisions remain in the normal review screens.

Each tool call and stream resume rechecks the actor, tenant/site, feature grant, enablement, readiness and action permission. Use a typed allowlist, bounded budgets, timeouts and cancellation; never execute arbitrary shell commands. Log redacted tool outcomes and correlation IDs. Treat content retrieved from repositories or pages as data, not authority. Revoke access to stop new calls and reconcile any in-flight effects.

The assistant is delivered across accepted domains in [Phase 7](DEVELOPMENT_PLAN.md#phase-7-insights-and-operations), with foundational policy in Phase 0. It is not a prerequisite for the public visitor pilot. See [operator assistant tasks](PHASE_TASKS.md#phase-7) and acceptance gates P7-02–04.

## 10. Operations and integrations

**Who:** deployment owners operate services; support staff diagnose incomplete work. These functions are chiefly scripts, protocol routes and backend jobs, not Workbench pages.

| # | Feature and status | What happens today | What to verify next |
|---|---|---|---|
| 46 | Service startup and migration · **Setup** | Compose starts Gateway, PostgreSQL and Redis. The `ops` profile supplies the Engine migration job; `omp` adds an optional sidecar. The Workbench runs separately. A clean clone needs a deploy key, generated settings and `WM_SRC=..` before it starts. | Follow the gateway runbook on a clean machine. Verify module initialization, migrations, first administrator and service-specific reads after restart. |
| 47 | Gateway routing and tenant isolation · **Setup + API** | Identity and Website GraphQL are routed under `/{endpoint_id}/identity_graphql` and `/{endpoint_id}/website_management_graphql`. The identity bridge supplies verified context. Engine `ping` is a basic probe, not a full isolation test. | Separate migration and application database roles: the default stack uses one superuser role, which bypasses row security. With two tenants, verify isolation and immediate revocation on the deployed path using restricted roles. |
| 48 | Tool and agent protocols · **Setup + Pending** | MCP manifests describe tool, streaming, task status and cache routes. A2A manifests describe agent requests, streaming and agent discovery. Route definitions do not establish a working operator chat or public visitor relay. | Demonstrate an authenticated, tenant-scoped request, streamed response, timeout and cancellation before enabling a chat interface. |
| 49 | Audit and outbox · **API** | `stateTransitionsBySubject` exposes recorded state history. An outbox stores events for later processing with relevant business changes. Recording an event is not proof the downstream consumer acted. | Trace one handoff from creation to receipt. Verify actor, tenant, transition and downstream result without putting contact data in the audit trail. |
| 50 | Scheduled maintenance · **Setup** | Engine registers `session-expiry`, `handoff-retention` and `receipt-reconciliation` paused. Retention flags eligible records via events; it does not prove Marketing deleted anything. Identity has a separate expired-record purge script. | Agree retention and recovery targets, run each job in a disposable tenant and confirm repeat execution does not duplicate work. |
| 51 | Monitoring · **Offline** | `wms monitoring` lists, enables, disables and runs `freshness-check`, `stale-source-check` and `recovery-sweep`. These report findings from recorded data. They do not retry publication or resolve uncertain writes automatically. | Configure thresholds and an accountable recipient. Exercise missing data, a stale source and an unresolved handoff separately. |
| 52 | Contract compatibility · **Setup** | A script checks the Identity plan against its schema. The Workbench mirrors the Engine schema, and the Agent pins a copy and records where it came from. | Run schema generation, consumer checks and integration tests in CI. Report skipped live checks separately from executed tests. |

**Evidence:** [Gateway runbook](https://github.com/continuumint/docker-website-management-gateway/blob/master/README.md) · [Runtime settings](https://github.com/continuumint/docker-website-management-gateway/blob/master/scripts/generate_env.py) · [Engine jobs](https://github.com/continuumint/website_management_engine/blob/master/website_management_engine/rules/__init__.py) · [Agent monitoring](https://github.com/continuumint/website_management_agent_system/blob/master/src/monitoring/mod.rs) · [Schema drift check](../scripts/check_schema_drift.py).

## Pilot walkthrough

Use synthetic contacts on a disposable site. Base the launch decision on one completed journey, not on how many screens exist.

| Step | Acceptance evidence | Accountable area |
|---|---|---|
| 1. Provision two tenants | Each operator sees only their site. Revocation takes effect on the next request. The application uses restricted database roles. | Identity and Gateway |
| 2. Prepare a site | The operator can identify the intended site and active configuration, explain each readiness requirement and disable the assistant. | Workbench and Engine |
| 3. Ask two questions | A supported answer cites approved content. An unsupported question offers a usable fallback. Neither sends contact data automatically. | Agent and site owner |
| 4. Confirm a contact | The visitor sees the purpose and exact fields, edits one, confirms again and submits once. Marketing records one local contact and one receipt. | Agent and Marketing |
| 5. Interrupt delivery | Simulate a lost response and a worker stop after the remote commit. Recover by the same key without duplicate contacts or CRM delivery. | Engine, Agent and Marketing |
| 6. Retrieve and reconcile | The Website handoff matches the Marketing receipt. An authorized operator retrieves the contact; another tenant cannot. Repeat after a restore. | Marketing and operations |

**Release decision:** keep public intake disabled until these checks and the [owner decisions](DEVELOPMENT_PLAN.md#owner-decisions-and-evidence) are recorded against the intended deployment. The pilot does not need publishing, social distribution or paid advertising.
