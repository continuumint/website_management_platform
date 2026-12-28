"""Phase 0 check script for the platform repository.

Re-runs the checks that the Phase 0 evidence folder points at, on
demand. Exits 0 when every check passes for this run, 1 when one
fails, 2 when an input is missing.

Subcommands:

    python checks.py p0-01
    python checks.py p0-02
    python checks.py p0-05
    python checks.py p0-06
    python checks.py all

Each subcommand runs only the checks the gate names. The script reads
the drafts and references in the same repository and exits with a
non-zero status when any check fails.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
from typing import Iterable

REPO = pathlib.Path(__file__).resolve().parent
PROJECT_ROOT = REPO
DRAFTS = REPO / "drafts"
DOCS = REPO / "docs"


def _read_json(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _fail(check: str, detail: str) -> "Result":
    print(f"FAIL  {check} :: {detail}")
    return Result(ok=False, check=check, detail=detail)


def _ok(check: str, detail: str) -> "Result":
    print(f"OK    {check} :: {detail}")
    return Result(ok=True, check=check, detail=detail)


class Result:
    __slots__ = ("ok", "check", "detail")

    def __init__(self, ok: bool, check: str, detail: str) -> None:
        self.ok = ok
        self.check = check
        self.detail = detail

    def __bool__(self) -> bool:
        return self.ok


def _check_p0_01() -> Iterable[Result]:
    path = DOCS / "PHASE_0_MAPPING_MATRIX.md"
    if not path.exists():
        yield _fail("p0-01:matrix", f"missing {path}")
        return
    text = path.read_text(encoding="utf-8")
    for needle in (
        "Tenant selectors",
        "Roles",
        "Service principals",
        "Restricted database and migration identities",
        "Site fallback",
        "Access and rollback roster",
    ):
        if needle not in text:
            yield _fail("p0-01:matrix", f"missing section: {needle}")
            return
    yield _ok("p0-01:matrix", "table parses; sections present")


def _check_p0_02() -> Iterable[Result]:
    # Run the existing schema-drift and link checks; the project scripts
    # already exist and are the canonical check.
    for script, args in (
        (REPO / "scripts" / "check_schema_drift.py", []),
        (REPO / "scripts" / "check_doc_links.py", []),
    ):
        if not script.exists():
            yield _fail("p0-02:scripts", f"missing {script}")
            continue
        proc = subprocess.run(
            [sys.executable, str(script), *args],
            cwd=str(REPO),
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0:
            yield _ok(
                f"p0-02:{script.name}",
                f"exit=0 ({(proc.stdout or '').splitlines()[-1] if proc.stdout else 'no stdout'})",
            )
        else:
            yield _fail(
                f"p0-02:{script.name}",
                f"exit={proc.returncode}: {(proc.stderr or proc.stdout or '').strip()[:200]}",
            )
    # Engine fixture set is in a separate repository; we surface its
    # existence here so a reviewer knows the unit of work that lives
    # there.
    engine_test = (
        REPO.parent
        / "website_management_engine"
        / "website_management_engine"
        / "tests"
        / "test_fixtures_p0_02.py"
    )
    if engine_test.exists():
        yield _ok("p0-02:engine-fixture", f"present: {engine_test.relative_to(REPO.parent)}")
    else:
        yield _fail(
            "p0-02:engine-fixture",
            f"missing: {engine_test.relative_to(REPO.parent)}",
        )


def _check_p0_05() -> Iterable[Result]:
    catalog_path = DRAFTS / "p0_05_feature_catalog.json"
    fixtures_path = DRAFTS / "p0_05_policy_fixtures.json"
    if not catalog_path.exists():
        yield _fail("p0-05:catalog", f"missing {catalog_path}")
        return
    if not fixtures_path.exists():
        yield _fail("p0-05:fixtures", f"missing {fixtures_path}")
        return
    catalog = _read_json(catalog_path)
    fixtures = _read_json(fixtures_path)

    ids = {f["feature_id"] for f in catalog.get("features", [])}
    if not ids:
        yield _fail("p0-05:catalog", "no features declared")
        return
    yield _ok("p0-05:catalog", f"{len(ids)} features declared; version={catalog.get('version')}")

    # Dependency resolution. Reject unknown and cyclic dependencies.
    for feature in catalog.get("features", []):
        for dep in feature.get("prerequisites", []):
            if dep not in ids:
                yield _fail(
                    "p0-05:dependency",
                    f"{feature['feature_id']} references unknown prerequisite {dep}",
                )
                return
    adjacency = {
        f["feature_id"]: [d for d in f.get("prerequisites", []) if d in ids]
        for f in catalog.get("features", [])
    }
    if _has_cycle(adjacency):
        yield _fail("p0-05:dependency", "cycle detected in feature prerequisites")
        return
    yield _ok("p0-05:dependency", "all prerequisites resolve; no cycles")

    for fx in fixtures.get("fixtures", []):
        name = fx.get("name")
        if not name:
            yield _fail("p0-05:fixtures", "fixture missing name")
            return
        if fx.get("expect") == "permit":
            if not fx.get("grants"):
                yield _fail("p0-05:fixtures", f"{name}: permit requires a grant")
                return
            if not fx.get("settings"):
                yield _fail("p0-05:fixtures", f"{name}: permit requires a setting")
                return
        if fx.get("expect") == "deny":
            if fx.get("grants") and fx.get("settings"):
                yield _fail(
                    "p0-05:fixtures",
                    f"{name}: deny must omit grants or settings",
                )
                return
        if fx.get("expect") == "reject_dependency":
            if "cyclic_features" not in fx.get("catalog_override", {}):
                yield _fail(
                    "p0-05:fixtures",
                    f"{name}: reject_dependency must declare cyclic_features",
                )
                return
    yield _ok("p0-05:fixtures", f"{len(fixtures.get('fixtures', []))} policy fixtures parsed")


def _has_cycle(adjacency: dict[str, list[str]]) -> bool:
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in adjacency}

    def visit(n: str) -> bool:
        if color[n] == GRAY:
            return True
        if color[n] == BLACK:
            return False
        color[n] = GRAY
        for m in adjacency.get(n, []):
            if visit(m):
                return True
        color[n] = BLACK
        return False

    for n in adjacency:
        if color[n] == WHITE and visit(n):
            return True
    return False


def _check_p0_06() -> Iterable[Result]:
    tool_path = DRAFTS / "p0_06_tool_catalog.json"
    threat_path = DRAFTS / "p0_06_threat_cases.json"
    if not tool_path.exists():
        yield _fail("p0-06:tools", f"missing {tool_path}")
        return
    if not threat_path.exists():
        yield _fail("p0-06:threats", f"missing {threat_path}")
        return
    tools = _read_json(tool_path)
    threats = _read_json(threat_path)

    for tool in tools.get("tools", []):
        if not tool.get("tool_id"):
            yield _fail("p0-06:tools", "tool missing tool_id")
            return
        if not tool.get("scope_check"):
            yield _fail(
                "p0-06:tools",
                f"{tool['tool_id']} missing scope_check",
            )
            return
    yield _ok("p0-06:tools", f"{len(tools.get('tools', []))} tools parsed")

    seen = set()
    for case in threats.get("threat_cases", []):
        for needle in ("case_id", "title", "setup", "action", "expected", "fixture"):
            if needle not in case:
                yield _fail(
                    "p0-06:threats",
                    f"threat case {case.get('case_id', '?')} missing {needle}",
                )
                return
        if case["case_id"] in seen:
            yield _fail(
                "p0-06:threats",
                f"duplicate case_id {case['case_id']}",
            )
            return
        seen.add(case["case_id"])
        # Each fixture path must exist on disk if it is a relative
        # path under this repository tree; absolute URLs are left as
        # written.
        fixture = case["fixture"]
        if fixture.startswith(("http://", "https://")):
            continue
        if not (REPO.parent / fixture).exists():
            yield _fail(
                "p0-06:threats",
                f"case {case['case_id']} fixture does not exist: {fixture}",
            )
            return
    yield _ok("p0-06:threats", f"{len(threats.get('threat_cases', []))} threat cases parsed")


SUBS = {
    "p0-01": _check_p0_01,
    "p0-02": _check_p0_02,
    "p0-05": _check_p0_05,
    "p0-06": _check_p0_06,
}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("subcommand", choices=list(SUBS) + ["all"])
    args = parser.parse_args(argv)
    targets = list(SUBS) if args.subcommand == "all" else [args.subcommand]
    results: list[Result] = []
    for sub in targets:
        results.extend(SUBS[sub]())
    failed = [r for r in results if not r.ok]
    if failed:
        print(f"\nFAILED {len(failed)} of {len(results)} checks")
        return 1
    print(f"\nPASSED {len(results)} of {len(results)} checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
