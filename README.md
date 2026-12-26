# Continuumint platform

Start here if you are new to the platform. This page explains how the five projects fit together, how to run them locally and where each kind of information lives.

Continuumint is a multi-tenant website operations platform. A team configures a site, answers visitors from approved content, receives leads that visitors have consented to share, and improves the site through human review.

**Status: local use only. The public pilot is not approved.** See the [delivery plan](DELIVERY_PLAN.md) for the blockers.

## Where to go

| You want to | Read |
|---|---|
| Set up the stack and run it | This page, from "Run the stack locally" down |
| See what each feature does today | [Feature guide](docs/FEATURE_GUIDE.md) |
| Check status, blockers and open decisions | [Delivery plan](DELIVERY_PLAN.md) |
| Deploy or operate the gateway | [Gateway README](../docker-website-management-gateway/README.md) |
| Change code in one project | That project's `AGENTS.md`, then its `docs/DEVELOPMENT_PLAN.md` |

## How the projects fit together

```mermaid
flowchart LR
    O[Operator's browser] --> W[Workbench]
    W -->|server-side calls| G[Gateway]
    G --> I[Identity]
    G --> E[Website Engine]
    I --> PI[(PostgreSQL: wmi)]
    I --> R[(Redis)]
    E --> PE[(PostgreSQL: wme)]
    A[Agent CLI] -.->|offline today| G
    E -.->|not certified| M[Marketing Engine, external]
```

Solid lines run in the local stack. Dotted lines are planned or blocked.

| Project | What it does | Agent and contributor rules | Plan |
|---|---|---|---|
| Identity | Signs people in and decides which tenants they may enter | [AGENTS](../website_management_identity_engine/AGENTS.md) | [Plan](../website_management_identity_engine/docs/DEVELOPMENT_PLAN.md) |
| Website Engine | Stores site records, decisions, lead handoffs and audit history | [AGENTS](../website_management_engine/AGENTS.md) | [Plan](../website_management_engine/docs/DEVELOPMENT_PLAN.md) |
| Workbench | Gives operators a console for administration, records and reviews | [AGENTS](../website_management_workbench/AGENTS.md) | [Plan](../website_management_workbench/docs/DEVELOPMENT_PLAN.md) |
| Agent | Drafts, checks and reconciles work through the `wms` command | [AGENTS](../website_management_agent_system/AGENTS.md) | [Plan](../website_management_agent_system/docs/DEVELOPMENT_PLAN.md) |
| Gateway | Routes requests, checks sessions and packages the stack | [AGENTS](../docker-website-management-gateway/AGENTS.md) | [Plan](../docker-website-management-gateway/docs/DEVELOPMENT_PLAN.md) |

The Marketing Engine is a separate system outside this repository. It will own visitor contact details.

## Run the stack locally

### Before you start

- Docker with Compose v2 or later and BuildKit
- Python 3.12 or later
- Node.js 20.9 or later
- Rust with edition 2024 support, only if you work on the Agent
- A read-only SSH deploy key for the private SilvaEngine packages

### 1. Start the gateway, databases and Redis

Follow [First start](../docker-website-management-gateway/README.md#first-start) in the gateway README. In short:

1. Save the deploy key as `docker-website-management-gateway/secrets/silvaengine_deploy_key`.
2. Run `python scripts/generate_env.py`, then set `WM_SRC=..` in the new `.env`.
3. Build and start the stack.
4. Run the Engine migrations.
5. Create the first platform administrator.

`docker compose up -d` on its own is not enough on a clean clone. The build needs the key, and the containers need the generated settings.

### 2. Start the Workbench

The Workbench runs outside Compose. From `website_management_workbench/`:

```sh
npm install
```

Copy `.env.example` to `.env`. Use that exact name: Git ignores `.env` but not `.env.local`, and the file holds a secret. The two service addresses in it already match the default gateway ports. Generate `WMS_SESSION_KEY` with the command in the file, then build and start:

```sh
npm run build
npm run start -- -p 3199
```

Open `http://127.0.0.1:3199` and sign in as the platform administrator. The identity development server also uses port 3199 by default, so choose another port if you run both.

### 3. Add the optional OMP agent

The A2A route needs an OMP service to process agent tasks. See [Run the optional OMP agent](../docker-website-management-gateway/README.md#run-the-optional-omp-agent). Nothing else in the local stack depends on it.

## Run the tests

> **Use disposable databases.** The Identity tests empty every Identity table, including accounts and roles. They run only against a database named `wmi`, or one named in `WMI_TEST_ALLOW_DATABASE`. The local stack's own database is named `wmi`, so running them there deletes your administrator account. The Engine's PostgreSQL tests also lose data: they roll migrations back to `0005`, which drops the improvement and social tables.

Run each command from the project's own directory.

| Project | Needs | Command |
|---|---|---|
| Identity | `WMI_DATABASE_URL`, `WMI_REDIS_URL`, `WMI_JWT_SECRET` | `python -m pytest website_management_identity_engine/tests -q` |
| Engine | `TEST_DATABASE_URL`, naming a disposable database, for the PostgreSQL tests; the rest run without it | `python -m pytest website_management_engine/tests -q` |
| Workbench | Nothing for the unit tests; the live document tests skip without a test account | `npm run typecheck`, `npm run lint`, `npm test` |
| Agent | Nothing; every test is offline | `cargo test --offline --locked` |

Set variables with `$env:NAME = "value"` in PowerShell or `export NAME=value` in Bash. Report skipped tests separately from passed ones: an Engine run without PostgreSQL does not test tenant isolation.

## Check for schema drift

The Identity plan must list exactly the operations in the published schema. The script resolves its own paths, so it works from any working directory:

```sh
python website_management_platform/scripts/check_schema_drift.py
```

| Exit code | Meaning |
|---|---|
| `0` | The plan and schema match |
| `1` | They differ; the output lists each missing or extra operation |
| `2` | An input file was not found |

Run it whenever you change the Identity schema or sections 8.1 and 8.2 of its plan.

## Where information lives

| Question | Source |
|---|---|
| Is it ready? What is blocked? Who decides? | [Delivery plan](DELIVERY_PLAN.md) |
| What does a feature do, and how do I check it? | [Feature guide](docs/FEATURE_GUIDE.md) |
| What does a term mean? | [Glossary](docs/glossary.md) |
| What is live right now, what blocks the pilot, who decides, and what evidence closes it? | [Delivery plan](DELIVERY_PLAN.md) |
| How is a project designed, and what tests prove it? | That project's plan |
| What must I not break in a project? | That project's `AGENTS.md` and `CODING_STANDARDS.md` |
| How do I deploy or recover? | [Gateway README](../docker-website-management-gateway/README.md), [Engine operations runbook](../website_management_engine/docs/OPERATIONS_RUNBOOK.md) |

Each `docs/ANALYSIS_AND_KICKOFF.md` and the Identity reference analysis are dated records. They explain why a project began as it did; use the plans for current facts.
