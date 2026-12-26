# Continuumint platform development plan

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

This plan is the platform project. The cross-project delivery plan at [`../../DEVELOPMENT_PLAN.md`](../../DEVELOPMENT_PLAN.md) is the source of truth for delivery status, blockers, owner decisions, and the acceptance evidence register. The platform project adds the operational runbook that lives only here. The live cross-project status lives at [`./PLATFORM_STATUS.md`](PLATFORM_STATUS.md).

**Reviewed:** at HEAD of `continuumint/main`.

## What this plan covers

The platform project is one of five code projects plus this documentation layer. It owns:

- Cross-project documentation: this plan, the [feature guide](FEATURE_GUIDE.md), the [glossary](glossary.md), the [ADRs](adrs/), and the [platform status](PLATFORM_STATUS.md).
- The schema drift check at `scripts/check_schema_drift.py`.
- The docker compose operations: how to bring the gateway, two PostgreSQL services, Redis, and the optional OMP sidecar up and down.

The platform project does not own business logic. The five code projects keep authority on their own code and tests. See the [ADR 0001](adrs/0001-platform-status-source-of-truth.md) for what each document in the platform owns.

## Architecture decisions

1. **Single source of truth.** The [PLATFORM_STATUS.md](PLATFORM_STATUS.md) is the live cross-project status. This plan and the [delivery plan](../../DEVELOPMENT_PLAN.md) carry delivery detail. See [ADR 0001](adrs/0001-platform-status-source-of-truth.md).
2. **Plan and schema parity is checked by script.** [`scripts/check_schema_drift.py`](scripts/check_schema_drift.py) compares the Identity plan §8.1 and §8.2 against `website_management_identity_engine/schema_snapshot.graphql`. Run it whenever the Identity schema or the plan changes. See [ADR 0003](adrs/0003-schema-drift-check.md).
3. **Five code projects + this platform project.** Each has its own `AGENTS.md` and `docs/DEVELOPMENT_PLAN.md`. The platform project holds the cross-project docs and the operational runbook.
4. **The gateway is wiring, not business logic.** It owns the compose stack, the route registry, and the auth boundary. See [ADR 0002](adrs/0002-gateway-development-plan.md).

## Repository layout

| Path | Purpose |
|---|---|
| `docs/DEVELOPMENT_PLAN.md` | This file |
| `docs/FEATURE_GUIDE.md` | Feature-by-feature behaviour, with the route or operation that proves each |
| `docs/glossary.md` | Shared vocabulary |
| `docs/adrs/` | Accepted architecture decisions |
| `./PLATFORM_STATUS.md` | Live cross-project status, the source of truth per [ADR 0001](adrs/0001-platform-status-source-of-truth.md) |
| `scripts/check_schema_drift.py` | Identity plan vs schema drift check |
| `README.md` | New-contributor entry point, runbook, test commands |
| `../../DEVELOPMENT_PLAN.md` | Cross-project delivery plan |
| `../../OWNER_HANDOFF.md` | Who owns what was just landed |
| `../../PHASE_1_FINAL_STATE.md` | Historical snapshot of the December 15 phase-1 closure |
| `../../PROJECT_GAP_ANALYSIS.md` | Gap analysis as a working record |

## How to bring up the stack

The compose stack lives under `docker-website-management-gateway/`. The full runbook is in its `README.md`. The summary:

1. Save the deploy key at `docker-website-management-gateway/secrets/silvaengine_deploy_key`. The build needs it.
2. Run `python scripts/generate_env.py` (from the gateway project), then set `WM_SRC=..` in the new `.env`.
3. Build and start: `cd docker-website-management-gateway && docker compose up -d --build`.
4. Run the Engine migrations: `python website_management_engine/scripts/migrate.py`.
5. Create the first platform administrator: `python website_management_identity_engine/scripts/bootstrap_platform_admin.py --email root@example.test --display-name "Root" --password "<password>"`.
6. Start the Workbench outside compose: `cd website_management_workbench && npm install && npm run build && npm run start -- -p 3199`.

The OMP sidecar is optional. Bring it up under the `omp` profile: `docker compose --profile omp up -d`.

## How to verify locally

The full per-project test commands live in the root [README](../../README.md#run-the-tests) and the platform [README](../README.md#run-the-tests). A summary:

| Project | Command | Where |
|---|---|---|
| Identity | `python -m pytest website_management_identity_engine/website_management_identity_engine/tests -q` | from identity package |
| Engine | `python -m pytest website_management_engine/website_management_engine/tests -q` (with `TEST_DATABASE_URL` for PostgreSQL tests) | from engine package |
| Workbench | `npm run typecheck`, `npm run lint`, `npm test` | from workbench directory |
| Agent | `cargo test --offline --locked` | from agent directory |
| Schema drift | `python website_management_platform/scripts/check_schema_drift.py` | from repo root |

Disposable databases only. Identity tests truncate; Engine tests roll back migrations.

## How to keep this plan current

- After a delivery package lands: update the [root DEVELOPMENT_PLAN.md](../../DEVELOPMENT_PLAN.md) and the relevant project's `docs/DEVELOPMENT_PLAN.md`.
- After a phase boundary moves: update [PLATFORM_STATUS.md](PLATFORM_STATUS.md) and this file's "What is live" section.
- After a new piece of operational guidance lands: add it to the appropriate section here.
- After an architecture decision lands: write a new ADR under `adrs/` and reference it from the relevant decision section.

The glossary is updated when a term gains a precise meaning. The feature guide is updated when a feature's behaviour changes. PLATFORM_STATUS is updated only when a phase boundary moves or the live counts change by more than ten.
