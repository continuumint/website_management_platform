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
| Second synthetic tenant | Platform lead | ideabosque.com | Not approved | n/a | Open |
| Resource aliases | Platform lead | ideabosque.com | Not approved | n/a | Open (no draft proposes a value) |
| Locales in scope | Privacy and site | ideabosque.com | Not approved | n/a | Open |
| Widget fallback contact path | Site | ideabosque.com | Not approved | n/a | Open |
| Rollback owner and path | Site | ideabosque.com | Not approved | n/a | Open |
| Languages in fallback state | Site | ideabosque.com | Not approved | n/a | Open |
| Model, provider, region, no-training terms | Privacy | n/a | Blocked from use (no live model approved; assistant stays on offline fixture) | 2026-12-28 | `PHASE_0_DECISIONS.md#b4-model-and-privacy` |
| Disclosure and consent versions | Privacy | n/a | Blocked from use (fixture versions only) | 2026-12-28 | `PHASE_0_DECISIONS.md#b4-disclosure-and-consent` |
| Quality thresholds and budgets | Privacy and site | ideabosque.com | Blocked from use (no measured threshold) | 2026-12-28 | `PHASE_0_DECISIONS.md#b5-quality-limits` |
| Labeled evaluation set | Privacy and site | ideabosque.com | Blocked from use (no labeled set exists) | 2026-12-28 | `PHASE_0_DECISIONS.md#b5-evaluation-set` |
| Marketing local-only intake owner | Marketing | ideabosque.com | Not approved | n/a | Open (needs named Marketing owner) |
| Marketing contact retrieval owner | Marketing | ideabosque.com | Not approved | n/a | Open (needs named Marketing owner) |
| Marketing contact retention | Marketing | ideabosque.com | Not approved (proposal: 90 days) | n/a | Open |
| Roles that may see contacts | Marketing and Workbench | ideabosque.com | Not approved | n/a | Open |
| Notification recipients and channel | Marketing and Workbench | ideabosque.com | Not approved | n/a | Open |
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
| Pilot tenant and site (B1) | ideabosque.com | bibow (admin) | 2026-12-28 | Site name only. Second synthetic tenant and resource aliases still open. |
| Handoff retention days (B6) | Received 90 days, Cancelled 90 days, Failed 180 days | bibow (admin) | 2026-12-28 | Plan proposal ratified. Source: plan "Targets to ratify". |
| Recovery time and data-loss targets (B6) | RPO ≤ 15 min, RTO ≤ 4 h | bibow (admin) | 2026-12-28 | Plan proposal ratified. Source: plan "Targets to ratify". |
| Model, provider, region, no-training terms (B4) | Blocked from use | bibow (admin) | 2026-12-28 | No live model approved. The assistant stays on the offline fixture. |
| Disclosure and consent versions (B4) | Blocked from use (fixture only) | bibow (admin) | 2026-12-28 | Fixture versions stay as test values. |
| Quality thresholds and budgets (B5) | Blocked from use | bibow (admin) | 2026-12-28 | No measured threshold exists. |
| Labeled evaluation set (B5) | Blocked from use | bibow (admin) | 2026-12-28 | No labeled set exists in the platform tree. |

#### B6 retention and recovery (resolved)

The handoff retention values and the recovery targets are now recorded
under tenant and operations, with bibow (admin) approving on behalf of
that owner. B6 is closed in `PHASE_0_BLOCKERS.md`.

#### B4 model and privacy (blocked from use)

No live model, provider or region is approved. The Agent's policy file
names `fixture-offline` as the provider and the offline-fixture terms
as the model terms. Both remain fixture values until Privacy names a
production model. The lead pilot stays blocked until that naming
lands.

#### B5 quality limits (blocked from use)

The plan sets starting points for console and intake performance but
does not list a measured threshold for the assistant. The
labeled-evaluation set does not exist in the platform tree. Both stay
open until the assistant pilot names them.

## Decision triggers

| Trigger | Action |
|---|---|
| An owner records a value | Add a row to the table above with the date and evidence link. |
| An owner rejects a proposal | Replace "Not approved" with the rejected proposal and the rationale. |
| A proposal is unblocked | Mark the row "Approved" with the recorded value and evidence. |
| A new decision is needed | Add a row with the new question and the accountable owner. |
| An item is blocked from use | Record "Blocked from use" with the rationale. The blocked value is not used in production. |

## Limitations

This record is platform-side. Marketing-side decisions live in the
Marketing repository. Identity and deployment decisions live in
`docker-website-management-gateway`. Cross-project decisions reference
both.

The admin role can record decisions that the plan lets an admin
approve. Decisions the plan names for a separate owner, such as
Marketing or Privacy, need that owner named before they can close.
