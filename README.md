# Continuumint platform

**Public pilot: not approved.** This repo holds the platform project: the cross-project docs, the ADRs, the checks in `scripts/`, and the verify-platform skill.

Last reviewed: 2026-12-26.
Last tested: 2026-12-26. `check_schema_drift.py` and `check_doc_links.py` each exited with 0.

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
| Check product scope, gaps, phase acceptance and release decisions | [Product and development plan](docs/DEVELOPMENT_PLAN.md) |
| Assign and trace implementation work across projects | [Phase task tracker](docs/PHASE_TASKS.md) |
| Look up a term | [Glossary](docs/glossary.md) |
| Read why the lead recovery run made each decision | [Lead recovery decisions](docs/audit/2026-12-26-lead-recovery-decisions.md) |
| Understand an architecture decision | [ADRs](docs/adrs/) |
| Change the platform docs | This repo, plus the [plan update rules](docs/DEVELOPMENT_PLAN.md#keeping-this-plan-current) |
| Change code in a sibling project | That project's own repo, its `AGENTS.md`, then its `docs/DEVELOPMENT_PLAN.md` |

## Run the platform checks locally

The platform repo ships the checks below. Each works from any working directory, because each resolves its paths from its own location.

```sh
python scripts/check_schema_drift.py
python scripts/check_doc_links.py
```

| Script | Exit code 0 | Exit code 1 |
|---|---|---|
| `check_schema_drift.py` | The Identity plan and its schema snapshot list the same operations | At least one operation is in one file and not the other. The output lists each one. |
| `check_doc_links.py` | Every relative link in the Markdown files resolves inside this repository | A link leaves the repository or points at a file or a heading that does not exist. The output lists each link. |

The schema drift check exits with 2 when an input file is missing.

Run the schema drift check when you change the Identity schema or sections 8.1 and 8.2 of its plan. Run the link check after you edit any Markdown file.

## Replay the Workbench sign-in and sign-out proof

The [verify-platform skill](skills/verify-platform/SKILL.md) explains how to start the stack, run the doctor, run the browser scripts, and keep the proof. Its [sign-in and sign-out recipe](skills/verify-platform/features/sign-in-sign-out.md) is the only feature with a recipe.

The browser scripts are in `e2e-driver/` on the workstation. No repository holds them.

## Where information lives

| Question | Source |
|---|---|
| Is it ready? What is blocked? Who decides? | [Product and development plan](docs/DEVELOPMENT_PLAN.md) |
| Who owns each implementation task? | [Phase task tracker](docs/PHASE_TASKS.md) |
| What does a feature do, and how do I check it? | [Feature guide](docs/FEATURE_GUIDE.md) |
| What does a term mean? | [Glossary](docs/glossary.md) |
| What does an accepted decision say? | [ADRs](docs/adrs/) |
| How do I deploy or recover? | The [gateway README](https://github.com/continuumint/docker-website-management-gateway#readme) and [Engine operations and certification](https://github.com/continuumint/website_management_engine/blob/master/docs/DEVELOPMENT_PLAN.md#consolidated-operations-and-certification) |

The platform's `docs/DEVELOPMENT_PLAN.md` is the cross-project product and phase plan. Its task tracker is `docs/PHASE_TASKS.md`. Sibling repos each retain their own `docs/DEVELOPMENT_PLAN.md` for implementation details and tests.
