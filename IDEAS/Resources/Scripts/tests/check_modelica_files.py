#!/usr/bin/env python3
"""Check the .mo files of IDEAS for errors that a Modelica tool would report.

The checks only read the text of the files, so they need no Modelica tool.

This script reports invalid escape sequences in strings and quoted identifiers.
In a string or a quoted identifier, a backslash must be followed by one of the
characters ' " ? \\ a b f n r t v (Modelica Language Specification 3.6, section 2.4.4
and Appendix A.1). For example, "C:\\Temp" and "<code>\\e25590c\\</code>" are
invalid; write the backslash itself as \\\\, e.g. "<code>\\\\e25590c\\\\</code>".
Some tools accept such strings, but OpenModelica reports a syntax error.

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_modelica_files.py
"""
import sys
from pathlib import Path

LIBRARY_DIR = Path(__file__).resolve().parents[3]
REPO_DIR = LIBRARY_DIR.parent

# Characters that may follow a backslash (S-ESCAPE in Appendix A.1 of the specification)
VALID_ESCAPES = set("'\"?\\abfnrtv")


def invalid_escapes(text):
    """Yield (line, column, escape sequence) for each invalid escape sequence in text.

    Comments are skipped. Strings ("...") and quoted identifiers ('...') are checked.
    """
    i, n = 0, len(text)
    line, line_start = 1, 0
    while i < n:
        c = text[i]
        if c == "\n":
            line, line_start = line + 1, i + 1
            i += 1
        elif text.startswith("//", i):
            end = text.find("\n", i)
            i = n if end < 0 else end
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = n if end < 0 else end + 2
            newline = text.rfind("\n", i, end)
            if newline >= 0:
                line, line_start = line + text.count("\n", i, end), newline + 1
            i = end
        elif c in "\"'":
            # String or quoted identifier: read up to the closing quote
            i += 1
            while i < n and text[i] != c:
                if text[i] == "\\":
                    following = text[i + 1] if i + 1 < n else ""
                    if following not in VALID_ESCAPES:
                        yield line, i - line_start + 1, "\\" + following
                    i += 1
                if i < n and text[i] == "\n":
                    line, line_start = line + 1, i + 1
                i += 1
            i += 1
        else:
            i += 1


def main():
    mo_files = sorted(LIBRARY_DIR.rglob("*.mo"))
    errors = []
    for mo in mo_files:
        text = mo.read_text(encoding="utf-8-sig", errors="replace")
        for line, column, escape in invalid_escapes(text):
            errors.append(f"{mo.relative_to(REPO_DIR).as_posix()}:{line}:{column}: {escape}")

    print(f"{len(mo_files)} .mo files.")
    if errors:
        print("\nERROR: these strings contain invalid escape sequences. "
              "Write a backslash as \\\\ (Modelica Language Specification 3.6, section 2.4.4):",
              file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("OK: no invalid escape sequences in strings.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
