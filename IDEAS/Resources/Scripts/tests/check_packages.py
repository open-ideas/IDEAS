#!/usr/bin/env python3
"""Check that the packages in packages.toml cover all regression tests exactly once.

Every regression test (.mos file in IDEAS/Resources/Scripts/Dymola) must belong to
exactly one package in the `test` or `exclude` list of packages.toml, and every
package in these lists must contain at least one regression test.

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_packages.py

With --github-output, the lists of tested and excluded packages are also written
as JSON to the file in $GITHUB_OUTPUT, to be used as matrix in GitHub Actions.

Requires Python 3.11 or later (for tomllib).
"""
import argparse
import json
import os
import sys
import tomllib
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = TESTS_DIR.parent / "Dymola"
CONFIG = TESTS_DIR / "packages.toml"


def package_dir(package):
    """Return the directory with the .mos files of a package, e.g. IDEAS.Fluid.Taps -> Fluid/Taps."""
    parts = package.split(".")
    if parts[0] != "IDEAS" or len(parts) < 2:
        raise ValueError(f"Package name must start with 'IDEAS.': {package}")
    return "/".join(parts[1:])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--github-output", action="store_true",
                        help="write the package lists to $GITHUB_OUTPUT")
    args = parser.parse_args()

    with open(CONFIG, "rb") as f:
        config = tomllib.load(f)
    tested = config.get("test", [])
    excluded = config.get("exclude", {})

    errors = []
    for p in sorted(set(tested) & set(excluded)):
        errors.append(f"Package is both tested and excluded: {p}")
    for p in sorted({p for p in tested if tested.count(p) > 1}):
        errors.append(f"Package is listed more than once: {p}")

    entries = {p: package_dir(p) for p in list(tested) + list(excluded)}
    mos_files = sorted(p.relative_to(SCRIPTS_DIR).as_posix() for p in SCRIPTS_DIR.rglob("*.mos"))

    uncovered = []
    overlaps = {}
    covered_by = {p: 0 for p in entries}
    for mos in mos_files:
        matches = [p for p, d in entries.items() if mos.startswith(d + "/")]
        if not matches:
            uncovered.append(mos)
        elif len(matches) > 1:
            key = ", ".join(sorted(matches))
            overlaps[key] = overlaps.get(key, 0) + 1
        for p in matches:
            covered_by[p] += 1

    for key, n in overlaps.items():
        errors.append(f"{n} tests are part of more than one package, so they would run twice: {key}")

    if uncovered:
        # Report per directory, to keep the message short
        dirs = sorted({str(Path(m).parent.as_posix()) for m in uncovered})
        errors.append(f"{len(uncovered)} tests are not part of any package in packages.toml. "
                      f"Add their package to 'test' or 'exclude'. Directories:\n    "
                      + "\n    ".join(f"IDEAS/Resources/Scripts/Dymola/{d}" for d in dirs))
    for p, n in covered_by.items():
        if n == 0:
            errors.append(f"Package has no regression tests, check the name: {p}")

    n_tested = sum(covered_by[p] for p in set(tested))
    n_excluded = sum(covered_by[p] for p in excluded)
    print(f"{len(mos_files)} regression tests: {n_tested} in {len(set(tested))} tested packages, "
          f"{n_excluded} in {len(excluded)} excluded packages.")
    for p, reason in excluded.items():
        print(f"  Excluded: {p} ({covered_by[p]} tests): {reason}")

    if errors:
        print("\nERROR: packages.toml does not match the regression tests:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    if args.github_output:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"packages={json.dumps(tested)}\n")
            f.write(f"excluded={json.dumps(excluded)}\n")
    print("OK: every regression test belongs to exactly one package.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
