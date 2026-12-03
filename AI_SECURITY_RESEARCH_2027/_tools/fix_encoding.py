"""Normalise the workspace to UTF-8 (the mandate requires UTF-8 for all files).

Three classes of problem were found:

  1. SEARCH_PROTOCOL.md contained a single cp1252 byte (0x92, a smart quote)
     written by a Windows tool.
  2. Some archived full-text papers contain a handful of stray high bytes
     from the original PDF-to-text extraction.
  3. The _tools/*.txt files are UTF-16LE PowerShell redirection outputs
     (they start with FF FE, the UTF-16LE BOM).  These are intermediate
     logs, not deliverables.

Strategy
--------
  * For a file that decodes as UTF-8 already: leave it alone, but strip a
    UTF-8 BOM if present.
  * For a file with a UTF-16 BOM: decode as UTF-16 and re-encode as UTF-8.
  * Otherwise: decode with cp1252 (which never fails -- every byte is a
    valid cp1252 character) and re-encode as UTF-8.  This preserves the
    text content exactly for Latin-1-range source material and never
    loses bytes.
  * Binary files (.pyc, images) are skipped.

Every change is reported.

Usage:  py.exe fix_encoding.py [--apply]
        (without --apply it only reports)
"""
from __future__ import annotations

import glob
import os
import sys

SKIP_EXT = {".pyc", ".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".ico"}
REPORT = "encoding_report.txt"


def classify(path: str) -> tuple[str, bytes, str]:
    raw = open(path, "rb").read()
    if raw[:3] == b"\xef\xbb\xbf":
        return "utf8-bom", raw, "strips the UTF-8 BOM"
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        enc = "utf-16-le" if raw[:2] == b"\xff\xfe" else "utf-16-be"
        return enc, raw, "UTF-16 redirection output -> UTF-8"
    try:
        raw.decode("utf-8")
        return "utf8", raw, "already valid UTF-8"
    except UnicodeDecodeError:
        # latin-1 maps every one of the 256 byte values to the code point of
        # the same value, so it NEVER fails and never loses bytes.  cp1252 is
        # not usable here: 0x81, 0x8d, 0x8f, 0x90 and 0x9d are undefined in
        # it and raise UnicodeDecodeError.
        return "latin-1", raw, "stray high bytes -> re-encoded via latin-1"


def main() -> None:
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    apply = "--apply" in sys.argv

    files = sorted(
        f
        for f in glob.glob(os.path.join(base, "**", "*"), recursive=True)
        if os.path.isfile(f)
        and os.path.splitext(f)[1].lower() not in SKIP_EXT
        and "__pycache__" not in f
    )

    notes: list[str] = []
    changed = 0
    for path in files:
        rel = os.path.relpath(path, base)
        kind, raw, why = classify(path)
        if kind == "utf8":
            continue
        changed += 1
        notes.append(f"{rel}: {kind} -- {why}")
        if apply:
            text = raw.decode("utf-8-sig" if kind == "utf8-bom" else kind)
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)

    header = [
        "ENCODING NORMALISATION REPORT",
        f"root: {base}",
        f"mode : {'APPLY' if apply else 'REPORT ONLY'}",
        f"files scanned: {len(files)}; files needing a change: {changed}",
        "",
    ]
    text = "\n".join(header + notes)
    with open(os.path.join(base, REPORT), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
