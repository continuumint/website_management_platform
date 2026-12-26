# ADR 0001 — `PLATFORM_STATUS.md` is the cross-project source of truth

## Status

Accepted 2026-12-24.

## Context

Each project has its own `docs/DEVELOPMENT_PLAN.md`. The monorepo had four higher-level documents (`DEVELOPMENT_PLAN.md`, `OWNER_HANDOFF.md`, `PHASE_1_FINAL_STATE.md`, `PROJECT_GAP_ANALYSIS.md`), each touching cross-project status with different scopes. Two of them (`OWNER_HANDOFF.md` and `PHASE_1_FINAL_STATE.md`) covered partial states of the same idea. The cross-project reader had to choose between them.

## Decision

`PLATFORM_STATUS.md` is the single cross-project source of truth. It lives at `website_management_platform/PLATFORM_STATUS.md` next to this ADR, inside the platform project. It points at the [delivery plan](DEVELOPMENT_PLAN.md), the [feature guide](FEATURE_GUIDE.md) and the per-project plans. It names the phase boundary and the live counts without restating the work.

The other four cross-project documents keep their purpose:

- `DEVELOPMENT_PLAN.md` (platform) — delivery plan, blockers, owner decisions, evidence register, operations runbook
- `OWNER_HANDOFF.md` (monorepo root) — who owns what was just landed, current state per project, browser proof, what the stack proves
- `PHASE_1_FINAL_STATE.md` (monorepo root) — historical snapshot of the December 15 phase-1 closure
- `PROJECT_GAP_ANALYSIS.md` (monorepo root) — gap analysis as a working record; updated when the delivery plan changes

`OWNER_HANDOFF.md` and `PHASE_1_FINAL_STATE.md` carry a pointer to `PLATFORM_STATUS.md` at the top so a reader who finds one first learns where the live status lives.

## Consequences

- A new contributor starts at `website_management_platform/README.md`, then `website_management_platform/PLATFORM_STATUS.md`, then the [delivery plan](DEVELOPMENT_PLAN.md), then the per-project plans.
- When a delivery lands, update the [delivery plan](DEVELOPMENT_PLAN.md) and the per-project plan. Update `OWNER_HANDOFF.md` only if owner names change. Update `PROJECT_GAP_ANALYSIS.md` only if the gap list changes. Update `PLATFORM_STATUS.md` only if a phase boundary moves.
- `PHASE_1_FINAL_STATE.md` does not change after the December 15 baseline.
