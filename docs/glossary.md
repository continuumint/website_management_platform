# Glossary

This glossary defines terms used across the platform. Some terms are written for the reader who knows one project but not another. Each entry says how the term is used here and points at the source when the meaning differs from the industry default.

## Tenant and site

A tenant is an organization's private partition in the platform. A tenant may own several sites. The `Part-Id` header selects a tenant the person is allowed to enter; it does not grant access.

The Engine's plan and the Identity plan both identify a tenant by its partition id. See [Identity plan §6](website_management_identity_engine/docs/DEVELOPMENT_PLAN.md#6-who-may-call-what) and [Engine plan §8](website_management_engine/docs/DEVELOPMENT_PLAN.md).

## Platform administrator

A platform administrator manages access across the whole installation. They can create tenants, name other platform administrators, and act on any tenant. Their role row has an empty `tenant_id`. See [Identity plan §6](website_management_identity_engine/docs/DEVELOPMENT_PLAN.md#6-who-may-call-what).

## Tenant administrator

A tenant administrator manages the tenants they belong to. They create accounts that join their tenant at once. They cannot create tenants, name platform administrators, or act on a tenant they do not belong to. See [Identity plan §6](website_management_identity_engine/docs/DEVELOPMENT_PLAN.md#6-who-may-call-what).

## Person and service principal

A person signs in with a username and password (and a one-time code if their account has one). A person can make decisions.

A service principal, such as an agent or scheduler, does bounded work and cannot approve. The Engine refuses a decision when the principal's name starts with `agent-` or `scheduler-`. See [Engine plan §8](website_management_engine/docs/DEVELOPMENT_PLAN.md).

## Handoff

The Website's record of one lead submission, without contact details. A handoff has a unique `submission_key` from the original visit. The handoff stores the partition id, the visitor's site, the content version, and the receipt reference. It does not store contact data.

## Receipt

Evidence that Marketing durably accepted a lead. A receipt has the partition id, the original submission key, and the time Marketing committed to keep the contact. A receipt does not grant access to the contact; the access is in the inbox.

## Reconciliation

Finding out what actually happened to an uncertain write, using its original submission key. A timeout is not a failure. Reconciliation finds the durable receipt before deciding the Website state.

## Snapshot

The pinned copy of a GraphQL schema that consumers are checked against. The Identity module publishes `schema_snapshot.graphql`. The Engine publishes its own. The Workbench and the Agent pin the snapshot their consumers expect.

## Drift

Disagreement between code, snapshot, plan, or consumer. The drift check `scripts/check_schema_drift.py` compares the Identity schema snapshot against the Identity plan §8.1 and §8.2.

## Lease and fence

A lease limits how long a worker holds a job. A fence stops an earlier worker from completing a job that has since been reassigned. An expired lease does not prove failure.

## Outbox

Events saved with a change for later delivery. A saved event does not prove that anything acted on it.

## Gateway confirmation

An integration question that the owning service must answer with evidence. The Workbench raised seven (GW-C1 to GW-C7). Each has a local status and a target-deployment status. See [Workbench checklist](website_management_workbench/docs/GATEWAY_CONFIRMATION_CHECKLIST.md).

## Local-only

Kept in Marketing's own store, with no forwarding to a CRM or provider. Used for the pilot intake.

## WMS (agent command)

The Agent's command-line tool. `wms` drafts, checks, and reconciles work. It has a `live-mode` flag that the Agent refuses when the model and widget are not approved. See [Agent plan §10](website_management_agent_system/docs/DEVELOPMENT_PLAN.md).

## Part-Id

The HTTP header the gateway uses to select a tenant. Every request that needs tenant context sends `Part-Id: <tenant-uuid>`. The gateway rejects the request if the principal is not authorized for that tenant. The header is **not** a grant; it is the tenant under whose context the principal is asking.

## Authorization (authz) and authentication (authn)

Authentication says who a caller is. Authorization says what a caller may reach. The Identity module does both. The Gateway supplies verified context to module resolvers. The Engine's role gate compares the principal's roles to the operation it allows.

## Capability

A single thing a principal may do. Capability guards are per-screen and per-action in the Workbench (W-08, deferred). Capability mapping from plan §2 roles is also deferred until the data shape settles.
