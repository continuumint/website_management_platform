# Continuumint platform status

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

Last reviewed: 2026-12-26, at HEAD of `main` (`0a2262c`).
Last tested: 2026-12-26, against the live counts table below. The numbers come from the most recent per-project suite runs on the workstation.

This page is the live cross-project status snapshot per [ADR 0001](docs/adrs/0001-platform-status-source-of-truth.md). The full cross-project source of truth lives in the [delivery plan](../DELIVERY_PLAN.md).

## Phase boundary

| Phase | State |
|---|---|
| Phase 0 — Identity module | Closed |
| Phase 1 — Identity operations | Closed |
| Phase 2 — Other projects | Closed |
| Phase 7 — Platform docs and Edge proof | Closed |

## Live counts

| Project | Tests | Result |
|---|---|---|
| Identity | 176 | pass |
| Engine | 216 | pass |
| Workbench | 429 passed, 31 skipped (460 total) | pass |
| Agent | 118 | pass |

The numbers drift as projects land tests. They are not a release gate.

## What works today

An administrator can register a tenant, manage accounts, inspect site records, and decide a content review. The Workbench runs through the gateway. The Identity bridge supplies verified claims. The Engine's row security is on, but the default stack uses one superuser role that bypasses it.

A visitor cannot yet have a live conversation that ends with a contact in an operator's inbox. A saved configuration is not a running assistant, and a recorded handoff is not a contact you can retrieve.

## What runs locally today

The platform runs locally on a workstation with Docker, Python 3.12, Node.js 20.9, and Rust. The docker compose stack starts the gateway, two PostgreSQL services (one per project's database), Redis, and the optional OMP sidecar. Routes for Identity and Engine are registered. A2A and MCP routes are registered but their handlers are not yet wired.

The workbench runs outside compose on port 3199. It signs in through the gateway, picks a tenant from `activeTenants`, and exercises nine screens that read live Engine records.

## Update rule

Update this page when a phase boundary moves or when the live counts change by more than ten. Per [ADR 0001](docs/adrs/0001-platform-status-source-of-truth.md), update the [delivery plan](../DELIVERY_PLAN.md) and the per-project plan when a delivery lands. Do not edit this page when only a feature's behaviour changes; that goes in the [feature guide](docs/FEATURE_GUIDE.md).

When the live counts drift from the snapshot above by more than ten, update the table and add a new "Last reviewed" date.
