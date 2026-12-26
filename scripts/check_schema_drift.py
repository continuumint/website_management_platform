"""Compare the Identity schema snapshot against sections 8.1 and 8.2 of the plan.

The script resolves its default paths from its own location, so it works
when run from any working directory. Pass --snapshot and --plan to override.

Exit codes:
    0  plan and snapshot match
    1  drift detected
    2  input file missing or malformed

Usage:
    python scripts/check_schema_drift.py
    python scripts/check_schema_drift.py --snapshot path/to/snapshot.graphql
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
# The script lives at website_management_platform/scripts/, two folders
# below the repository root.
REPO_ROOT = SCRIPT_DIR.parents[1]
DEFAULT_SNAPSHOT = (
    REPO_ROOT / "website_management_identity_engine" / "schema_snapshot.graphql"
)
DEFAULT_PLAN = (
    REPO_ROOT / "website_management_identity_engine" / "docs" / "DEVELOPMENT_PLAN.md"
)


DOCSTRING_MARK = chr(34) * 3


def field_names(type_body: str) -> list[str]:
    """Return GraphQL field names declared at two-space indent in a type body.

    Captures both scalar-shaped fields (no parens) and function-shaped
    fields (with parens). Skips lines inside docstrings, which are
    description text and not declarations.
    """
    names: list[str] = []
    in_docstring = False
    for line in type_body.splitlines():
        marker_count = line.count(DOCSTRING_MARK)
        if marker_count > 0:
            if marker_count >= 2:
                # Open and close on the same line; state is unchanged.
                continue
            in_docstring = not in_docstring
            continue
        if in_docstring:
            continue
        match = re.match(r"^\s{2}([A-Za-z_][A-Za-z0-9_]*)", line)
        if match:
            names.append(match.group(1))
    return names


def find_type_body(text: str, type_name: str) -> str:
    pattern = rf"^\s*type\s+{re.escape(type_name)}\s*\{{(?P<body>.*?)\n\}}"
    match = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    if not match:
        raise ValueError(f"type {type_name!r} not found in snapshot")
    return match.group("body")


def extract_snapshot(text: str) -> tuple[list[str], list[str]]:
    queries = field_names(find_type_body(text, "Query"))
    mutations = field_names(find_type_body(text, "Mutations"))
    return queries, mutations


def find_section_body(text: str, heading: str) -> str:
    """Return the body of a section that begins with `heading`.

    heading is the full section line including its leading triple-hash and
    space, e.g. "### 8.1 Queries". The body runs from the end of that line
    until the next line beginning with "### ", or the end of the file.
    """
    heading_start = text.find(heading)
    if heading_start < 0:
        raise ValueError(f"heading {heading!r} not found in plan")
    heading_end = heading_start + len(heading)
    starts = [m.start() for m in re.finditer(r"^### ", text, re.MULTILINE)]
    next_starts = [s for s in starts if s > heading_end]
    section_end = next_starts[0] if next_starts else len(text)
    return text[heading_end:section_end]


def section_operation_names(plan_text: str, heading: str) -> list[str]:
    """Read a section and return backtick-wrapped operation names from its first column.

    The plan's section 8.1 and 8.2 are markdown tables. Each row begins
    with a pipe followed by a backtick-wrapped identifier in the first cell.
    """
    section = find_section_body(plan_text, heading)
    names: list[str] = []
    for line in section.splitlines():
        match = re.match(r"^\s*\|\s*`([A-Za-z_][A-Za-z0-9_]*)`\s*\|", line)
        if match:
            names.append(match.group(1))
    return names


def extract_plan(plan_text: str) -> tuple[list[str], list[str]]:
    queries = section_operation_names(plan_text, "### 8.1 Queries")
    mutations = section_operation_names(plan_text, "### 8.2 Mutations")
    return queries, mutations


def _diff(kind: str, snapshot_list: list[str], plan_list: list[str]) -> list[str]:
    snapshot_set = set(snapshot_list)
    plan_set = set(plan_list)
    out: list[str] = []
    for name in sorted(snapshot_set - plan_set):
        out.append(f"{kind} only in snapshot, missing from plan: {name}")
    for name in sorted(plan_set - snapshot_set):
        out.append(f"{kind} only in plan, missing from snapshot: {name}")
    return out


def compare(
    snapshot_queries: list[str],
    snapshot_mutations: list[str],
    plan_queries: list[str],
    plan_mutations: list[str],
) -> list[str]:
    diffs: list[str] = []
    diffs.extend(_diff("query", snapshot_queries, plan_queries))
    diffs.extend(_diff("mutation", snapshot_mutations, plan_mutations))
    return diffs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare Identity snapshot against plan sections 8.1 and 8.2."
    )
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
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
    print(
        f"plan and snapshot match: {len(snapshot_queries)} queries, "
        f"{len(snapshot_mutations)} mutations"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
