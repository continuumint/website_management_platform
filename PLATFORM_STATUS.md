# Continuumint platform status

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

Last reviewed: 2026-12-26.
Last tested: 2026-12-26. `python scripts/check_doc_links.py` exited with 0.
Last tested in a browser: 2026-12-26, in Edge 159. See [What was tested on 2026-12-26](#what-was-tested-on-2026-12-26).

This page is the dated cross-project status snapshot per [ADR 0001](docs/adrs/0001-platform-status-source-of-truth.md). The full cross-project source of truth lives in the [product and development plan](docs/DEVELOPMENT_PLAN.md).

## Phase boundary

| Phase | State |
|---|---|
| Phase 0 — Identity module | Closed |
| Phase 1 — Identity operations | Closed |
| Phase 2 — Other projects | Closed |
| Phase 7 — Platform docs and Edge proof | Closed |

## Live counts

No project test suite ran on 2026-12-26. The table gives the newest count of each project and the source of the count.

| Project | Newest count | Source |
|---|---|---|
| Identity | 176 passed | The status page at the phase 7 closure |
| Engine | 218 passed and 3 skipped on PostgreSQL | A kept log of the lead recovery run |
| Workbench | 429 passed and 31 skipped | The status page at the phase 7 closure |
| Agent | 125 passed | A kept log of the lead recovery run |

The [decision record of the lead recovery run](docs/audit/2026-12-26-lead-recovery-decisions.md) is in this repository.

The Engine also passed 163 tests and skipped 58 in its offline suite during the lead recovery run. The logs of that run are in `e2e-driver/.audit/phase9-logs/` on the workstation.

The numbers drift as projects land tests. They are not a release gate.

## What was tested on 2026-12-26

The local stack ran on the workstation. Edge 159 opened the Workbench on port 3199 through the gateway on port 8000. The output of every run is in `e2e-driver/.audit/platform-docs-2026-12-26/` on the workstation.

| Check | Result | What happened |
|---|---|---|
| Doctor (`doctor.js`) | 8 of 9 pass | The sign-in probe fails. Identity records `FAILED_INVALID_PASSWORD` for `root.admin@example.test`. |
| Sign-in, tenant choice and sign-out for `e2e-admin@example.test` | 6 of 6 pass | A visit to `/overview` without a session goes to `/sign-in`. The correct password ends on `/overview`, and the header reads `Signed in as e2e-admin`. The `wb_session` cookie is present and `httpOnly`. The account has 8 live sessions, then 9 after sign-in, then 8 after sign-out. |
| Account creation (`drive_register_edge.js`) | 9 of 9 pass | The script registers a tenant and an account through the gateway. The new account signs in and out. |
| Permission checks (`drive_authz_edge.js`) | 5 checks pass, then the script stops | The gateway refuses a revoked token and a forged token with status 401. The script then fails on `navigator.userAgentData.brands` and exits with 1. |
| Capability guards (`tests/features/capability-guards.test.tsx`) | 4 of 4 pass | The Workbench test for W-08 passes. |
| Sign-in script (`drive_verify_platform.js`) | 1 of 5 is a true pass | Only the redirect of an anonymous visit is a true pass. `rulecheck-admin@example.test` is not in the database, and Identity records `FAILED_NO_USER`. The wrong-password check passes only because that account does not exist. The sign-in check fails. The two sign-out checks pass because the script never signs in. |
| Sign-in script (`drive_workbench_edge.js`) | Reports a failure | The account signs in and reaches `/scope`. The script expects `/overview`. The script exits with 0. |
| Operator screens (`drive_phase5_edge.js`) and content decision (`drive_phase6_edge.js`) | Not run | Both scripts sign in as `rulecheck-admin@example.test`, which is not in the database. |

Every user in the Identity database was created on 2026-12-26 at 01:32 UTC or later. `rulecheck-admin@example.test` is absent. `root.admin@example.test` does not accept the password in `doctor.js`. These two accounts stop the doctor and three scripts from passing.

## What works today

An administrator can register a tenant, manage accounts, inspect site records, and decide a content review. The Workbench runs through the gateway. The Identity bridge supplies verified claims. The Engine's row security is on, but the default stack uses one superuser role that bypasses it.

A visitor cannot yet have a live conversation that ends with a contact in an operator's inbox. A saved configuration is not a running assistant, and a recorded handoff is not a contact you can retrieve.

## What runs locally today

The platform runs locally on a workstation with Docker, Python 3.12, Node.js 20.9, and Rust. The docker compose stack starts the gateway, two PostgreSQL services (one per project's database), Redis, and the optional OMP sidecar. Routes for Identity and Engine are registered. A2A and MCP routes are registered but their handlers are not yet wired.

The workbench runs outside compose on port 3199. It signs in through the gateway, picks a tenant from `activeTenants`, and exercises nine screens that read live Engine records.

## Update rule

Update this page when a phase boundary moves or when the live counts change by more than ten. Per [ADR 0001](docs/adrs/0001-platform-status-source-of-truth.md), update the [platform plan](docs/DEVELOPMENT_PLAN.md), [task tracker](docs/PHASE_TASKS.md) and the per-project plan when a delivery lands. Do not edit this page when only a feature's behaviour changes; that goes in the [feature guide](docs/FEATURE_GUIDE.md).

When the live counts change by more than ten, update the table and the date at the top of this page. After a browser run, replace the section on what was tested.
