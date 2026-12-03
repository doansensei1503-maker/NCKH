"""Static, read-only security scan of the workspace's executable content.

Does NOT execute any workspace file.  It only READS the .py sources and
reports which potentially risky constructs appear in them, so that a human
can decide what may be run on a machine that has been compromised.

This script itself is the only thing executed, and it touches nothing
outside the workspace.

Usage:  py.exe static_security_scan.py
"""
from __future__ import annotations

import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PATTERNS = {
    "process-exec": r"\b(subprocess|os\.system|os\.popen|popen)\b",
    "network": r"\b(requests|urllib|urlopen|socket|httpx|aiohttp|paramiko)\b",
    "dynamic-exec": r"\b(eval|exec|compile|__import__)\s*\(",
    "shell-true": r"shell\s*=\s*True",
    "download": r"(urlretrieve|urlopen|download_file|curl |wget )",
    "persistence": r"(winreg|RegSetValue|schtasks|Startup|HKLM|HKCU)",
    "crypto-mining": r"(stratum|xmrig|monero|pool\.|mining)",
    "powershell": r"(powershell|cmd\.exe|Invoke-Expression)",
    "obfuscation": r"(b64decode|marshal\.loads)",
    "file-delete": r"(shutil\.rmtree|os\.remove|os\.unlink)",
    "privilege": r"(IsUserAnAdmin|SeDebugPrivilege|AdjustTokenPrivileges)",
    "antivirus": r"(Add-MpPreference|Set-MpPreference|defender|exclusion)",
}


def main() -> None:
    os.chdir(BASE)
    rows: list[str] = []
    counts: dict[str, int] = {}

    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
        for f in sorted(files):
            if not f.endswith(".py"):
                continue
            p = os.path.join(root, f)
            text = open(p, encoding="utf-8", errors="replace").read()
            hits = []
            for name, pat in PATTERNS.items():
                for m in re.finditer(pat, text, re.IGNORECASE):
                    line = text.count("\n", 0, m.start()) + 1
                    hits.append(f"{name}@L{line}")
                    counts[name] = counts.get(name, 0) + 1
            rows.append(
                f"{p}  ({len(text.splitlines())} lines)  ->  "
                + (", ".join(sorted(set(hits))) if hits else "clean")
            )

    out = ["STATIC SECURITY SCAN OF WORKSPACE .py FILES (read-only)", "=" * 78, ""]
    out.extend(rows)
    out.append("")
    out.append("PATTERN TOTALS")
    out.append("-" * 78)
    for k in sorted(counts):
        out.append(f"  {k:<18} {counts[k]}")
    if not counts:
        out.append("  (none)")
    out.append("")
    out.append("NOTE: matches are INDICATORS, not verdicts.  A 'network' match")
    out.append("in the literature-search harness is expected and legitimate.")
    out.append("Each match must be read in context before any decision.")

    text = "\n".join(out)
    with open("_tools/static_security_scan.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text.encode("ascii", "replace").decode())


if __name__ == "__main__":
    main()
