# ADR 0003 — Identity plan and schema parity is checked by script

## Status

Accepted 2026-12-24.

## Context

The Identity module publishes a `schema_snapshot.graphql` file. The Identity plan §8.1 (queries) and §8.2 (mutations) enumerate the operations by name. Without a check, the two can drift: a new query lands in code but not in the plan, or the plan lists an operation the schema never published.

A drift is a hidden regression. The Workbench and the Agent pin the snapshot they expect. The plan is what a reader sees first. A reader who relies on the plan alone misses operations the schema has; a reader who relies on the schema alone misses operations the plan describes.

## Decision

`website_management_platform/scripts/check_schema_drift.py` reads both the snapshot and the plan, extracts the operation names, and exits with code 0 if they match. Drift exits with code 1 and lists each missing or extra operation. A missing input exits with code 2.

CI runs the check whenever the snapshot or the plan changes. A failed check blocks the change.

The script resolves its default paths from its own location, so it works from any working directory. A reader who runs the script from the platform folder, the repository root or anywhere else gets the same result, without needing to change into a specific cwd.

The script parses the snapshot by regex on `type Query { ... }` and `type Mutations { ... }`. Each field name at two-space indent is captured, including scalar-shaped fields (no parens). The plan is parsed by extracting the first column of every markdown pipe-table row in the section that starts at `### 8.1 Queries` and ends at the next `###` heading, and similarly for `### 8.2 Mutations`. The first column must be a backtick-wrapped GraphQL identifier.

## Consequences

- The Identity plan and the schema snapshot match. Today: 9 queries and 25 mutations.
- Future schema changes that touch the plan require updating the plan in the same commit.
- A new contributor running the script for the first time sees exit 0 and the message "plan and snapshot match: N queries, M mutations".

## What this ADR does not say

The same drift check is not yet written for the Engine. The Engine publishes its own snapshot; a future ADR will cover the same check for it.
