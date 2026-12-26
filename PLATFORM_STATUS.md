# Continuumint platform status

**Public pilot: not approved.** The platform runs locally. It has not been proven with a real Marketing service, a live model, or a deployment that enforces tenant isolation in the database.

This page is the live cross-project source of truth per [ADR 0001](docs/adrs/0001-platform-status-source-of-truth.md). It points at the [delivery plan](docs/DEVELOPMENT_PLAN.md) for the work itself and at the per-project plans for the implementation detail.

**Last closure:** 2026-12-25, phase 7 (platform docs and Edge proof).

## Phase boundary

The plan defines four completed phases. Phase 0 brought the identity module up. Phase 1 wired the operations. Phase 2 brought the other projects onto the same stack. Phase 7 closed the gaps between the platform docs and reality.

| Phase | State |
|---|---|
| Phase 0 — Identity module | Closed |
| Phase 1 — Identity operations | Closed |
| Phase 2 — Other projects | Closed |
| Phase 7 — Platform docs and Edge proof | Closed |

## Live counts at phase 7 closure

| Project | Tests | Result |
|---|---|---|
| Identity | 176 | pass |
| Engine | 216 | pass |
| Workbench | 429 passed, 31 skipped (460 total) | pass |
| Agent | 118 | pass |

The numbers above are the test counts at the phase 7 closure on 2026-12-25. They drift as projects land tests. They are not a release gate.

## What works today

An administrator can register a tenant, manage accounts, inspect site records and decide a content review. The Workbench runs through the gateway. The Identity bridge supplies verified claims. The Engine's row security is on, but the default stack uses one superuser role that bypasses it.

A visitor cannot yet have a live conversation that ends with a contact in an operator's inbox. A saved configuration is not a running assistant. A recorded handoff is not a contact you can retrieve.

## Where to read next

- The [delivery plan](docs/DEVELOPMENT_PLAN.md) holds blockers and open owner decisions.
- The [feature guide](docs/FEATURE_GUIDE.md) lists every feature by what happens today and what to verify next.
- Each project's `docs/DEVELOPMENT_PLAN.md` owns its implementation detail.

## Update rule

Update this page when a phase boundary moves or when the live counts change by more than ten. Per [ADR 0001](docs/adrs/0001-platform-status-source-of-truth.md), update the [delivery plan](docs/DEVELOPMENT_PLAN.md) and the per-project plan when a delivery lands. Do not edit this page when only a feature's behaviour changes; that goes in the [feature guide](docs/FEATURE_GUIDE.md).

When the live counts drift from the snapshot above by more than ten, update the table and add a new "Last closure" date.
