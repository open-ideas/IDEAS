#!/usr/bin/env python3
"""Check that every reference result belongs to a regression test.

A reference result in IDEAS/Resources/ReferenceResults/Dymola is created by a .mos file
in IDEAS/Resources/Scripts/Dymola that simulates a model (simulateModel) or exports it
as an FMU (translateModelFMU). Reference results for which no such .mos file exists are
never checked, for example because the model was renamed or removed. They should be
removed as well.

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_reference_results.py
"""
import re
import sys
from pathlib import Path

RESOURCES_DIR = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = RESOURCES_DIR / "Scripts" / "Dymola"
REFERENCES_DIR = RESOURCES_DIR / "ReferenceResults" / "Dymola"

# Model names in simulateModel("IDEAS.A.B", ...) and translateModelFMU("IDEAS.A.B", ...)
# or translateModelFMU(modelToOpen="IDEAS.A.B", ...). Modifiers after the name are ignored.
PATTERNS = [
    re.compile(r'simulateModel\s*\(\s*"\s*([A-Za-z0-9_.]+)'),
    re.compile(r'translateModelFMU\s*\(\s*(?:modelToOpen\s*=\s*)?"\s*([A-Za-z0-9_.]+)'),
]


def main():
    tested = set()
    for mos in SCRIPTS_DIR.rglob("*.mos"):
        text = mos.read_text(encoding="utf-8", errors="ignore")
        for pattern in PATTERNS:
            tested.update(name.replace(".", "_") for name in pattern.findall(text))

    references = sorted(p.stem for p in REFERENCES_DIR.glob("*.txt"))
    unused = [r for r in references if r not in tested]

    print(f"{len(references)} reference results, {len(unused)} without regression test.")
    if unused:
        print("\nERROR: no .mos file in IDEAS/Resources/Scripts/Dymola simulates the model of "
              "these reference results.\nRemove them, or add a .mos file for the model:", file=sys.stderr)
        for r in unused:
            print(f"  - IDEAS/Resources/ReferenceResults/Dymola/{r}.txt", file=sys.stderr)
        return 1
    print("OK: every reference result belongs to a regression test.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
