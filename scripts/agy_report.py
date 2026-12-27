#!/usr/bin/env python3
"""Read `agy plugin validate --json` from stdin and fail on errors or unexpected warnings.

This repository is both a Gemini CLI extension and an Antigravity plugin. Antigravity ignores the files
that only Gemini CLI reads (GEMINI.md, commands/), as the Antigravity docs describe for multi-tool
repositories; those warnings are expected. Every other warning fails the build.
"""

from __future__ import annotations

import json
import sys

EXPECTED = {"GEMINI.md", "commands", "gemini-extension.json"}


def main() -> int:
    report = json.load(sys.stdin)
    bad = [
        f
        for f in report.get("findings", [])
        if f.get("severity") == "error" or (f.get("severity") == "warning" and f.get("file") not in EXPECTED)
    ]
    print(json.dumps(report.get("components", {}), sort_keys=True))
    for f in report.get("findings", []):
        print(f"{f.get('severity')}: {f.get('file')}: {f.get('message')}")
    if report.get("manifest") != ".antigravity-plugin/plugin.json":
        bad.append({"message": f"unexpected manifest {report.get('manifest')}"})
    components = report.get("components", {})
    if components.get("skills", 0) < 9 or components.get("mcpServers") != 1 or components.get("rules") != 1:
        bad.append({"message": f"unexpected components {components}"})
    if bad:
        print(f"{len(bad)} unexpected finding(s)", file=sys.stderr)
        return 1
    print("Antigravity validation passed (only expected multi-tool warnings).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
