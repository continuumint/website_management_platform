# Phase 0 decision record

This record holds each decision Phase 0 requires, the accountable
owner, the date, the approved value or status, and a sanitized
evidence link. A decision without an owner or a recorded value is not
consent; the corresponding task stays open.

## Phase 0 decisions

### Owner decisions

| Decision | Accountable | Tenant and site | Approved value | Date | Evidence |
|---|---|---|---|---|---|
| Pilot tenant and site | Platform lead | n/a | Not approved | n/a | Blocked |
| Second synthetic tenant | Platform lead | n/a | Not approved | n/a | Blocked |
| Locales in scope | Privacy and site | n/a | Not approved | n/a | Blocked |
| Widget fallback contact path | Site | n/a | Not approved | n/a | Blocked |
| Rollback owner and path | Site | n/a | Not approved | n/a | Blocked |
| Languages in fallback state | Site | n/a | Not approved | n/a | Blocked |
| Model, provider, region, no-training terms, retention | Privacy | n/a | Not approved | n/a | Blocked |
| Disclosure and consent versions | Privacy | n/a | Not approved | n/a | Blocked |
| Quality thresholds and budgets | Privacy | n/a | Not approved | n/a | Blocked |
| Marketing local-only intake owner | Marketing | n/a | Not approved | n/a | Blocked |
| Marketing contact retrieval owner | Marketing | n/a | Not approved | n/a | Blocked |
| Roles that may see contacts | Marketing and Workbench | n/a | Not approved | n/a | Blocked |
| Notification recipients and channel | Marketing and Workbench | n/a | Not approved | n/a | Blocked |
| Two-tenant access, foreign-token rejection, membership removal, revocation | Identity and deployment | n/a | Not approved | n/a | Blocked |
| Handoff retention days | Tenant and operations | n/a | Not approved (proposal: Received 90, Cancelled 90, Failed 180) | n/a | Blocked |
| Marketing contact retention | Marketing | n/a | Not approved (proposal: 90) | n/a | Blocked |
| Recovery time and data-loss targets | Tenant and operations | n/a | Not approved (proposal: RPO ≤ 15 min, RTO ≤ 4 h) | n/a | Blocked |
| Draft actor policy | Editorial | n/a | Not approved (proposal: agent-or-human default) | n/a | Blocked |
| Advertising providers, accounts, approvers, spend, pause | Advertising | n/a | Not approved | n/a | Blocked |
| Social accounts, destinations, revocation | Social | n/a | Not approved | n/a | Blocked |

### Approved values and revisions

The platform repository records the approved values and revisions once
the owners above record them. The current revision IDs are placeholder
values in `docs/PHASE_0_POLICY_VERSIONS.md`.

## Decision triggers

| Trigger | Action |
|---|---|
| An owner records a value | Add a row to the table above with the date and evidence link. |
| An owner rejects a proposal | Replace "Not approved" with the rejected proposal and the rationale. |
| A proposal is unblocked | Mark the row "Approved" with the recorded value and evidence. |
| A new decision is needed | Add a row with the new question and the accountable owner. |

## Limitations

This record is platform-side. Marketing-side decisions live in the
Marketing repository. Identity and deployment decisions live in
`docker-website-management-gateway`. Cross-project decisions reference
both.
