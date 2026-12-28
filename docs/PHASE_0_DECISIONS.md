# Phase 0 decision record

This record holds each decision Phase 0 requires, the accountable
owner, the date, the approved value or status, and a sanitized
evidence link. A decision without an owner or a recorded value is not
consent; the corresponding task stays open.

## Phase 0 decisions

### Owner decisions

| Decision | Accountable | Tenant and site | Approved value | Date | Evidence |
|---|---|---|---|---|---|
| Pilot tenant and site | Platform lead | ideabosque.com | Approved (ideabosque.com) | 2026-12-28 | `PHASE_0_DECISIONS.md#b1-pilot-tenant-and-site` |
| Second synthetic tenant | Platform lead | ideabosque.com | Approved (`tenant-b` at `ep2#part2` mapped to site `https://second.example.test`) | 2026-12-28 | [B1 second tenant](#b1-second-synthetic-tenant); [Mapping proposal](PHASE_0_MAPPING_MATRIX.md#tenant-selectors) |
| Resource aliases | Platform lead | ideabosque.com | Approved (`storage-b`, `preview-b`) | 2026-12-28 | [B1 resource aliases](#b1-resource-aliases); [Mapping proposal](PHASE_0_MAPPING_MATRIX.md#tenant-selectors) |
| Locales in scope | Privacy and site | ideabosque.com | Not approved | n/a | Open |
| Widget fallback contact path | Site | ideabosque.com | Not approved | n/a | Open |
| Rollback owner and path | Site | ideabosque.com | Not approved | n/a | Open |
| Languages in fallback state | Site | ideabosque.com | Not approved | n/a | Open |
| Model, provider, region, no-training terms | Privacy | n/a | Blocked from use (no live model approved; assistant stays on offline fixture) | 2026-12-28 | `PHASE_0_DECISIONS.md#b4-model-and-privacy` |
| Disclosure and consent versions | Privacy | n/a | Blocked from use (fixture versions only) | 2026-12-28 | `PHASE_0_DECISIONS.md#b4-disclosure-and-consent` |
| Quality thresholds and budgets | Privacy and site | ideabosque.com | Blocked from use (no measured threshold) | 2026-12-28 | `PHASE_0_DECISIONS.md#b5-quality-limits` |
| Labeled evaluation set | Privacy and site | ideabosque.com | Blocked from use (no approved set) | 2026-12-28 | [B5 evaluation set](#b5-evaluation-set) |
| Marketing local-only intake delivery owner | Marketing | ideabosque.com | bibow (admin) | 2026-12-28 | [Owner confirmation on #9](https://github.com/continuumint/website_management_platform/issues/9#issuecomment-8163307561) |
| Marketing recovery owner | Marketing | ideabosque.com | bibow (admin) | 2026-12-28 | [B3](#b3-marketing-intake) |
| Marketing contact retrieval owner | Marketing | ideabosque.com | Not approved | n/a | Name the person responsible for retrieving contacts |
| Marketing contact retention | Marketing | ideabosque.com | 90 days | 2026-12-28 | [B3](#b3-marketing-intake) |
| Roles that may see contacts | Marketing and Workbench | ideabosque.com | Explicitly authorized Marketing operators only | 2026-12-28 | [B3](#b3-marketing-intake) |
| Notification channel | Marketing and Workbench | ideabosque.com | Email with a protected inbox link and no contact details | 2026-12-28 | [B3](#b3-marketing-intake) |
| Notification recipient | Marketing and Workbench | ideabosque.com | Testing recipient supplied privately; production unset | 2026-12-28 | [Testing approval on #9](https://github.com/continuumint/website_management_platform/issues/9#issuecomment-8163625027) |
| Marketing delivery milestone | Marketing | ideabosque.com | Phase 1 integration testing | 2026-12-28 | [B3](#b3-marketing-intake) |
| Live Marketing intake | Marketing | ideabosque.com | Disabled until deployment certification | 2026-12-28 | [B3](#b3-marketing-intake) |
| Two-tenant access, foreign-token rejection, membership removal, revocation | Identity and deployment | ideabosque.com | Not approved | n/a | Open |
| Handoff retention days | Tenant and operations | ideabosque.com | Approved (Received 90, Cancelled 90, Failed 180) | 2026-12-28 | `PHASE_0_DECISIONS.md#b6-retention` |
| Recovery time and data-loss targets | Tenant and operations | ideabosque.com | Approved (RPO ≤ 15 min, RTO ≤ 4 h) | 2026-12-28 | `PHASE_0_DECISIONS.md#b6-recovery` |
| Draft actor policy | Editorial | ideabosque.com | Not approved (proposal: agent-or-human) | n/a | Open |
| Advertising providers, accounts, approvers, spend, pause | Advertising | n/a | Not approved | n/a | Open |
| Social accounts, destinations, revocation | Social | n/a | Not approved | n/a | Open |
| Review of operator tool catalog (B7) | Agent, security and privacy | n/a | Not approved | n/a | Open (drafts exist at `drafts/p0_06_tool_catalog.json` and `drafts/p0_06_threat_cases.json`; review pending) |
| Review of feature catalog and role/action matrix (B8) | Platform and security | n/a | Not approved | n/a | Open (draft exists at `drafts/p0_05_feature_catalog.json`; review pending) |

### Approved values and revisions

The platform repository records the approved values and revisions once
the owners above record them. The current revision IDs are placeholder
values in `docs/PHASE_0_POLICY_VERSIONS.md`.

| Decision | Approved value | Reviewer | Date | Notes |
|---|---|---|---|---|
| Pilot tenant and site (B1) | ideabosque.com | bibow (admin) | 2026-12-28 | Site name only. |
| Second synthetic tenant (B1) | `tenant-b` at `ep2#part2` mapped to site `https://second.example.test` | bibow (admin) | 2026-12-28 | Synthetic B only. Not the pilot. Access and rollback roster remain unapproved. |
| Resource aliases (B1) | `storage-b`, `preview-b` | bibow (admin) | 2026-12-28 | Per synthetic B proposal in the mapping matrix. |
| Marketing intake (B3) | [Six approved decisions](#b3-marketing-intake) | bibow (admin) | 2026-12-28 | [Approval on #9](https://github.com/continuumint/website_management_platform/issues/9#issuecomment-8163558812) |
| Handoff retention days (B6) | Received 90 days, Cancelled 90 days, Failed 180 days | bibow (admin) | 2026-12-28 | Plan proposal ratified. Source: plan "Targets to ratify". |
| Recovery time and data-loss targets (B6) | RPO ≤ 15 min, RTO ≤ 4 h | bibow (admin) | 2026-12-28 | Plan proposal ratified. Source: plan "Targets to ratify". |
| Model, provider, region, no-training terms (B4) | Blocked from use | bibow (admin) | 2026-12-28 | No live model approved. The assistant stays on the offline fixture. |
| Disclosure and consent versions (B4) | Blocked from use (fixture only) | bibow (admin) | 2026-12-28 | Fixture versions stay as test values. |
| Quality thresholds and budgets (B5) | Blocked from use | bibow (admin) | 2026-12-28 | No measured threshold exists. |
| Labeled evaluation set (B5) | Blocked from use | bibow (admin) | 2026-12-28 | No labeled set exists in the platform tree. |

#### B1 pilot tenant and site

Only the site name is approved. B1 still requires approval of the
second synthetic tenant and aliases. See the [mapping proposal](PHASE_0_MAPPING_MATRIX.md#tenant-selectors).

#### B1 second synthetic tenant

The synthetic B tenant (`tenant-b` at selector `ep2#part2`) and site
(`https://second.example.test`) are approved as the second synthetic
tenant for Phase 0 testing. The pilot remains ideabosque.com.

#### B1 resource aliases

The disposable aliases for synthetic B (`storage-b`, `preview-b`) are
approved. They are not reused on the pilot.

#### B3 Marketing intake

The [six decisions on #9](https://github.com/continuumint/website_management_platform/issues/9#issuecomment-8163558812)
set policy, not a release date or permission to deploy. Recovery ownership
does not grant contact access. The 90-day period covers Marketing contacts
only, not receipts, transcripts or Website handoffs. No automated deletion
or email dispatch is enabled. See the [remaining contract work](PHASE_0_REVIEW.md#marketing-handoff-v1).

#### B6 retention

Received and cancelled handoff metadata: 90 days. Failed: 180 days.
This is not a retention decision for Marketing contacts or transcripts.

#### B6 recovery

The handoff retention values and the recovery targets are now recorded
under tenant and operations, with bibow (admin) approving on behalf of
that owner. B6 is closed in `PHASE_0_BLOCKERS.md`.

#### B4 model and privacy

No live model, provider or region is approved. The Agent's policy file
names `fixture-offline` as the provider and the offline-fixture terms
as the model terms. Both remain fixture values until Privacy names a
production model. The lead pilot stays blocked until that naming
lands.

#### B4 disclosure and consent

Fixture text and version IDs are not approved notices. No public
collection until Privacy and Site approve each enabled locale.

#### B5 quality limits

The plan sets starting points for console and intake performance but
does not list a measured threshold for the assistant. The
thresholds and budgets remain blocked from use.

#### B5 evaluation set

The [offline seed cases](PHASE_0_POLICY_VERSIONS.md#evaluation-seed)
are not a signed or representative pilot evaluation set.

### T0-07 baseline review

**Hold — synthetic fixtures only.** This is a recommendation under the
[Phase 0 exit rule](DEVELOPMENT_PLAN.md#phase-0-contracts-and-reuse),
not an owner signature. See the [issue review and remaining decisions](PHASE_0_REVIEW.md).
Do not activate intake, public chat, live models, providers or A2A/MCP.
Platform lead must record the reviewed revisions, approved scope,
exclusions, signer, date and evidence after the required decisions.

## Decision triggers

| Trigger | Action |
|---|---|
| An owner records a value | Add a row to the table above with the date and evidence link. |
| An owner rejects a proposal | Replace "Not approved" with the rejected proposal and the rationale. |
| A proposal is unblocked | Mark the row "Approved" with the recorded value and evidence. |
| A new decision is needed | Add a row with the new question and the accountable owner. |
| An item is blocked from use | Record "Blocked from use" with the rationale. The blocked value is not used in production. |

## Limitations

This record is platform-side. Marketing functions are owned by the
Website Platform; see the [native contract](PLATFORM_MARKETING_CONTRACT.md).
Identity and deployment decisions live in
`docker-website-management-gateway`. Cross-project decisions reference
both.

The admin role can record decisions that the plan lets an admin
approve. Decisions the plan names for a separate owner, such as
Marketing or Privacy, need that owner named before they can close.
