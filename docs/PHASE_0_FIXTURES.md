# Phase 0 fixture set

Phase 0 requires four fixture cases per gate P0-02, with defined
results: **valid**, **denied**, **duplicate**, **conflicting**, and
**pending**. This document names each case, the inputs, the expected
result, and the check that exercises it.

## Fixture cases

### Case 1 — valid handoff

A prepared handoff with a confirmed payload, an active Marketing
intake, and a fresh submission key. The Engine moves the handoff from
`Prepared` to `Submitting` and on to `Received` with the receipt
reference returned by Marketing.

| Field | Value |
|---|---|
| Site | `site_001` |
| Session | `assistant_session_fixture_1` |
| Submission key | `e03-submission-key` |
| Consent policy version | `consent-policy-v1` |
| Confirmed payload | `{ "name": "Lead", "email": "lead@example.com" }` |
| Marketing intake response | success, receipt `mkt-receipt-1` |
| Expected outcome | `Received` with `remote_receipt_reference = "mkt-receipt-1"` |

### Case 2 — denied handoff

A prepared handoff where the Marketing intake is not certified. The
Engine refuses the `Received` write with `MARKETING_UNCERTIFIED` and
the handoff stays `Submitting`. The Agent reports the failure.

| Field | Value |
|---|---|
| Site | `site_001` |
| Session | `assistant_session_fixture_2` |
| Submission key | `e03-submission-key-denied` |
| Consent policy version | `consent-policy-v1` |
| Confirmed payload | `{ "name": "Lead", "email": "lead@example.com" }` |
| Marketing intake response | error `MARKETING_UNCERTIFIED` |
| Expected outcome | `Submitting`, Agent reports `EngineWriteFailed { write: "received", .. }` |

### Case 3 — duplicate handoff

The same submission key is replayed. The Engine treats the replay as
an idempotent success and returns the original receipt.

| Field | Value |
|---|---|
| Site | `site_001` |
| Session | `assistant_session_fixture_3` |
| Submission key | `e03-submission-key` (repeat of Case 1) |
| Expected outcome | `Received` with the original `remote_receipt_reference = "mkt-receipt-1"` |

### Case 4 — conflicting handoff

A handoff with the same submission key but a different confirmed
payload. The Engine refuses the second prepare as a conflict.

| Field | Value |
|---|---|
| Site | `site_001` |
| Session | `assistant_session_fixture_4` |
| Submission key | `e03-submission-key` (repeat of Case 1) |
| Confirmed payload | `{ "name": "Different Lead", "email": "different@example.com" }` |
| Expected outcome | Engine rejects with `CONFLICT` |

### Case 5 — pending handoff

The Marketing intake accepts but the receipt lookup is inconclusive.
The Engine moves the handoff from `Submitting` to
`PendingReconciliation`. The Agent reports a pending error and the
sweep later resolves the row.

| Field | Value |
|---|---|
| Site | `site_001` |
| Session | `assistant_session_fixture_5` |
| Submission key | `e03-submission-key-pending` |
| Marketing intake response | success, but the receipt lookup returns `Unknown` |
| Expected outcome | `PendingReconciliation`; Agent reports `EngineWriteFailed { write: "pending_reconciliation", .. }`; sweep recovers the row |

## Fixtures as code

The five cases live as five named functions in
`website_management_engine/website_management_engine/tests/test_fixtures_p0_02.py`.
Each function exercises one case with the SQLite fixture and the
existing test harness. The check is `pytest -k p0_02` from the engine
repository root.

The fixture file lives in the engine repo because the lead handoff
state machine lives there. The platform repo holds this document and
the version reference.

## Result table

The five cases produce a one-line result each. See
`docs/phase-0/PHASE_0_FIXTURE_OUTCOMES.md` for the recorded results
on the local stack.
