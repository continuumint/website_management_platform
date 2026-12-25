"""Compare the Identity schema snapshot against sections 8.1 and 8.2 of the plan.

The plan's section 8.1 lists every query and section 8.2 lists every mutation. Their first
column is the operation name in backticks. The snapshot has `type Query { ... }` and
`type Mutations { ... }` blocks. Field names appear at two-space indent, with arguments
either as a parenthesised list (field(arg: Type)) or as a scalar shape (field: Type).

A mismatch is one operation that the snapshot has but the plan does not, or vice versa.
The script exits 0 if the two match, 1 if they differ, 2 if an input is missing or
malformed.

Usage: python scripts/check_schema_drift.py
Reads:
  - website_management_identity_engine/schema_snapshot.graphql
  - website_management_identity_engine/docs/DEVELOPMENT_PLAN.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def field_names(type_body: str) -> list[str]:
    """Return GraphQL field names declared at two-space indent in a type body.

    Each line starts with two spaces and a GraphQL identifier. The line may then hold a
    parenthesised argument list, a colon and a return type, or both. Names that are merely
    inline type references (e.g. `Platform` inside a longer signature line that did not
    start with two-space indent) are skipped.
    """
    names: list[str] = []
    for line in type_body.splitlines():
        match = re.match(r"^\s{2}([A-Za-z_]\w*)\b(.*)$", line)
        if not match:
            continue
        name = match.group(1)
        rest = match.group(2).lstrip()
        if rest.startswith("(") or rest.startswith(":"):
            names.append(name)
    return names


def find_type_body(text: str, type_name: str) -> str:
    pattern = rf"^\s*type\s+{re.escape(type_name)}\s*\{{(?P<body>.*?)\n\}}"
    match = re.search(pattern, text, re.DOTALL | re.MULTILINE)
    if not match:
        raise ValueError(f"Could not find `type {type_name} {{ ... }}` in snapshot")
    return match.group("body")


def extract_snapshot(text: str) -> tuple[list[str], list[str]]:
    queries = field_names(find_type_body(text, "Query"))
    mutations = field_names(find_type_body(text, "Mutations"))
    return queries, mutations


def find_section_body(text: str, heading: str) -> str:
    """Return the body of a section delimited by `^### ` headings, starting at `heading`."""
    pattern = re.compile(r"^### ", re.MULTILINE)
    starts = [m.start() for m in pattern.finditer(text)]
    heading_start = text.find(heading)
    if heading_start < 0:
        raise ValueError(f"Section heading not found: {heading}")
    heading_end = heading_start + len(heading)
    next_start_candidates = [s for s in starts if s > heading_end]
    section_end = next_start_candidates[0] if next_start_candidates else len(text)
    return text[heading_end:section_end]


def section_operation_names(plan_text: str, heading: str) -> list[str]:
    """Read a section and return backtick-wrapped operation names from its first column."""
    body = find_section_body(plan_text, heading)
    names: list[str] = []
    for row in body.splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if not cells:
            continue
        match = re.fullmatch(r"`([A-Za-z_]\w*)`", cells[0])
        if match:
            names.append(match.group(1))
    return names


def extract_plan(plan_text: str) -> tuple[list[str], list[str]]:
    queries = section_operation_names(plan_text, "### 8.1 Queries")
    mutations = section_operation_names(plan_text, "### 8.2 Mutations")
    return queries, mutations


def compare(snapshot_queries: list[str], snapshot_mutations: list[str],
            plan_queries: list[str], plan_mutations: list[str]) -> list[str]:
    diffs: list[str] = []
    diffs.extend(_diff("query", snapshot_queries, plan_queries))
    diffs.extend(_diff("mutation", snapshot_mutations, plan_mutations))
    return diffs


def _diff(kind: str, snapshot_list: list[str], plan_list: list[str]) -> list[str]:
    snapshot_set = set(snapshot_list)
    plan_set = set(plan_list)
    out: list[str] = []
    for name in sorted(snapshot_set - plan_set):
        out.append(f"{kind} only in snapshot, missing from plan: {name}")
    for name in sorted(plan_set - snapshot_set):
        out.append(f"{kind} only in plan, missing from snapshot: {name}")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare Identity snapshot against plan sections 8.1 and 8.2.")
    parser.add_argument("--snapshot", type=Path,
                        default=Path("website_management_identity_engine/schema_snapshot.graphql"))
    parser.add_argument("--plan", type=Path,
                        default=Path("website_management_identity_engine/docs/DEVELOPMENT_PLAN.md"))
    args = parser.parse_args()

    if not args.snapshot.exists():
        print(f"snapshot not found: {args.snapshot}", file=sys.stderr)
        return 2
    if not args.plan.exists():
        print(f"plan not found: {args.plan}", file=sys.stderr)
        return 2

    snapshot_text = args.snapshot.read_text(encoding="utf-8")
    plan_text = args.plan.read_text(encoding="utf-8")

    try:
        snapshot_queries, snapshot_mutations = extract_snapshot(snapshot_text)
    except ValueError as exc:
        print(f"snapshot malformed: {exc}", file=sys.stderr)
        return 2

    try:
        plan_queries, plan_mutations = extract_plan(plan_text)
    except ValueError as exc:
        print(f"plan malformed: {exc}", file=sys.stderr)
        return 2

    diffs = compare(snapshot_queries, snapshot_mutations, plan_queries, plan_mutations)
    if diffs:
        print("drift detected:")
        for line in diffs:
            print(f"  - {line}")
        return 1
    print(f"plan and snapshot match: {len(snapshot_queries)} queries, {len(snapshot_mutations)} mutations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
