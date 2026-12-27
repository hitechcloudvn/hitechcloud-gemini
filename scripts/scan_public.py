#!/usr/bin/env python3
"""Fail if the repository contains things that must never be published.

Complements gitleaks (generic secrets) with HiTechCloud-specific rules: internal hosts, server IP
addresses, private address ranges and real-looking tokens. Placeholders such as `hbuat_...`, `sk-...` or
`<token>` are allowed. Denied server networks and host names are stored as SHA-256 digests so this file
does not itself publish them.
"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = [
    ("internal host", re.compile(r"[a-z0-9-]+-int\.hitechcloud\.vn", re.I)),
    ("private IPv4", re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")),
    ("HiTechCloud token", re.compile(r"\bhbuat_[A-Za-z0-9_-]{16,}")),
    ("API key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
IPV4 = re.compile(r"\b(\d{1,3}\.\d{1,3}\.\d{1,3})\.\d{1,3}\b")
HOST_LABEL = re.compile(r"\b([a-z0-9][a-z0-9-]*)\.hitechcloud\.vn\b", re.I)
WORD = re.compile(r"[a-z0-9][a-z0-9-]*[a-z0-9]", re.I)
# sha256 of denied /24 networks ("a.b.c") of HiTechCloud servers.
DENIED_NETWORKS = {
    "380618193d2957ba61e5ee4e2d8dd4a438fad43417bfc5916a6f27e5d47801a5",
    "815073339cb6680ac1b28afb2fa2261fed443c601451616da4368641e50475de",
    "84fc91757a24d845459ec63c446dbb96bf3766338876e625fdd3390a6ccafa2e",
}
# sha256 of host labels / words that name staff-only services.
DENIED_NAMES = {
    "17965effd947b45a252509fcaf2361e98cc8c0467d6859245b669cdaf36b7e12",
}
SKIP = {"scripts/scan_public.py"}


def sha(value: str) -> str:
    return hashlib.sha256(value.lower().encode()).hexdigest()


def tracked_files() -> list[Path]:
    try:
        cmd = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
        out = subprocess.run(cmd, cwd=ROOT, capture_output=True, check=True).stdout
        names = [n for n in out.decode().split("\0") if n]
    except (OSError, subprocess.CalledProcessError):
        names = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    return [ROOT / n for n in names if n not in SKIP]


def line_hits(line: str) -> list[str]:
    hits = [label for label, rule in RULES if rule.search(line)]
    if any(sha(m) in DENIED_NETWORKS for m in IPV4.findall(line)):
        hits.append("server IPv4")
    names = set(HOST_LABEL.findall(line)) | set(WORD.findall(line))
    if any(sha(n) in DENIED_NAMES for n in names):
        hits.append("staff-only service")
    return hits


def main() -> int:
    hits = 0
    for path in tracked_files():
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for label in line_hits(line):
                print(f"{path.relative_to(ROOT)}:{lineno}: {label}", file=sys.stderr)
                hits += 1
    if hits:
        print(f"{hits} forbidden item(s) found", file=sys.stderr)
        return 1
    print("Public content scan passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
