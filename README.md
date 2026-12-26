# Continuumint platform

**Public pilot: not approved.** This repo holds the platform project: the cross-project docs, the ADRs, the schema drift check, and the verify-platform skill.

Last reviewed: 2026-12-26, at HEAD of `main` (`9f91b83`).
Last tested: 2026-12-26, against the platform's own checks (`scripts/check_schema_drift.py`, the verify-platform skill, and the live counts in the [delivery plan](DELIVERY_PLAN.md#phase-boundary-and-live-counts)).

Continuumint is a multi-tenant website operations platform. A team configures a site, answers visitors from approved content, receives leads that visitors have consented to share, and improves the site through human review.

The platform project sits beside four code projects and one deployment project. Each lives in its own repository. The platform holds the cross-project docs, the operational runbook, the ADRs, the schema drift check, and the verify-platform skill.

| Sibling repo | What it does |
|---|---|
| [Identity](https://github.com/continuumint/website_management_identity_engine) | Signs people in and decides which tenants they may enter |
| [Website Engine](https://github.com/continuumint/website_management_engine) | Stores site records, decisions, lead handoffs and audit history |
| [Workbench](https://github.com/continuumint/website_management_workbench) | Gives operators a console for administration, records and reviews |
| [Agent](https://github.com/continuumint/website_management_agent_system) | Drafts, checks and reconciles work through the `wms` command |
| [Gateway](https://github.com/continuumint/docker-website-management-gateway) | Routes requests, checks sessions and packages the stack |

The Marketing Engine is a separate system outside GitHub. It will own visitor contact details.

## Where to go

| You want to | Read |
|---|---|
| Set up the stack and run it locally | The [gateway README](https://github.com/continuumint/docker-website-management-gateway#readme) |
| See what each feature does today | [Feature guide](docs/FEATURE_GUIDE.md) |
| Check status, blockers and open decisions | [Delivery plan](DELIVERY_PLAN.md) |
| Look up a term | [Glossary](docs/glossary.md) |
| Understand an architecture decision | [ADRs](docs/adrs/) |
| Change the platform docs | This repo, plus the [delivery plan](DELIVERY_PLAN.md)'s "Keeping this plan current" rule |
| Change code in a sibling project | That project's own repo, its `AGENTS.md`, then its `docs/DEVELOPMENT_PLAN.md` |

## Run the platform checks locally

The platform repo ships one runtime check: the Identity plan vs schema drift check. It works from any working directory because it resolves paths from its own location.

```sh
python scripts/check_schema_drift.py
```

| Exit code | Meaning |
|---|---|
| `0` | The plan and schema match |
| `1` | They differ; the output lists each missing or extra operation |
| `2` | An input file was not found |

Run it whenever you change the Identity schema or sections 8.1 and 8.2 of its plan.

## Replay the Workbench sign-in/sign-out proof

The verify-platform skill lands at `skills/verify-platform/`. Its `SKILL.md` is the entry point, `features/sign-in-sign-out.md` is the operator console proof, and `features/README.md` lists the available features.

The Workbench sign-in/sign-out harness still lives at `e2e-driver/` in the Workbench repo. The skill on this repo is the documentation; the harness is the runner.

## Where information lives

| Question | Source |
|---|---|
| Is it ready? What is blocked? Who decides? | [Delivery plan](DELIVERY_PLAN.md) |
| What does a feature do, and how do I check it? | [Feature guide](docs/FEATURE_GUIDE.md) |
| What does a term mean? | [Glossary](docs/glossary.md) |
| What does an accepted decision say? | [ADRs](docs/adrs/) |
| How do I deploy or recover? | The [gateway README](https://github.com/continuumint/docker-website-management-gateway#readme) and the [Engine operations runbook](https://github.com/continuumint/website_management_engine/blob/main/docs/OPERATIONS_RUNBOOK.md) |

The platform's own `docs/DEVELOPMENT_PLAN.md` is a short operational runbook that names where this repo's work belongs. Sibling repos each have their own `docs/DEVELOPMENT_PLAN.md` for their own design and tests.
