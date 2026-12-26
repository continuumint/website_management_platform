#!/usr/bin/env python3
"""Fail when a relative link in a Markdown file leaves the repository or
does not resolve. Sibling projects are separate repositories, so a link
into one is a full GitHub URL.

Exit codes: 0 when every relative link and anchor resolves inside the
repository, 1 when one does not.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
FENCED = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
HTML_ANCHOR = re.compile(r"<a\s+(?:name|id)=\"([^\"]+)\"")
EXTERNAL = ("http://", "https://", "mailto:")


def slug(heading: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", heading)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def anchors_of(path: Path) -> set[str]:
    found = {match for line in path.read_text(encoding="utf-8").splitlines() for match in HTML_ANCHOR.findall(line)}
    seen: dict[str, int] = {}
    for line in FENCED.sub("", path.read_text(encoding="utf-8")).splitlines():
        match = HEADING.match(line)
        if match is None:
            continue
        base = slug(match.group(1))
        count = seen.get(base, 0)
        seen[base] = count + 1
        found.add(base if count == 0 else f"{base}-{count}")
    return found


def links_of(path: Path) -> list[tuple[int, str]]:
    prose = INLINE_CODE.sub("", FENCED.sub("", path.read_text(encoding="utf-8")))
    return [(prose.count("\n", 0, match.start()) + 1, match.group(1)) for match in LINK.finditer(prose)]


def main() -> int:
    checked = 0
    broken: list[str] = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        for line, target in links_of(path):
            if target.startswith(EXTERNAL):
                continue
            checked += 1
            location, _, fragment = unquote(target).partition("#")
            resolved = (path.parent / location).resolve() if location else path
            if not resolved.is_relative_to(ROOT):
                broken.append(f"{path.relative_to(ROOT)}:{line}: {target} (leaves the repository)")
            elif not resolved.exists():
                broken.append(f"{path.relative_to(ROOT)}:{line}: {target} (file not found)")
            elif fragment and resolved.suffix == ".md" and fragment not in anchors_of(resolved):
                broken.append(f"{path.relative_to(ROOT)}:{line}: {target} (anchor not found)")
    for line in broken:
        print(line)
    print(f"{checked - len(broken)} of {checked} relative links resolve")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
