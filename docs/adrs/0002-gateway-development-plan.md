# ADR 0002 — Gateway has its own `docs/DEVELOPMENT_PLAN.md`

## Status

Accepted 2026-12-24.

## Context

The docker gateway started as an operations document. Its `README.md` carried the runbook (first start, deploy, OMP sidecar, recovery) and a short development plan reference. The plan lived inside the README. The four code projects each had a dedicated `docs/DEVELOPMENT_PLAN.md`.

Reading the gateway through the same lens as the other projects required hunting inside a long runbook. A new contributor had no single file that named the gateway's packages, the tests, and the evidence per package.

## Decision

The docker gateway gets its own `docs/DEVELOPMENT_PLAN.md` next to `README.md`. The README keeps the runbook and points at the plan. The plan mirrors the structure of the four code projects: status, decisions, layout, packages, verification, operations, gaps.

The gateway's own plan keeps the gateway-specific facts: which compose services it owns, which addon routes the Identity and Engine modules register, what the Identity bridge does at the auth boundary, and what the OMP sidecar brings.

## Consequences

- The docker gateway's plan is on disk alongside the four code-project plans. The [platform plan](../DEVELOPMENT_PLAN.md) links to all five.
- The README's "development plan reference section" becomes a one-line pointer to `docs/DEVELOPMENT_PLAN.md`.
- Any code change that touches the gateway's plan goes in `docker-website-management-gateway/docs/DEVELOPMENT_PLAN.md` and not the README.

## What this ADR does not say

The gateway is a deployment wrapper. It does not own a business domain. The four code projects' plans keep their authority on the operations of their own code.
