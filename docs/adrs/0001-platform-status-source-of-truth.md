# ADR 0001 — `DELIVERY_PLAN.md` is the cross-project source of truth

## Status

Accepted 2026-12-24. Updated 2026-12-25 to point at `DELIVERY_PLAN.md`. Updated 2026-12-26 to describe `PLATFORM_STATUS.md` as the live snapshot.

## Context

Each project has its own `docs/DEVELOPMENT_PLAN.md`. The platform folder once held four higher-level documents (`PLATFORM_STATUS.md`, `docs/OWNER_HANDOFF.md`, `docs/PHASE_1_FINAL_STATE.md`, `docs/PROJECT_GAP_ANALYSIS.md`), each touching cross-project status with different scopes. The cross-project reader had to choose between them. None of the four was clearly canonical.

## Decision

`website_management_platform/DELIVERY_PLAN.md` is the single cross-project source of truth for delivery status, owners, evidence, and release gates. It sits next to this ADR inside the platform project. It points at the [feature guide](../FEATURE_GUIDE.md), the [glossary](../glossary.md), and the per-project plans. It names the phase boundary, the blockers, the owner decisions, the architecture decisions, and the acceptance evidence register.

`PLATFORM_STATUS.md` sits beside the delivery plan and holds the live snapshot. It shows the phase boundary, the test counts and the result of the latest test run. It leaves every decision and every blocker to the delivery plan.

The platform folder keeps no separate owner, history or gap file. Those sections live inside `DELIVERY_PLAN.md`.

The five ADRs under `adrs/` are kept as separate files because the ADR format expects one decision per file with its own status, context, and consequences.

## Consequences

- A new contributor starts at `README.md`, reads the live snapshot in `PLATFORM_STATUS.md`, then reads `DELIVERY_PLAN.md`, and then reads the per-project plans.
- When a delivery lands, update `DELIVERY_PLAN.md` and the relevant project's `docs/DEVELOPMENT_PLAN.md`. Update `PLATFORM_STATUS.md` when a phase boundary moves or the live counts change by more than ten. Update `DELIVERY_PLAN.md` when someone records a new owner decision or changes an acceptance gate.
- The phase 1 historical snapshot at `DELIVERY_PLAN.md#phase-1-identity-operations-closed-2026-12-15` does not change after the December 15 baseline.
- A link in any document that pointed at `OWNER_HANDOFF.md`, `PHASE_1_FINAL_STATE.md`, or `PROJECT_GAP_ANALYSIS.md` must lose that link or point at the equivalent section in `DELIVERY_PLAN.md`.
