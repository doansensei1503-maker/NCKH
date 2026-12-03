"""Read-only secret scanner for the workspace.

Scans file CONTENTS (not just names) for credential-shaped strings.
Does NOT execute any workspace research code. Writes one report into _tools/.

Usage: py.exe secret_scan.py
"""
from __future__ import annotations

import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "_tools", "secret_scan_report.txt")

# (label, regex) - deliberately specific to avoid noise.
PATTERNS = [
    ("aws-access-key", r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("github-token", r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    ("github-pat-fine", r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    ("slack-token", r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"),
    ("openai-key", r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b"),
    ("anthropic-key", r"\bsk-ant-[A-Za-z0-9_-]{20,}\b"),
    ("google-api-key", r"\bAIza[0-9A-Za-z_-]{35}\b"),
    ("azure-key", r"(?i)\bAZURE[A-Z0-9]{32}\b"),
    ("stripe-key", r"\b(?:sk|rk|pk)_(?:live|test)_[A-Za-z0-9]{16,}\b"),
    ("npm-token", r"\bnpm_[A-Za-z0-9]{36}\b"),
    ("huggingface", r"\bhf_[A-Za-z0-9]{34,}\b"),
    ("private-key-block", r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----"),
    ("pgp-private-block", r"-----BEGIN PGP PRIVATE KEY BLOCK-----"),
    ("generic-assign-secret", r"(?i)\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|password|passwd)\s*[:=]\s*[\"'][^\"'\s]{12,}[\"']"),
    ("bearer-literal", r"(?i)\bauthorization\s*[:=]\s*[\"']?bearer\s+[A-Za-z0-9._-]{20,}"),
    ("conn-string-pw", r"(?i)\b(?:postgres|mysql|mongodb|redis|amqp)://[^\s:@/]+:[^\s:@/]{6,}@"),
    ("ssh-key-name", r"(?i)\bid_(?:rsa|dsa|ecdsa|ed25519)\b"),
]

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".idea", ".vscode"}
TEXT_EXT = {
    ".py", ".md", ".txt", ".json", ".csv", ".bib", ".yml", ".yaml", ".toml",
    ".cfg", ".ini", ".sh", ".ps1", ".env", ".js", ".ts", ".html", ".xml", "",
}
MAX_BYTES = 4_000_000


def main() -> None:
    lines = ["SECRET CONTENT SCAN (read-only)", "=" * 78, ""]
    hits = []
    scanned = 0
    skipped_big = 0

    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, BASE)
            ext = os.path.splitext(f)[1].lower()
            if ext not in TEXT_EXT:
                continue
            try:
                if os.path.getsize(p) > MAX_BYTES:
                    skipped_big += 1
                    continue
                text = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            # Skip this scanner and its own report: both contain the very
            # credential-shaped patterns being searched for, which would
            # otherwise be reported as self-matches.
            if f in ("secret_scan.py", "secret_scan_report.txt"):
                continue
            scanned += 1
            for label, pat in PATTERNS:
                for m in re.finditer(pat, text):
                    ln = text.count("\n", 0, m.start()) + 1
                    snippet = m.group(0)
                    if len(snippet) > 90:
                        snippet = snippet[:90] + "..."
                    hits.append((rel, ln, label, snippet))

    lines.append(f"text files scanned : {scanned}")
    lines.append(f"files >4MB skipped : {skipped_big}")
    lines.append(f"matches            : {len(hits)}")
    lines.append("")
    if hits:
        lines.append("MATCHES")
        lines.append("-" * 78)
        for rel, ln, label, snip in hits:
            lines.append(f"{rel}:{ln}  [{label}]")
            lines.append(f"    {snip}")
        lines.append("")
        lines.append("*** REVIEW REQUIRED - DO NOT PUSH UNTIL RESOLVED ***")
    else:
        lines.append("NO CREDENTIAL-SHAPED STRINGS FOUND.")
        lines.append("")
        lines.append("Caveat: this is a pattern scan. It cannot prove absence of")
        lines.append("secrets, but nothing credential-shaped was detected.")

    out = "\n".join(lines)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(out + "\n")
    print(out.encode("ascii", "replace").decode())


if __name__ == "__main__":
    main()
