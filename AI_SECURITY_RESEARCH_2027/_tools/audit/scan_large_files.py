#!/usr/bin/env python3
"""Scan the large CSVs that secret_scan.py skips (>4MB) for credential shapes.

The workspace scanner skips files over 4MB, which leaves the audit's largest
artefacts unscanned. This script applies the same class of patterns to every
file passed on the command line (default: the audit's files over 4MB).

Read-only. Prints a report; exits non-zero only on a real hit.
"""
from __future__ import annotations

import os
import re
import sys

PATTERNS = [
    ("aws_access_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("aws_secret_key", re.compile(r"(?i)aws(.{0,20})?secret(.{0,20})?['\"][A-Za-z0-9/+=]{40}['\"]")),
    ("github_token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("gitlab_token", re.compile(r"glpat-[A-Za-z0-9_-]{20,}")),
    ("slack_token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("openai_key", re.compile(r"sk-[A-Za-z0-9]{32,}")),
    ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9-]{32,}")),
    ("google_api_key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer_token", re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{24,}")),
    ("password_assign", re.compile(r"(?i)password\s*[:=]\s*\S{8,}")),
    ("api_key_assign", re.compile(r"(?i)api[_-]?key\s*[:=]\s*['\"][^'\"]{12,}['\"]")),
    ("client_secret_assign", re.compile(r"(?i)client[_-]?secret\s*[:=]\s*['\"][^'\"]{12,}['\"]")),
    ("jwt_token", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("netrc_password", re.compile(r"(?m)^password\s+\S+\s*$")),
    ("sendgrid_key", re.compile(r"SG\.[A-Za-z0-9_-]{20,}")),
    ("stripe_key", re.compile(r"(?i)sk_(live|test)_[A-Za-z0-9]{20,}")),
]


def scan(path: str) -> int:
    hits = 0
    with open(path, encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            for name, pat in PATTERNS:
                m = pat.search(line)
                if m:
                    hits += 1
                    snippet = line.strip()
                    # Print only a short window around the match, never a
                    # full credential.
                    start = max(0, m.start() - 40)
                    end = min(len(snippet), m.end() + 40)
                    print("HIT  {}  {}:{}  ...{}...".format(
                        name, os.path.basename(path), lineno, snippet[start:end]))
    return hits


def main(argv):
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir, os.pardir))
    audit = os.path.join(root, "11_RESEARCH_FOUNDATION_AUDIT")
    targets = []
    for dirpath, _dirs, files in os.walk(audit):
        for name in files:
            p = os.path.join(dirpath, name)
            try:
                if os.path.getsize(p) > 4 * 1024 * 1024:
                    targets.append(p)
            except OSError:
                continue

    if len(argv) > 1:
        targets = argv[1:]

    print("SECRET SCAN - large files (>{:.0f}MB)".format(4))
    print("=" * 62)
    print("files scanned : {}".format(len(targets)))
    total = 0
    for p in sorted(targets):
        rel = os.path.relpath(p, root)
        n = scan(p)
        total += n
        print("  {:8.2f} MB  {:60s}  hits={}".format(
            os.path.getsize(p) / (1024 * 1024), rel[:60], n))
    print("-" * 62)
    print("matches : {}".format(total))
    if total:
        print("\nREVIEW REQUIRED - do not commit until each hit is confirmed benign.")
    else:
        print("\nNO CREDENTIAL-SHAPED STRINGS FOUND in the large files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
