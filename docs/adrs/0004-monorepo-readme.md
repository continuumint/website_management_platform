# ADR 0004 — Monorepo `README.md` is the new-contributor entry point

## Status

Accepted 2026-12-24. Superseded 2026-12-26.

Each project now has its own repository, so no monorepo `README.md` exists. The `README.md` of this repository is the entry point for the platform documents.

## Context

A new contributor lands on the repository root. The directory layout has six top-level folders: five code projects and `website_management_platform/`. Each project has its own plan and `AGENTS.md`. Before the monorepo `README.md` was rewritten, the entry point was either the engine's plan (a 470+ line document) or the workbench's plan (a 300+ line document). Neither is right for a first-time reader.

## Decision

The monorepo `README.md` becomes the new-contributor entry point. It is short. It has a one-sentence definition, a "where to go" table, and a "repository layout" table. It points at:

- `website_management_platform/README.md` for how to set up and run the stack locally.
- `website_management_platform/docs/FEATURE_GUIDE.md` for what each feature does.
- `website_management_platform/docs/DEVELOPMENT_PLAN.md` for status, blockers, and open decisions.
- `docker-website-management-gateway/README.md` for the runbook.
- The relevant `AGENTS.md` and `docs/DEVELOPMENT_PLAN.md` for each project the contributor will work in.

The README does not carry implementation detail. That stays in the project plans and the runbooks.

## Consequences

- A new contributor reads the README, picks a project, reads that project's `AGENTS.md` and `docs/DEVELOPMENT_PLAN.md`.
- The README links to files that always exist. If a link points at a file that gets deleted, the README must lose that link.
- The README does not list the project's evidence row counts. Those belong in the project plan and in the delivery plan.
