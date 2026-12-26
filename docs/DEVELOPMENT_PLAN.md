# Continuumint platform development plan

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

Last reviewed: 2026-12-26.
Last tested: 2026-12-26. `check_schema_drift.py` and `check_doc_links.py` each exited with 0.

This plan is the platform project. The cross-project delivery plan at [`../DELIVERY_PLAN.md`](../DELIVERY_PLAN.md) is the source of truth for delivery status, blockers, owner decisions, and the acceptance evidence register. The platform project adds the operational runbook that lives only here.

## What this plan covers

The platform project holds the cross-project documentation layer and the operational runbook for the platform itself. It owns:

- The cross-project docs that live in this repo: the [delivery plan](../DELIVERY_PLAN.md), the [feature guide](FEATURE_GUIDE.md), the [glossary](glossary.md), and the [ADRs](adrs/).
- The checks in `scripts/`. `check_schema_drift.py` compares the Identity plan with its schema snapshot. `check_doc_links.py` fails when a relative link in a Markdown file does not resolve inside this repository.
- The verify-platform skill at `../skills/verify-platform/`.

The platform project does not own business logic. The four code projects and one deployment project each keep authority on their own code, tests, and runbook in their own repos. See [ADR 0001](adrs/0001-platform-status-source-of-truth.md) for what each document in the platform owns.

## Architecture decisions

1. **Single source of truth.** The [delivery plan](../DELIVERY_PLAN.md) carries every cross-project concern: status, owners, blockers, evidence, phases, gaps, decisions, and recovery procedures. This plan covers only the operational runbook and the cross-project documentation layer. See [ADR 0001](adrs/0001-platform-status-source-of-truth.md).
2. **Plan and schema parity is checked by script.** [`scripts/check_schema_drift.py`](../scripts/check_schema_drift.py) compares the Identity plan §8.1 and §8.2 against `website_management_identity_engine/schema_snapshot.graphql`. Run it whenever the Identity schema or the plan changes. See [ADR 0003](adrs/0003-schema-drift-check.md).
3. **The platform sits beside four code projects and one deployment project.** Each sibling has its own repo, its own `AGENTS.md`, and its own `docs/DEVELOPMENT_PLAN.md`. The platform holds the cross-project docs and the operational runbook.
4. **The gateway is wiring, not business logic.** It owns the compose stack, the route registry, and the auth boundary. See [ADR 0002](adrs/0002-gateway-development-plan.md).
5. **The platform repo is standalone.** Cross-project references point at sibling GitHub repos instead of relative paths into a monorepo. The README holds the table of siblings.
6. **A link into a sibling repository is a full GitHub URL.** `check_doc_links.py` fails on a relative link that leaves this repository.

## Repository layout

| Path | Purpose |
|---|---|
| `docs/DEVELOPMENT_PLAN.md` | This file |
| `docs/FEATURE_GUIDE.md` | Feature-by-feature behaviour, with the route or operation that proves each |
| `docs/glossary.md` | Shared vocabulary |
| `docs/adrs/` | Accepted architecture decisions |
| `docs/audit/` | The decision record of each recovery run |
| `scripts/check_schema_drift.py` | Identity plan vs schema drift check |
| `scripts/check_doc_links.py` | Fails when a relative link in a Markdown file does not resolve inside the repository |
| `skills/verify-platform/` | Doctor, sign-in/sign-out feature map, harness pointers |
| `README.md` | New-contributor entry point |
| `../DELIVERY_PLAN.md` | Cross-project delivery plan (status, owners, blockers, evidence, phases, gaps, decisions, recovery) |

## How to bring up the stack

The compose stack lives in the [gateway repository](https://github.com/continuumint/docker-website-management-gateway). The full runbook is in that repo's `README.md`. The summary:

1. Save the deploy key at `docker-website-management-gateway/secrets/silvaengine_deploy_key`. The build needs it.
2. Run `python scripts/generate_env.py` (from the gateway repo), then set `WM_SRC=..` in the new `.env`.
3. Build and start: `cd docker-website-management-gateway && docker compose up -d --build`.
4. Run the Engine migrations: `python website_management_engine/scripts/migrate.py`.
5. Create the first platform administrator: `python website_management_identity_engine/scripts/bootstrap_platform_admin.py --email root@example.test --display-name "Root" --password "<password>"`.
6. Start the Workbench outside compose: `cd website_management_workbench && npm install && npm run build && npm run start -- -p 3199`.

The OMP sidecar is optional. Bring it up under the `omp` profile: `docker compose --profile omp up -d`.

## How to verify locally

The platform repo ships the checks in the table below. The full per-project suites live in their own repos. The [README](../README.md#where-information-lives) says where to find each one.

| Check | Command | Where |
|---|---|---|
| Schema drift | `python scripts/check_schema_drift.py` | from any working directory |
| Document links | `python scripts/check_doc_links.py` | from any working directory |

Exit codes are documented in the [README](../README.md#run-the-platform-checks-locally).

Disposable databases only. The Identity tests truncate; the Engine's PostgreSQL tests roll back migrations. Both rules live in their own repos' perf tests documentation.

## How to keep this plan current

- After a delivery package lands: update the [delivery plan](../DELIVERY_PLAN.md) and the relevant project's own `docs/DEVELOPMENT_PLAN.md`.
- After a phase boundary moves: update the [delivery plan](../DELIVERY_PLAN.md) "Phase boundary and live counts" section. Do not duplicate the table here.
- After a new piece of platform-side operational guidance lands: add it to the appropriate section above.
- After an architecture decision lands: write a new ADR under `adrs/` and reference it from the relevant decision above.

The glossary is updated when a term gains a precise meaning. The feature guide is updated when a feature's behaviour changes. The delivery plan's "Phase boundary and live counts" section is updated only when a phase boundary moves or the live counts change by more than ten.
