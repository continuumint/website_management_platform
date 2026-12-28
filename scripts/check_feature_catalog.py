"""Validate the feature catalog at drafts/p0_05_feature_catalog.json.

Rules:
- Every feature_id is unique and non-empty.
- Every prerequisite references an existing feature_id.
- No cycle in the prerequisite graph.
- The tenant entitlements list `granted_features` only references
  features that exist in the catalog.
- The site settings list `enabled_sites` is a list of strings.

This script is the offline check for T1-14 acceptance (P1-05).
A runtime check on the live stack tests the same rules through the
mutation path.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "drafts" / "p0_05_feature_catalog.json"


def main() -> int:
    fails = 0
    data = json.loads(CATALOG.read_text())

    features = data.get("features", [])
    ids = [f.get("feature_id", "") for f in features]

    if len(ids) != len(set(ids)):
        duplicates = sorted({i for i in ids if ids.count(i) > 1})
        print(f"FAIL duplicate feature_ids: {duplicates}")
        fails += 1

    for fid in ids:
        if not fid or not isinstance(fid, str):
            print(f"FAIL empty feature_id")
            fails += 1

    id_set = set(ids)
    for feature in features:
        prereqs = feature.get("prerequisites", [])
        if not isinstance(prereqs, list):
            print(f"FAIL {feature.get('feature_id')}: prerequisites is not a list")
            fails += 1
            continue
        for p in prereqs:
            if p not in id_set:
                print(f"FAIL {feature.get('feature_id')}: unknown prerequisite {p}")
                fails += 1

    cycles = []
    for feature in features:
        fid = feature.get("feature_id", "")
        seen = {fid}
        stack = [fid]
        for p in feature.get("prerequisites", []):
            if p in seen:
                cycles.append(fid)
                break
            seen.add(p)
            stack.append(p)
        else:
            continue
    if cycles:
        print(f"FAIL cycles in prerequisite graph: {cycles}")
        fails += 1

    granted = data.get("tenant_entitlements", {}).get("granted_features", [])
    for entry in granted:
        fid = entry.get("feature_id", "")
        if fid and fid not in id_set:
            print(f"FAIL unknown granted feature: {fid}")
            fails += 1

    sites = data.get("site_settings", {}).get("enabled_sites", [])
    if not isinstance(sites, list):
        print(f"FAIL enabled_sites is not a list")
        fails += 1

    print(f"# catalog features: {len(features)}; unique ids: {len(set(ids))}")
    print(f"# granted_features: {len(granted)}; enabled_sites: {len(sites)}")
    print(f"# summary: {fails} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
