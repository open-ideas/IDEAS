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

In GitHub Actions, the script also writes each error as an annotation, which GitHub
shows on the summary page of the run, in the tab Checks of the pull request, and in the
tab Files changed of the pull request, at the line of the error if the pull request
changes that line. GitHub shows at most 10 error annotations per step; the log always
lists all errors.

Run from anywhere, e.g. from the root of the repository:
    python IDEAS/Resources/Scripts/tests/check_modelica_files.py
"""
import os
import re
import sys
from pathlib import Path
from typing import NamedTuple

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


class Error(NamedTuple):
    """An error of a check in a file or directory, with its line and column if known."""
    check: str
    path: Path
    message: str
    line: int = 0
    column: int = 0

    def location(self):
        """Return the location in the log, e.g. IDEAS/Fluid/Taps/Tap.mo:12:5 or IDEAS/Fluid/."""
        location = library_path(self.path) + ("/" if self.path.is_dir() else "")
        if self.line:
            location += f":{self.line}" + (f":{self.column}" if self.column else "")
        return location

    def text(self):
        """Return the error as written in the log, e.g. IDEAS/Fluid/Taps/Tap.mo:1: no within clause."""
        return f"{self.location()}{':' if self.line else ''} {self.message}"


class Check(NamedTuple):
    """A check, with the section of the specification that defines its rule."""
    title: str
    error: str
    hint: str
    ok: str
    section: str
    url: str


CHECKS = {
    "escape": Check(
        "Invalid escape sequence",
        "these strings contain invalid escape sequences.",
        "Write a backslash as \\\\.",
        "no invalid escape sequences in strings",
        '2.4.4 "Strings"', SPEC_STRINGS),
    "name": Check(
        "Class name does not match the file name",
        "these files do not define (only) the class with the name of the file.",
        "The file A.mo must only define the class A, and the package.mo of the directory A the class A.",
        "every file defines only the class with its name",
        '13.4.2 "Single File Mapping"', SPEC_SINGLE_FILE),
    "within": Check(
        "Wrong within clause",
        "these files do not start with a within clause that names the enclosing package.",
        "A file must start with the within clause of its enclosing package.",
        "every file starts with the within clause of its enclosing package",
        '13.4.3 "The within Clause"', SPEC_WITHIN),
    "package": Check(
        "Missing package.mo",
        "these directories have no package.mo.",
        "Every directory of the library must contain a package.mo.",
        "every directory has a package.mo",
        '13.4.1 "Directory Hierarchy Mapping"', SPEC_DIRECTORY),
    "duplicate": Check(
        "Two classes with the same name",
        "these files are next to a directory that defines a class with the same name.",
        "Rename or remove the file or the directory.",
        "no directory and file define a class with the same name",
        '13.4.1 "Directory Hierarchy Mapping"', SPEC_DIRECTORY),
    "encoding": Check(
        "Not UTF-8 without byte order mark",
        "these files are not stored in UTF-8 without byte order mark (BOM).",
        'Save the file as "UTF-8" instead of "UTF-8 with BOM".',
        "every file is stored in UTF-8 without byte order mark",
        '13.4 "File System Mapping of Package/Class"', SPEC_FILE),
}


def check_encoding(mo, data):
    """Return the errors of check 6 for the content data (bytes) of a .mo file."""
    errors = []
    if data.startswith(BOM):
        errors.append(Error("encoding", mo, "starts with a byte order mark (BOM)", 1))
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as e:
        line = data.count(b"\n", 0, e.start) + 1
        errors.append(Error("encoding", mo, f"is not valid UTF-8 (byte 0x{data[e.start]:02x})", line))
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
    """Return the errors of checks 2 and 3 for a .mo file."""
    name, enclosing = expected_class(mo)
    header = HEADER.match(code)
    if not header:
        return [Error("name", mo, f"no class definition found, expected class {name}", 1)]
    errors = []
    line = code.count("\n", 0, header.start("name")) + 1
    if header.group("name") != name:
        errors.append(Error("name", mo, f"defines class {header.group('name')}, expected {name}", line))
    elif not header.group("short") and not re.search(rf"\bend\s+{name}\s*;\s*\Z", code):
        last_line = code.rstrip().count("\n") + 1
        errors.append(Error("name", mo, f"does not end with \"end {name};\", "
                                        f"so it defines more than the class {name}", last_line))
    within = header.group("within")
    if within != enclosing and not (enclosing == "" and within is None):
        found = "no within clause" if within is None else f"\"within {within};\""
        line = code.count("\n", 0, header.start("within")) + 1 if within is not None else 1
        errors.append(Error("within", mo, f"{found}, expected \"within {enclosing};\"", line))
    return errors


def check_directories(mo_files):
    """Return the errors of checks 4 and 5."""
    directories = {d for mo in mo_files for d in mo.parents if d == LIBRARY_DIR or LIBRARY_DIR in d.parents}
    errors = []
    for d in sorted(directories):
        if not (d / "package.mo").is_file():
            errors.append(Error("package", d, "has no package.mo"))
        if (d.parent / (d.name + ".mo")).is_file():
            errors.append(Error("duplicate", d.parent / (d.name + ".mo"),
                                f"is next to the directory {d.name}/, which also defines "
                                f"the class {d.name}", 1))
    return errors


def annotation(error):
    """Return the GitHub Actions workflow command that shows the error as an annotation.

    See https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands
    The message and the properties are escaped as in the toolkit of GitHub Actions.
    """
    def escape_data(s):
        return s.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")

    def escape_property(s):
        return escape_data(s).replace(":", "%3A").replace(",", "%2C")

    check = CHECKS[error.check]
    title = f"{check.title} (MLS {check.section.split()[0]})"
    properties = []
    # An annotation can only refer to a file, not to a directory. GitHub shows the file
    # and the line above the message, so only the message of a directory names its path.
    if error.path.is_file():
        message = error.message[0].upper() + error.message[1:]
        properties.append(f"file={escape_property(library_path(error.path))}")
        if error.line:
            properties.append(f"line={error.line}")
        if error.column:
            properties.append(f"col={error.column}")
    else:
        message = error.text()
    message += f". {check.hint} See MLS section {check.section}: {check.url}"
    properties.append(f"title={escape_property(title)}")
    return f"::error {','.join(properties)}::{escape_data(message)}"


def main():
    all_files = sorted(LIBRARY_DIR.rglob("*.mo"))
    mo_files = [mo for mo in all_files if in_class_hierarchy(mo)]
    errors = []
    for mo in all_files:
        data = mo.read_bytes()
        errors += check_encoding(mo, data)
        code, escapes = split_code(data.decode("utf-8-sig", errors="replace"))
        errors += [Error("escape", mo, f"invalid escape sequence {escape}", line, column)
                   for line, column, escape in escapes]
        if in_class_hierarchy(mo):
            errors += check_class_and_within(mo, code)
    errors += check_directories(mo_files)

    print(f"{len(all_files)} .mo files, of which {len(mo_files)} in the class hierarchy "
          "(without IDEAS/Resources).", flush=True)
    for key, check in CHECKS.items():
        check_errors = [e for e in errors if e.check == key]
        if check_errors:
            print(f"\nERROR: {check.error} {check.hint} See MLS section {check.section}, {check.url}",
                  file=sys.stderr)
            for e in check_errors:
                print(f"  - {e.text()}", file=sys.stderr, flush=True)
        else:
            print(f"OK: {check.ok}.", flush=True)

    if errors and os.environ.get("GITHUB_ACTIONS") == "true":
        print("\nAnnotations of the errors (GitHub shows at most 10 of them):", flush=True)
        for e in errors:
            print(annotation(e), flush=True)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
