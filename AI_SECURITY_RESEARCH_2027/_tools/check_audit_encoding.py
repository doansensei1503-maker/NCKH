"""Validate the audit deliverables: UTF-8 decodability and no BOM.

READ-ONLY with respect to the workspace content; it only reads the audit files
and reports. It writes a report into _tools/.
"""
from __future__ import annotations

import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(BASE, "INDEPENDENT_RESEARCH_AUDIT")
OUT = os.path.join(BASE, "_tools", "audit_encoding_check.txt")


def main() -> None:
    lines = ["AUDIT DELIVERABLE ENCODING VALIDATION", "=" * 78, ""]
    bad = 0
    total_lines = 0
    for f in sorted(os.listdir(AUDIT)):
        p = os.path.join(AUDIT, f)
        if not os.path.isfile(p):
            continue
        raw = open(p, "rb").read()
        bom = raw.startswith(b"\xef\xbb\xbf")
        try:
            text = raw.decode("utf-8")
            ok = "utf-8 OK"
            if bom:
                ok += "  (WARNING: has BOM)"
                bad += 1
        except UnicodeDecodeError as e:
            ok = f"DECODE ERROR: {e}"
            bad += 1
            text = ""
        nl = text.count("\n")
        total_lines += nl
        repl = text.count("\ufffd")
        if repl:
            ok += f"  ({repl} replacement chars)"
            bad += 1
        lines.append(f"{f:<42} {nl:>5} lines  {ok}")

    lines.append("")
    lines.append(f"files with issues : {bad}")
    lines.append(f"total lines       : {total_lines}")
    lines.append("")
    lines.append("ALL FILES ARE UTF-8 WITHOUT BOM AND WITHOUT LOSSY REPLACEMENT")
    lines.append("CHARACTERS." if bad == 0 else "ISSUES FOUND - SEE ABOVE.")

    out = "\n".join(lines)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(out + "\n")
    print(out.encode("ascii", "replace").decode())


if __name__ == "__main__":
    main()
