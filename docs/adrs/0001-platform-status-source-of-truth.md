# ADR 0001 — Platform development plan is the cross-project source of truth

## Status

Accepted 2026-12-24. Updated 2026-12-25 to point at `DELIVERY_PLAN.md`. Updated 2026-12-26 to describe `PLATFORM_STATUS.md` as the live snapshot.

Revision v6 supersedes the delivery-plan location: `docs/DEVELOPMENT_PLAN.md` owns product scope, gaps, phases, decisions and acceptance. `docs/PHASE_TASKS.md` tracks implementation work and evidence.

## Context

Each project has its own `docs/DEVELOPMENT_PLAN.md`. The platform folder once held four higher-level documents (`PLATFORM_STATUS.md`, `docs/OWNER_HANDOFF.md`, `docs/PHASE_1_FINAL_STATE.md`, `docs/PROJECT_GAP_ANALYSIS.md`), each touching cross-project status with different scopes. The cross-project reader had to choose between them. None of the four was clearly canonical.

## Decision

The [platform development plan](../DEVELOPMENT_PLAN.md) is the single cross-project source of truth for scope, status, owners, release gates and decisions. The [task tracker](../PHASE_TASKS.md) records task progress and evidence. The plan points at the [feature guide](../FEATURE_GUIDE.md), the [glossary](../glossary.md), and the per-project plans. The root `DELIVERY_PLAN.md` remains a compatibility pointer.

`PLATFORM_STATUS.md` sits beside the delivery plan and holds the live snapshot. It shows the phase boundary, the test counts and the result of the latest test run. It leaves every decision and every blocker to the delivery plan.

The platform folder keeps no separate owner, history or gap file. Those sections live inside the platform development plan.

The five ADRs under `adrs/` are kept as separate files because the ADR format expects one decision per file with its own status, context, and consequences.

## Consequences

- Start at `README.md`, then the status snapshot, platform development plan, task tracker and relevant per-project plans.
- Update the platform plan for decisions and gates, the tracker for task evidence, and the owning project's plan for implementation changes. Update `PLATFORM_STATUS.md` when a boundary moves or counts change by more than ten.
- Preserve dated local milestones as historical evidence. Redirect obsolete gap and handoff links to the appropriate platform plan section.
