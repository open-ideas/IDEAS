#!/usr/bin/env python3
r"""Check the .mo files of IDEAS for errors that a Modelica tool would report.

The checks only read the text of the files, so they need no Modelica tool. Each check
refers to the rule of the Modelica Language Specification (MLS) 3.7 that it verifies:
    https://specification.modelica.org/maint/3.7/
The rules and the section numbers are the same in MLS 3.6.

1. Escape sequences in strings
   In a string or a quoted identifier, a backslash must be followed by one of the
   characters ' " ? \ a b f n r t v. For example, "C:\Temp" and "<code>\e25590c\</code>"
   are invalid; write the backslash itself as \\, e.g. "<code>\\e25590c\\</code>".
   Some tools accept such strings, but OpenModelica reports a syntax error.
   MLS section 2.4.4 "Strings" and the rules STRING and S-ESCAPE in
   Appendix A.1 "Lexical conventions":
       https://specification.modelica.org/maint/3.7/lexical-structure.html#strings
       https://specification.modelica.org/maint/3.7/modelica-concrete-syntax.html#lexical-conventions

2. Class name matches the file name
   The file A.mo "shall only define a single class A with a name matching the name of
   the nonstructured entity" (MLS section 13.4.2 "Single File Mapping"), and the file
   package.mo of the directory A defines "a class A with a name matching the name of the
   structured entity" (MLS section 13.4.1 "Directory Hierarchy Mapping"):
       https://specification.modelica.org/maint/3.7/packages.html#mapping-a-package-class-hierarchy-into-a-single-file-nonstructured-entity
       https://specification.modelica.org/maint/3.7/packages.html#directory-hierarchy-mapping
   The script checks that the first class of the file has this name, and that the file
   ends with "end A;", unless it is a short class definition such as "type A = Real;".
   A second class after the first one is therefore reported, but it does not parse the
   class itself, so nested classes are allowed, as they should be.

3. The within clause names the enclosing package
   "A non-top-level entity shall begin with a within-clause" and "the within-clause shall
   designate the class of the enclosing entity", while "a top-level class may contain a
   within-clause with no name" (MLS section 13.4.3 "The within Clause"):
       https://specification.modelica.org/maint/3.7/packages.html#the-within-clause
   For example, IDEAS/Fluid/Taps/Examples/Tap.mo must start with
   "within IDEAS.Fluid.Taps.Examples;", and IDEAS/package.mo with "within;" or with
   no within clause.

4. Every directory of the library has a package.mo
   "A directory shall contain a node, the file package.mo" (MLS section 13.4.1
   "Directory Hierarchy Mapping"):
       https://specification.modelica.org/maint/3.7/packages.html#directory-hierarchy-mapping
   The script checks this for every directory that contains a .mo file, directly or in a
   subdirectory.

5. No two classes with the same name in a directory
   "Two sub-entities shall not define classes with identical names" (MLS section 13.4.1
   "Directory Hierarchy Mapping"):
       https://specification.modelica.org/maint/3.7/packages.html#directory-hierarchy-mapping
   The script reports a directory A next to a file A.mo. It does not check whether a
   class defined in package.mo has the same name as a file or directory.

6. Files are stored in UTF-8, without byte order mark (BOM)
   "Each Modelica file in the file system is stored in UTF-8 format." A file may start
   with a BOM, but this is "a deprecated feature", and "it is recommended to never write
   it" (MLS section 13.4 "File System Mapping of Package/Class"):
       https://specification.modelica.org/maint/3.7/packages.html#file-system-mapping-of-package-class
   The script reports files that start with a BOM, and files that are not valid UTF-8.
   To remove a BOM, save the file as "UTF-8" instead of "UTF-8 with BOM", or run
       sed -i '1s/^\xEF\xBB\xBF//' <file>

Checks 1 and 6 read all .mo files in IDEAS. Checks 2 to 5 skip IDEAS/Resources and hidden
directories such as .idea, as they are not part of the class hierarchy: the directory
Resources stores the external resources of the library (MLS section 13.5
"External Resources", https://specification.modelica.org/maint/3.7/packages.html#external-resources).

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_modelica_files.py
"""
import re
import sys
from pathlib import Path

