# Phase 0 policy version table

This table records the approved policy versions for Phase 0. Each row
names the policy area, the version that the platform currently uses,
the owner accountable for the version, and the current approval
status.

## Policies

| Policy area | Current version | Owner | Approval status | Evidence |
|---|---|---|---|---|
| Model terms | `offline-fixture-terms-v1` (Agent policy) | Privacy | Not approved (fixture) | `website_management_agent_system/config/policy_v1.json` |
| Consent policy | `consent-policy-v1` (Agent CLI default) | Privacy | Not approved (fixture) | `website_management_agent_system/src/cli.rs:56` |
| Provider | `fixture-offline` | Privacy | Not approved (fixture) | `website_management_agent_system/config/policy_v1.json` |
| Retention days | `Received: 90`, `Failed: 180`, `Cancelled: 90` (proposal) | Tenant and operations | Not approved | `website_management_engine/website_management_engine/rules/__init__.py:107` |
| Identity session retention | `30 days` (default) | Identity | Approved at fixture level | `website_management_identity_engine/scripts/purge_expired_records.py:41` |
| Identity sign-in attempt retention | `180 days` (default) | Identity | Approved at fixture level | `website_management_identity_engine/scripts/purge_expired_records.py:42` |
| Identity idempotency retention | `7 days` (default) | Identity | Approved at fixture level | `website_management_identity_engine/scripts/purge_expired_records.py:40` |
| JWT access TTL | `60 minutes` (default) | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:115-118` |
| JWT refresh TTL | `7 days` (default) | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:117-118` |
| Password minimum length | `12` | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:99` |
| Maximum failed attempts | `5` | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:100` |
| Lockout duration | `30 minutes` | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:101` |
| Session timeout | `60 minutes` | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:102` |
| Session absolute | `720 hours` | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:103` |
| Session renewal | `30 minutes` | Identity | Approved at fixture level | `website_management_identity_engine/website_management_identity_engine/handlers/config.py:104` |
| Engine recent failure lookback | `24 hours` | Operations | Approved at fixture level | `website_management_engine/website_management_engine/queries/site_readiness.py:57` |
| Engine identity HTTP timeout | `10 seconds` | Operations | Approved at fixture level | `website_management_engine/website_management_engine/dev_server.py:59` |
| Stale submitting limit | `900 seconds` | Operations | Approved at fixture level | `website_management_engine/website_management_engine/rules/__init__.py:108` |

## Approval flow

| Action | Outcome |
|---|---|
| Owner approves a fixture value | The row reads "Approved" with the date and a sanitized evidence link. |
| Owner approves a different value | The value is replaced and the old value is moved to a "superseded" section below. |
| Owner marks a value blocked | The row reads "Blocked" with the rationale. The blocked value is not used in production. |

## Superseded values

None yet.

## Limitations

This table is draftable now. Phase 0 requires a person to approve the
rows above. The platform repository holds the matrix; the
Marketing-side policies live in the Marketing repository. The
Privacy-side approvals come from the Privacy owner.
