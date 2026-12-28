# Phase 0 mapping matrix

This matrix is the versioned Phase 0 record of who can do what, where,
and against which credentials. Each row holds a tenant selector, the
roles allowed, the database or migration identity used, and the
rollback roster.

## Mappings

### Tenant selectors

| Selector | Tenant | Site | Notes |
|---|---|---|---|
| `ep1#part1` | `31e42144-1c5a-4174-9dd2-02e8d215e25e` (pilot) | `site_001` (`https://demo.example.test`) | Demo tenant; not yet approved |
| `ep2#part2` | Second synthetic tenant | n/a | Not yet provisioned |
| `ep3#part3` | n/a | n/a | Reserved |

### Roles

Roles are defined in `website_management_engine/utils/actors.py:40-44`
and verified in `website_management_engine/tests/test_actors.py`.

| Role | Allowed mutations (Engine) | Source of claim | Allowed in Identity |
|---|---|---|---|
| `platform:super_admin` | All (`ALL_MUTATIONS` minus `PLATFORM_ONLY_MUTATIONS` plus `createTenant`) | `is_admin: true` in claims | Yes |
| `tenant_admin` | All (`ALL_MUTATIONS` minus `PLATFORM_ONLY_MUTATIONS`) | `authorizer.py:329` writes the claim when the tenant is selected | Yes |
| `operator` | All (`ALL_MUTATIONS` minus `PLATFORM_ONLY_MUTATIONS`) | Operator principal claim | Yes |
| `editor` | `createSite`, `putAssistantConfigVersion`, `putContentDraft`, `createContentVersion`, `importShadowContent`, `requestContentReview`, `freezeReleaseManifest`, `putTranslationPolicyVersion`, `putArtifact`, `createSocialPostDraft`, `freezeSocialPostVersion` | Editor principal claim | Yes |
| `approver` | `activateAssistantConfig`, `recordContentDecision`, `acceptEnhancementProposal` | Approver principal claim | Yes |

A role of `tenant_admin` in the Engine matches the identity claim
`tenant_admin` (`website_management_identity_engine/website_management_identity_engine/authorizer.py:59`).

### Service principals

| Prefix | Kind | Allowed mutations |
|---|---|---|
| `agent:` | Agent | `AGENT_ALLOWED` set (`utils/agents.py:131-156` in the Agent codebase) |
| `scheduler:` | Scheduler | `SCHEDULER_ALLOWED` set (`utils/agents.py:159-167` in the Agent codebase) |
| `visitor:` | Visitor | None. The Engine rejects a visitor principal with `FORBIDDEN` (`utils/actors.py:313-317`) |

### Restricted database and migration identities

| Identity | Use | Grants |
|---|---|---|
| `wme_runtime` | Application connection | `SELECT, INSERT, UPDATE, DELETE` on Engine tables; `NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE` (`website_management_engine/website_management_engine/tests/test_postgres_certification.py:121-128`) |
| `wme` | Local stack superuser | Superuser. Not safe for the deployed gateway. See `docker-website-management-gateway/docs/PHASE_0_PINS.md`. |
| Migration role | Separate role for `alembic upgrade head` | Not yet defined. The Engine plan's open work row 1 tracks this. |

### Site fallback

The Engine plan specifies the visitor's fallback contact path. That
value is not approved. Recorded as `Not approved` in
`docs/PHASE_0_DECISIONS.md`.

### Access and rollback roster

The access roster names the accounts that exist on the local stack for
testing. The rollback roster names the people who can revert a
deployment and restore data.

| Account | Role | Tenant | Purpose | Restorable by |
|---|---|---|---|---|
| `e2e-admin@example.test` | platform administrator | `31e42144-1c5a-4174-9dd2-02e8d215e25e` | Local end-to-end test account | Local stack reset (`docker compose down -v`) |
| `root.admin@example.test` | platform administrator | n/a | Local sign-in probe account | Local stack reset |
| `ap#p1` | approver | `ep1#part1` | Phase 1 acceptance probe (`tests/test_phase_1_acceptance.py:90`) | Local stack reset |
| `op#1` | operator | `ep1#part1` | Operator probe (`tests/test_actors.py:38`) | Local stack reset |
| `agent:r1` | agent | `ep1#part1` | Agent probe | Local stack reset |
| `scheduler:s1` | scheduler | `ep1#part1` | Scheduler probe | Local stack reset |

The deployed rollback roster requires a person. Recorded as `Not
approved`.

## Foreign-token rejection

A foreign identity token (one minted by another identity provider)
must be rejected at the gateway. The current local stack uses
identity itself, so the rejection path is not exercised. Phase 1 task
`T1-02` covers this.

## Membership removal

Removing a member must revoke access on the next request. The
existing test at
`website_management_identity_engine/website_management_identity_engine/tests/test_i_ten_01_tenant_access.py:35,67,125`
covers this.

## Revocation

`logoutAll` and `forceLogout` are declared in the Identity schema
(`schema_snapshot.graphql`). The behavior is asserted in the Identity
test suite.

## Limitations

This matrix names the identities and roles today. Phase 0 requires a
person to approve the access roster and the rollback roster. The
matrix is draftable and reviewable now; it becomes evidence once the
owner records the approval.