LIBRARY_DIR = Path(__file__).resolve().parents[3]
REPO_DIR = LIBRARY_DIR.parent

SPEC = "https://specification.modelica.org/maint/3.7/"
SPEC_STRINGS = SPEC + "lexical-structure.html#strings"
SPEC_SINGLE_FILE = SPEC + "packages.html#mapping-a-package-class-hierarchy-into-a-single-file-nonstructured-entity"
SPEC_DIRECTORY = SPEC + "packages.html#directory-hierarchy-mapping"
SPEC_WITHIN = SPEC + "packages.html#the-within-clause"
SPEC_FILE = SPEC + "packages.html#file-system-mapping-of-package-class"

BOM = b"\xef\xbb\xbf"

# Characters that may follow a backslash (S-ESCAPE in Appendix A.1 of the specification)
VALID_ESCAPES = set("'\"?\\abfnrtv")

# Start of a stored definition: an optional within clause, followed by the first class.
# It is applied to the code without comments and strings (see split_code).
HEADER = re.compile(
    r"\A\s*(?:within\b\s*(?P<within>[\w.]*)\s*;)?\s*"
    r"(?:(?:encapsulated|partial|final|expandable|pure|impure)\s+)*"
    r"(?:operator\s+)?(?:model|block|connector|record|package|function|type|class|operator)\s+"
    r"(?P<name>\w+)(?P<short>\s*=)?")


def split_code(text):
    """Return (code, invalid escape sequences) of the text of a .mo file.

    In code, comments and the contents of strings are replaced by spaces, so that the
    line numbers stay the same and keywords in comments and strings are ignored.
    The invalid escape sequences in strings and quoted identifiers ('...') are listed
    as (line, column, escape sequence).
    """
    code, escapes = [], []
    i, n = 0, len(text)

    def blank(s):
        return re.sub(r"[^\n]", " ", s)

    while i < n:
        c = text[i]
        if text.startswith("//", i):
            end = text.find("\n", i)
            end = n if end < 0 else end
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = n if end < 0 else end + 2
        elif c in "\"'":
            # String or quoted identifier: read up to the closing quote
            end = i + 1
            while end < n and text[end] != c:
                if text[end] == "\\":
                    following = text[end + 1] if end + 1 < n else ""
                    if following not in VALID_ESCAPES:
                        newline = text.rfind("\n", 0, end)
                        escapes.append((text.count("\n", 0, end) + 1, end - newline, "\\" + following))
                    end += 1
                end += 1
            end = min(end + 1, n)
            if c == "'":
                code.append(text[i:end])
                i = end
                continue
            code.append(c + blank(text[i + 1:end - 1]) + c)
            i = end
            continue
        else:
            code.append(c)
            i += 1
            continue
        code.append(blank(text[i:end]))
        i = end
    return "".join(code), escapes


def check_encoding(mo, data):
    """Return the errors of check 6 for the content data (bytes) of a .mo file, as (check, message)."""
    errors = []
    if data.startswith(BOM):
        errors.append(("encoding", f"{library_path(mo)}:1: starts with a byte order mark (BOM)"))
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as e:
        line = data.count(b"\n", 0, e.start) + 1
        errors.append(("encoding", f"{library_path(mo)}:{line}: is not valid UTF-8 "
                                   f"(byte 0x{data[e.start]:02x})"))
    return errors


def library_path(path):
    """Return the path of a file relative to the repository, e.g. IDEAS/Fluid/package.mo."""
    return path.relative_to(REPO_DIR).as_posix()


def in_class_hierarchy(path):
    """Return whether the .mo file or directory is part of the class hierarchy of IDEAS."""
    parts = path.relative_to(LIBRARY_DIR).parts
    return not (parts and parts[0] == "Resources") and not any(p.startswith(".") for p in parts)


def expected_class(mo):
    """Return (name of the class, name of the enclosing package) of a .mo file.

    For example, IDEAS/Fluid/Taps/package.mo defines Taps in IDEAS.Fluid, and
    IDEAS/Fluid/Taps/Tap.mo defines Tap in IDEAS.Fluid.Taps.
    """
    parts = mo.relative_to(REPO_DIR).with_suffix("").parts
    if mo.name == "package.mo":
        parts = parts[:-1]
    return parts[-1], ".".join(parts[:-1])


