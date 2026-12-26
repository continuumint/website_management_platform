# ADR 0005 — Per-screen capability guards are deferred to phase 2 (W-08)

## Status

Accepted 2026-12-24. The deferral has ended.

The Workbench plan lists W-08 as delivered, with `tests/features/capability-guards.test.tsx` as its test. That test passed 4 of 4 on the workstation on 2026-12-26.

## Context

The Workbench's plan lists eight work packages W-00 to W-07. Seven are wired. The eighth, W-08, is per-screen capability guards on routes and actions. The current Workbench handles capability inline: a server action reads the session again and calls `me` again to decide the caller's rights. A hidden form field never decides them. A caller without the right sees `AvailabilityNotice` with code `permission-denied`.

Inline capability works for the four `/admin` routes today. It does not scale:

- The four operator screens that read live Engine records each carry their own capability check. Adding a new screen means writing a new check.
- The feature reads do not know which capability a screen asks for. They return `pending` or `content` based on what the engine answered.
- The capability map from plan §2 roles to capabilities is not yet defined.

## Decision

W-08 is deferred. The current inline checks remain in place. The deferral does not block the pilot because the four `/admin` routes already cover the only routes a non-platform admin might otherwise reach.

W-08 lands when:

- The capability map is defined. The plan §2 table says `platform:super_admin` and `tenant_admin` map to specific capabilities. The map will be one place, editable by the Identity module.
- The Workbench feature reads know which capability a screen asks for. The reads return `pending` until the Workbench has a capability to ask for.
- The `/admin` routes and the operator screens share the same guard. The gate is one piece, not four.

## Consequences

- The Workbench's plan lists W-08 in the deferred table with the gap-closing test path `tests/features/capability-guards.test.tsx`.
- Until W-08 lands, the only proof of capability is the inline refusal on the four `/admin` routes and the `permission-denied` notice that the operator sees.
- A new operator screen that needs a capability guard before W-08 lands must carry its own inline check. The current pattern is server-side and live.

## What this ADR does not say

This ADR does not change the plan §2 role-to-capability map. The map is a separate decision when the data shape settles.
