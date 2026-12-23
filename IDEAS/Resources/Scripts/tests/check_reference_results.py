#!/usr/bin/env python3
"""Check the names of the regression tests and that they match the reference results one to one.

A regression test is a .mos file in IDEAS/Resources/Scripts/Dymola that simulates a model
(simulateModel) or exports it as an FMU (translateModelFMU). The .mos file must have the
name and package path of that model, e.g. the model
    IDEAS.Fluid.Taps.Examples.Tap
is tested by
    IDEAS/Resources/Scripts/Dymola/Fluid/Taps/Examples/Tap.mos

BuildingsPy names the reference result after the path of the .mos file, here
    IDEAS/Resources/ReferenceResults/Dymola/IDEAS_Fluid_Taps_Examples_Tap.txt

This script reports
- .mos files that do not simulate the model with their name,
- reference results without .mos file, which are never checked (e.g. because the
  test was renamed or removed) and should be removed, and
- .mos files without reference result, for which the reference result should be
  generated and committed, and
- whether the entries in IDEAS/Resources/Scripts/BuildingsPy/conf.yml are sorted by
  model name, as BuildingsPy otherwise writes a warning, which makes every test fail.

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_reference_results.py
"""
import re
import sys
from pathlib import Path

RESOURCES_DIR = Path(__file__).resolve().parents[2]
REPO_DIR = RESOURCES_DIR.parents[1]
SCRIPTS_DIR = RESOURCES_DIR / "Scripts" / "Dymola"
REFERENCES_DIR = RESOURCES_DIR / "ReferenceResults" / "Dymola"
CONF_FILE = RESOURCES_DIR / "Scripts" / "BuildingsPy" / "conf.yml"

# Model names in simulateModel("IDEAS.A.B", ...) and translateModelFMU("IDEAS.A.B", ...)
# or translateModelFMU(modelToOpen="IDEAS.A.B", ...). Modifiers after the name are ignored.
MODEL_PATTERNS = [
    re.compile(r'simulateModel\s*\(\s*"\s*([A-Za-z0-9_.]+)'),
    re.compile(r'translateModelFMU\s*\(\s*(?:modelToOpen\s*=\s*)?"\s*([A-Za-z0-9_.]+)'),
]


def model_name(mos):
    """Return the name of the model that a .mos file must test, e.g. IDEAS.Fluid.Taps.Examples.X."""
    return "IDEAS." + mos.relative_to(SCRIPTS_DIR).with_suffix("").as_posix().replace("/", ".")


def reference_name(mos):
    """Return the name of the reference result of a .mos file, as used by BuildingsPy."""
    return model_name(mos).replace(".", "_")


def conf_model_names():
    """Return the model names in conf.yml, in the order of the file."""
    text = CONF_FILE.read_text(encoding="utf-8")
    return re.findall(r"^- model_name:\s*(\S+)", text, flags=re.M)


def report(title, items):
    print(f"\nERROR: {title}", file=sys.stderr)
    for item in items:
        print(f"  - {item}", file=sys.stderr)


def main():
    mos_files = sorted(SCRIPTS_DIR.rglob("*.mos"))

    wrong_names = []
    for mos in mos_files:
        text = mos.read_text(encoding="utf-8", errors="ignore")
        models = sorted({m for p in MODEL_PATTERNS for m in p.findall(text)})
        if models != [model_name(mos)]:
            wrong_names.append(f"{mos.relative_to(REPO_DIR).as_posix()} tests "
                               f"{', '.join(models) or 'no model'}")

    tests = {reference_name(m): m for m in mos_files}
    references = {p.stem for p in REFERENCES_DIR.glob("*.txt")}
    unused = sorted(references - set(tests))
    missing = sorted(set(tests) - references)

    conf_names = conf_model_names()
    # BuildingsPy sorts with sorted(..., key=lambda i: i['model_name'])
    conf_sorted = conf_names == sorted(conf_names)

    print(f"{len(tests)} regression tests, {len(references)} reference results.")
    if wrong_names:
        report("these .mos files do not test (only) the model with their name. "
               "Rename the .mos file and its reference result:", wrong_names)
    if unused:
        report("these reference results have no .mos file in IDEAS/Resources/Scripts/Dymola. "
               "Remove them, or add the .mos file:",
               [f"IDEAS/Resources/ReferenceResults/Dymola/{r}.txt" for r in unused])
    if missing:
        report("these regression tests have no reference result. "
               "Generate it by running the tests locally and commit it:",
               [tests[r].relative_to(REPO_DIR).as_posix() for r in missing])
    if not conf_sorted:
        report(f"the entries in {CONF_FILE.relative_to(REPO_DIR).as_posix()} are not sorted "
               "by model_name. Sort them in this order:", sorted(conf_names))
    if wrong_names or unused or missing or not conf_sorted:
        return 1
    print("OK: every regression test has the name of its model and exactly one reference result.")
    print(f"OK: the {len(conf_names)} entries in conf.yml are sorted by model name.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
