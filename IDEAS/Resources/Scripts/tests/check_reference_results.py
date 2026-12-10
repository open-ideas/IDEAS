#!/usr/bin/env python3
"""Check that regression tests and reference results match one to one.

BuildingsPy names the reference result of a regression test after the path of its
.mos file, not after the simulated model. For example, the .mos file
    IDEAS/Resources/Scripts/Dymola/Buildings/Components/Examples/AirflowOptions.mos
has the reference result
    IDEAS/Resources/ReferenceResults/Dymola/IDEAS_Buildings_Components_Examples_AirflowOptions.txt

This script reports
- reference results without .mos file, which are never checked (e.g. because the
  test was renamed or removed) and should be removed, and
- .mos files without reference result, for which the reference result should be
  generated and committed.

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_reference_results.py
"""
import sys
from pathlib import Path

RESOURCES_DIR = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = RESOURCES_DIR / "Scripts" / "Dymola"
REFERENCES_DIR = RESOURCES_DIR / "ReferenceResults" / "Dymola"


def reference_name(mos):
    """Return the name of the reference result of a .mos file, as used by BuildingsPy."""
    return "IDEAS_" + mos.relative_to(SCRIPTS_DIR).with_suffix("").as_posix().replace("/", "_")


def main():
    tests = {reference_name(m): m for m in SCRIPTS_DIR.rglob("*.mos")}
    references = {p.stem for p in REFERENCES_DIR.glob("*.txt")}
    unused = sorted(references - set(tests))
    missing = sorted(set(tests) - references)

    print(f"{len(tests)} regression tests, {len(references)} reference results.")
    if unused:
        print("\nERROR: these reference results have no .mos file in IDEAS/Resources/Scripts/Dymola. "
              "Remove them, or add the .mos file:", file=sys.stderr)
        for r in unused:
            print(f"  - IDEAS/Resources/ReferenceResults/Dymola/{r}.txt", file=sys.stderr)
    if missing:
        print("\nERROR: these regression tests have no reference result. "
              "Generate it by running the tests locally and commit it:", file=sys.stderr)
        for r in missing:
            print(f"  - {tests[r].relative_to(RESOURCES_DIR.parents[1]).as_posix()}", file=sys.stderr)
    if unused or missing:
        return 1
    print("OK: every regression test has exactly one reference result.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