def check_class_and_within(mo, code):
    """Return the errors of checks 2 and 3 for a .mo file, as (check, message)."""
    name, enclosing = expected_class(mo)
    header = HEADER.match(code)
    if not header:
        return [("name", f"{library_path(mo)}:1: no class definition found, expected class {name}")]
    errors = []
    line = code.count("\n", 0, header.start("name")) + 1
    if header.group("name") != name:
        errors.append(("name", f"{library_path(mo)}:{line}: defines class "
                               f"{header.group('name')}, expected {name}"))
    elif not header.group("short") and not re.search(rf"\bend\s+{name}\s*;\s*\Z", code):
        last_line = code.rstrip().count("\n") + 1
        errors.append(("name", f"{library_path(mo)}:{last_line}: does not end with \"end {name};\", "
                               f"so it defines more than the class {name}"))
    within = header.group("within")
    if within != enclosing and not (enclosing == "" and within is None):
        found = "no within clause" if within is None else f"\"within {within};\""
        line = code.count("\n", 0, header.start("within")) + 1 if within is not None else 1
        errors.append(("within", f"{library_path(mo)}:{line}: {found}, expected \"within {enclosing};\""))
    return errors


def check_directories(mo_files):
    """Return the errors of checks 4 and 5, as (check, message)."""
    directories = {d for mo in mo_files for d in mo.parents if d == LIBRARY_DIR or LIBRARY_DIR in d.parents}
    errors = []
    for d in sorted(directories):
        if not (d / "package.mo").is_file():
            errors.append(("package", f"{library_path(d)}/ has no package.mo"))
        if (d.parent / (d.name + ".mo")).is_file():
            errors.append(("duplicate", f"{library_path(d)}/ and {library_path(d)}.mo both define "
                                        f"the class {d.name}"))
    return errors


CHECKS = {
    "escape": ("these strings contain invalid escape sequences. Write a backslash as \\\\. "
               f"See MLS section 2.4.4 \"Strings\", {SPEC_STRINGS}",
               "no invalid escape sequences in strings"),
    "name": ("these files do not define (only) the class with the name of the file. "
             f"See MLS section 13.4.2 \"Single File Mapping\", {SPEC_SINGLE_FILE}",
             "every file defines only the class with its name"),
    "within": ("these files do not start with a within clause that names the enclosing package. "
               f"See MLS section 13.4.3 \"The within Clause\", {SPEC_WITHIN}",
               "every file starts with the within clause of its enclosing package"),
    "package": ("these directories have no package.mo. "
                f"See MLS section 13.4.1 \"Directory Hierarchy Mapping\", {SPEC_DIRECTORY}",
                "every directory has a package.mo"),
    "duplicate": ("these directories and files define a class with the same name. "
                  f"See MLS section 13.4.1 \"Directory Hierarchy Mapping\", {SPEC_DIRECTORY}",
                  "no directory and file define a class with the same name"),
    "encoding": ("these files are not stored in UTF-8 without byte order mark (BOM). "
                 f"See MLS section 13.4 \"File System Mapping of Package/Class\", {SPEC_FILE}",
                 "every file is stored in UTF-8 without byte order mark"),
}


def main():
    all_files = sorted(LIBRARY_DIR.rglob("*.mo"))
    mo_files = [mo for mo in all_files if in_class_hierarchy(mo)]
    errors = []
    for mo in all_files:
        data = mo.read_bytes()
        errors += check_encoding(mo, data)
        code, escapes = split_code(data.decode("utf-8-sig", errors="replace"))
        errors += [("escape", f"{library_path(mo)}:{line}:{column}: {escape}")
                   for line, column, escape in escapes]
        if in_class_hierarchy(mo):
            errors += check_class_and_within(mo, code)
    errors += check_directories(mo_files)

    print(f"{len(all_files)} .mo files, of which {len(mo_files)} in the class hierarchy "
          "(without IDEAS/Resources).", flush=True)
    for check, (error, ok) in CHECKS.items():
        messages = [message for c, message in errors if c == check]
        if messages:
            print(f"\nERROR: {error}", file=sys.stderr)
            for message in messages:
                print(f"  - {message}", file=sys.stderr, flush=True)
        else:
            print(f"OK: {ok}.", flush=True)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
