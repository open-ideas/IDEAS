#!/usr/bin/env python3
"""Merge the IBPSA Modelica library into IDEAS.

See README.md in this folder for the full procedure. In short:

  python ibpsa-merge/mergeIBPSA.py check
      Compare master with the copy branch and report deviations from IBPSA
      that are not registered in deviations.yml.

  python ibpsa-merge/mergeIBPSA.py copy --commit <IBPSA commit>
      Copy IBPSA (at the given commit) onto the copy branch, using the
      BuildingsPy merger, and commit the result.

  python ibpsa-merge/mergeIBPSA.py integrate
      Create a merge branch from master, merge the copy branch into it,
      resolve the reference-result conflicts and write a merge report.

  python ibpsa-merge/mergeIBPSA.py merge --commit <IBPSA commit>
      copy + integrate.

The script never runs `git clean`, never pushes and never touches the
IBPSA working copy: IBPSA is checked out in a separate git worktree.
"""

import argparse
import datetime
import os
import re
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IDEAS_REPO = os.path.dirname(SCRIPT_DIR)
LIBRARY = "IDEAS"
DEVIATIONS_FILE = os.path.join(SCRIPT_DIR, "deviations.yml")
COPIED_FILES = LIBRARY + "/.copiedFiles.txt"
REF_RES_DIR = LIBRARY + "/Resources/ReferenceResults/"
CONVERSION_DIR = "IBPSA/Resources/Scripts/Conversion"
HEAT_PUMP_CALIBRATION = "Resources/src/fluid/heatpumps/calibration"
# IBPSA files that BuildingsPy does not copy, with the report title for their changes.
NOT_MERGED = [
    ("IBPSA/package.mo",
     "Changes in IBPSA/package.mo (not merged): update uses(Modelica(version)) in "
     "IDEAS/package.mo if needed"),
    ("IBPSA/Resources/Scripts/BuildingsPy/conf.yml",
     "Changes in the IBPSA unit test configuration (not merged): apply them to "
     "IDEAS/Resources/Scripts/BuildingsPy/conf.yml if needed"),
]

DEFAULT_COPY_BRANCH = "ibpsa_copy"
DEFAULT_MAIN_BRANCH = "master"
DEFAULT_IBPSA_REPO = os.path.join(os.path.dirname(IDEAS_REPO), "modelica-ibpsa")
# Short paths: IDEAS contains long file names and Windows limits paths to 260 characters.
DEFAULT_WORKDIR = os.path.join(os.path.dirname(IDEAS_REPO), "ibpsa-merge-work")

VALID_DECISIONS = ("keep", "frozen", "upstream")
# Files that the BuildingsPy merger copies but that are never committed.
NOT_COMMITTED = (".bak-mo",)
IBPSA_COMMIT_PATTERNS = [
    re.compile(r"^IBPSA-Commit:\s*([0-9a-f]{7,40})", re.MULTILINE),
    re.compile(r"IBPSA merge ([0-9a-f]{7,40})"),
    re.compile(r"modelica-ibpsa ([0-9a-f]{7,40})"),
    re.compile(r"(?:merged|up to)[^0-9a-f]*commit ([0-9a-f]{7,40})", re.IGNORECASE),
]


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
class MergeError(Exception):
    pass


def log(msg=""):
    print(msg, flush=True)


def git(*args, cwd=IDEAS_REPO, check=True, text=True):
    """Run git and return stdout (str, or bytes when text=False)."""
    res = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=text,
                         encoding="utf-8" if text else None,
                         errors="replace" if text else None)
    if check and res.returncode != 0:
        err = res.stderr if text else res.stderr.decode("utf-8", "replace")
        raise MergeError("git {} failed in {}:\n{}".format(" ".join(args), cwd, err.strip()))
    return res.stdout


def git_ok(*args, cwd=IDEAS_REPO):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True).returncode == 0


def rev_parse(ref, cwd=IDEAS_REPO):
    """Full commit id of `ref`, or an empty string if it does not exist."""
    return git("rev-parse", "--verify", "--quiet", ref + "^{commit}", cwd=cwd, check=False).strip()


def require_clean(cwd, what):
    status = git("status", "--porcelain", "--untracked-files=normal", cwd=cwd)
    if status.strip():
        raise MergeError("The {} working copy ({}) is not clean. Commit or stash these "
                         "changes first:\n{}".format(what, cwd, status))


def ibpsa_commit_of(ref):
    """Return the IBPSA commit that was merged in copy commit `ref`, searching back in history."""
    out = git("log", "--format=%H%x00%B%x01", "-200", ref)
    for entry in out.split("\x01"):
        if "\x00" not in entry:
            continue
        _, body = entry.split("\x00", 1)
        for pat in IBPSA_COMMIT_PATTERNS:
            m = pat.search(body)
            if m:
                return m.group(1)
    return None


def read_copied_files(ref):
    """Files listed in .copiedFiles.txt at `ref`, as repo paths with forward slashes."""
    try:
        content = git("show", "{}:{}".format(ref, COPIED_FILES))
    except MergeError:
        return []
    files = []
    for line in content.splitlines():
        line = line.strip().lstrip("ï»¿")
        if line and not line.startswith("#"):
            files.append(line.replace("\\", "/"))
    return files


def blob_ids(ref, paths=None):
    """Map path -> blob id for all files in `ref` (optionally restricted to `paths`)."""
    out = git("ls-tree", "-r", "--full-tree", ref, "--", LIBRARY)
    res = {}
    for line in out.splitlines():
        meta, path = line.split("\t", 1)
        res[path] = meta.split()[2]
    if paths is not None:
        res = {p: res[p] for p in paths if p in res}
    return res


def strip_bom_eol(data):
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    return data.replace(b"\r\n", b"\n").rstrip()


def is_cosmetic_difference(ref_a, ref_b, path):
    """True if the files only differ in a UTF-8 BOM, line endings or trailing whitespace."""
    a = git("show", "{}:{}".format(ref_a, path), text=False)
    b = git("show", "{}:{}".format(ref_b, path), text=False)
    return strip_bom_eol(a) == strip_bom_eol(b)


def load_deviations():
    import yaml
    if not os.path.isfile(DEVIATIONS_FILE):
        return {}
    with open(DEVIATIONS_FILE, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    entries = data.get("deviations") or []
    res = {}
    errors = []
    for e in entries:
        path = (e or {}).get("path")
        if not path:
            errors.append("entry without 'path': {}".format(e))
            continue
        if e.get("decision") not in VALID_DECISIONS:
            errors.append("{}: decision must be one of {}".format(path, ", ".join(VALID_DECISIONS)))
        if not e.get("reason"):
            errors.append("{}: 'reason' is missing".format(path))
        res[path] = e
    if errors:
        raise MergeError("Errors in {}:\n  {}".format(DEVIATIONS_FILE, "\n  ".join(errors)))
    return res


def is_ignored_for_deviations(path):
    """Files where IDEAS is expected to differ from IBPSA and that are handled automatically."""
    return path.startswith(REF_RES_DIR) or path.endswith("/package.order") \
        or path == COPIED_FILES


# ----------------------------------------------------------------------------
# package.order handling
# ----------------------------------------------------------------------------
def merge_package_order(old, new):
    """Keep the order of `old`, drop entries no longer in `new`, insert new entries.

    New entries are inserted right after the entry that precedes them in `new`,
    or at the top if they are first in `new`.
    """
    new_set = set(new)
    result = [e for e in old if e in new_set]
    present = set(result)
    for i, entry in enumerate(new):
        if entry in present:
            continue
        pos = 0
        for prev in reversed(new[:i]):
            if prev in present:
                pos = result.index(prev) + 1
                break
        result.insert(pos, entry)
        present.add(entry)
    return result


def restore_package_orders(worktree):
    """After BuildingsPy regenerated all package.order files, keep the existing ordering."""
    changed = git("diff", "--name-only", "--", "*package.order", cwd=worktree).split()
    for path in changed:
        old = git("show", "HEAD:" + path, cwd=worktree).split()
        full = os.path.join(worktree, path)
        if not os.path.isfile(full):
            continue
        with open(full, encoding="utf-8") as f:
            new = f.read().split()
        merged = merge_package_order(old, new)
        if merged == old:
            git("checkout", "HEAD", "--", path, cwd=worktree)
        else:
            with open(full, "w", encoding="utf-8", newline="\n") as f:
                f.write("\n".join(merged) + "\n")


def copy_heat_pump_calibration(mer, ibpsa_wt, copy_wt):
    """Copy the heat pump calibration folder completely.

    BuildingsPy only copies files of this folder that do not exist yet and omits the
    existing ones from .copiedFiles.txt, so that the next merge deletes them, and
    upstream changes are never copied. Returns the copied files as repo paths.
    """
    src_root = os.path.join(ibpsa_wt, "IBPSA", *HEAT_PUMP_CALIBRATION.split("/"))
    des_root = os.path.join(copy_wt, LIBRARY, *HEAT_PUMP_CALIBRATION.split("/"))
    if not os.path.isdir(src_root):
        return []
    copied = []
    for root, _, files in os.walk(src_root):
        rel_dir = os.path.relpath(root, src_root)
        for name in files:
            src = os.path.join(root, name)
            rel = os.path.normpath(os.path.join(rel_dir, name.replace("IBPSA", LIBRARY)))
            des = os.path.join(des_root, rel)
            os.makedirs(os.path.dirname(des), exist_ok=True)
            try:
                mer._copy_rename("IBPSA", LIBRARY, src, des, {"IBPSA": LIBRARY})
            except UnicodeDecodeError:
                shutil.copyfile(src, des)
            copied.append("/".join([LIBRARY, HEAT_PUMP_CALIBRATION] + rel.split(os.sep)))
    # Files that are no longer in IBPSA.
    keep = set(copied)
    for root, _, files in os.walk(des_root):
        for name in files:
            full = os.path.join(root, name)
            rel = os.path.relpath(full, copy_wt).replace(os.sep, "/")
            if rel not in keep:
                os.remove(full)
    return copied


# ----------------------------------------------------------------------------
# Worktrees
# ----------------------------------------------------------------------------
def add_worktree(repo, path, ref, branch=None):
    if os.path.exists(path):
        raise MergeError("{} already exists. Remove it (git worktree remove) or use "
                         "--workdir.".format(path))
    args = ["worktree", "add"]
    if branch:
        args += [path, branch]
    else:
        args += ["--detach", path, ref]
    git(*args, cwd=repo)


def remove_worktree(repo, path):
    if os.path.exists(path):
        git("worktree", "remove", "--force", path, cwd=repo, check=False)
    git("worktree", "prune", cwd=repo, check=False)


# ----------------------------------------------------------------------------
# Commands
# ----------------------------------------------------------------------------
def cmd_check(args, report=None, main=None):
    """Report deviations between the main branch and the copy branch."""
    main, copy_branch = main or args.main_branch, args.copy_branch
    deviations = load_deviations()
    copied = read_copied_files(copy_branch)
    if not copied:
        raise MergeError("No {} on {}.".format(COPIED_FILES, copy_branch))
    vb = blob_ids(copy_branch)
    mb = blob_ids(main)

    differing, cosmetic, missing_copy, missing_main = [], [], [], []
    for p in copied:
        if is_ignored_for_deviations(p):
            continue
        if p.endswith(NOT_COMMITTED):
            continue
        if p not in mb:
            missing_main.append(p)
        elif p not in vb:
            missing_copy.append(p)
        elif mb[p] != vb[p]:
            (cosmetic if is_cosmetic_difference(copy_branch, main, p) else differing).append(p)

    unregistered = [p for p in differing if p not in deviations]
    stale = [p for p in deviations if p not in differing and p not in missing_main
             and not is_ignored_for_deviations(p)]

    lines = ["## Deviations of `{}` from IBPSA (`{}`)".format(main, copy_branch), ""]
    lines.append("Last merged IBPSA commit: `{}`".format(ibpsa_commit_of(copy_branch) or "unknown"))
    lines.append("")

    def section(title, items, fmt=lambda p: "- `{}`".format(p)):
        lines.append("### {} ({})".format(title, len(items)))
        lines.extend(fmt(p) for p in items) if items else lines.append("None.")
        lines.append("")

    # Files removed in IDEAS on purpose are registered deviations as well.
    registered = [p for p in differing + missing_main if p in deviations]
    missing_main = [p for p in missing_main if p not in deviations]
    section("Registered deviations", sorted(registered),
            lambda p: "- `{}`: **{}**, {}".format(p, deviations[p]["decision"],
                                                  deviations[p]["reason"].strip()))
    section("Unregistered deviations: register them or follow IBPSA", unregistered)
    section("Only BOM / line endings / trailing whitespace differ: follow IBPSA", cosmetic)
    section("Registered but no longer deviating: remove from deviations.yml", stale)
    section("Copied from IBPSA but not in IDEAS", missing_main)
    section("In .copiedFiles.txt but not committed on the copy branch", missing_copy)
    text = "\n".join(lines)
    if report is not None:
        report.append(text)
    else:
        log(text)
    return 1 if (unregistered or cosmetic) and args.strict else 0


def cmd_copy(args):
    try:
        import buildingspy.development.merger as merger
    except ImportError:
        raise MergeError("BuildingsPy is not installed: python -m pip install --user buildingspy")

    ibpsa_repo = os.path.abspath(args.ibpsa)
    if not os.path.isdir(os.path.join(ibpsa_repo, "IBPSA")):
        raise MergeError("{} does not contain the IBPSA library. Use --ibpsa.".format(ibpsa_repo))
    if args.fetch:
        log("Fetching IBPSA ...")
        git("fetch", "origin", cwd=ibpsa_repo)
    ibpsa_sha = rev_parse(args.commit, cwd=ibpsa_repo)
    if not ibpsa_sha:
        raise MergeError("IBPSA commit {} not found in {}.".format(args.commit, ibpsa_repo))
    ibpsa_date = git("log", "-1", "--format=%cs", ibpsa_sha, cwd=ibpsa_repo).strip()

    copy_branch = args.copy_branch
    if not rev_parse(copy_branch):
        raise MergeError("Copy branch {} does not exist locally. Run: git fetch origin "
                         "{v}:{v}".format(copy_branch, v=copy_branch))
    remote = "origin/" + copy_branch
    if rev_parse(remote) and not git_ok("merge-base", "--is-ancestor", remote, copy_branch):
        raise MergeError("Local {v} is behind or diverged from {r}. Update it first, e.g. "
                         "git fetch origin {v}:{v}".format(v=copy_branch, r=remote))
    previous = ibpsa_commit_of(copy_branch)
    log("Copy branch {} contains IBPSA {}; merging IBPSA {} ({}).".format(
        copy_branch, previous or "unknown", ibpsa_sha[:10], ibpsa_date))

    os.makedirs(args.workdir, exist_ok=True)
    ibpsa_wt = os.path.join(args.workdir, "ibpsa")
    copy_wt = os.path.join(args.workdir, "copy")
    add_worktree(ibpsa_repo, ibpsa_wt, ibpsa_sha)
    add_worktree(IDEAS_REPO, copy_wt, None, branch=copy_branch)
    try:
        log("Running the BuildingsPy merger ...")
        mer = merger.IBPSA(os.path.join(ibpsa_wt, "IBPSA"), os.path.join(copy_wt, LIBRARY))
        mer.merge(overwrite_reference_results=True)

        log("Post-processing ...")
        hea_pum_files = copy_heat_pump_calibration(mer, ibpsa_wt, copy_wt)
        # .copiedFiles.txt with forward slashes, so that it works on Windows and Linux.
        cop = os.path.join(copy_wt, COPIED_FILES)
        with open(cop, encoding="utf-8") as f:
            content = f.read().replace("\\", "/")
        lines = content.splitlines()
        header = [l for l in lines if l.startswith("#")]
        listed = {l for l in lines if l and not l.startswith("#")}
        listed |= set(hea_pum_files)
        content = "\n".join(header + sorted(listed)) + "\n"
        with open(cop, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        restore_package_orders(copy_wt)

        git("add", "-A", "--", LIBRARY, cwd=copy_wt)
        # Files that are copied but excluded by .gitignore (e.g. Resources/Data/*.txt).
        copied = [l.strip() for l in content.splitlines() if l.strip() and not l.startswith("#")]
        ignored = git("ls-files", "--others", "--ignored", "--exclude-standard", "--", LIBRARY,
                      cwd=copy_wt).splitlines()
        forced = sorted(p for p in set(ignored) & set(copied) if not p.endswith(NOT_COMMITTED))
        for i in range(0, len(forced), 100):
            git("add", "-f", "--", *forced[i:i + 100], cwd=copy_wt)

        if not git("diff", "--cached", "--name-only", cwd=copy_wt).strip():
            log("No changes: the copy branch already contains IBPSA {}.".format(ibpsa_sha[:10]))
            return 0
        stat = git("diff", "--cached", "--shortstat", cwd=copy_wt).strip()
        msg = ("IBPSA merge {sha}\n\nMerged IBPSA commit {sha} ({date}) with "
               "ibpsa-merge/mergeIBPSA.py.\nPrevious IBPSA commit: {prev}\n\n"
               "IBPSA-Commit: {sha}\n").format(sha=ibpsa_sha, date=ibpsa_date,
                                               prev=previous or "unknown")
        git("commit", "-q", "-m", msg, cwd=copy_wt)
        log("Committed on {}: {}".format(copy_branch, stat))
        if forced:
            log("Force-added {} copied files that are ignored by .gitignore.".format(len(forced)))
    finally:
        if not args.keep_worktrees:
            remove_worktree(IDEAS_REPO, copy_wt)
            remove_worktree(ibpsa_repo, ibpsa_wt)
            try:
                os.rmdir(args.workdir)
            except OSError:
                pass
    return 0


def classes_of(path):
    """IBPSA/Fluid/Foo/Bar.mo -> IDEAS.Fluid.Foo.Bar"""
    name = re.sub(r"\.mo$", "", path)
    name = re.sub(r"/package$", "", name)
    return LIBRARY + "." + ".".join(name.split("/")[1:])


def cmd_integrate(args):
    main, copy_branch = args.main_branch, args.copy_branch
    require_clean(IDEAS_REPO, "IDEAS")
    copy_sha = rev_parse(copy_branch)
    base = git("merge-base", main, copy_branch).strip()
    if base == copy_sha:
        raise MergeError("{} is already merged into {}.".format(copy_branch, main))
    new_ibpsa, old_ibpsa = ibpsa_commit_of(copy_branch), ibpsa_commit_of(base)
    branch = args.branch or "ibpsa_merge_{}".format((new_ibpsa or copy_sha)[:7])
    deviations = load_deviations()

    log("Creating branch {} from {} and merging {} ...".format(branch, main, copy_branch))
    git("switch", "-c", branch, main)
    msg = "Merge IBPSA {} ({}) into {}".format((new_ibpsa or "?")[:10], copy_branch, main)
    git_ok("merge", "--no-ff", "--no-commit", "-m", msg, copy_branch)  # fails on conflicts

    report = ["# IBPSA merge report", "",
              "- IBPSA: `{}` -> `{}`".format(old_ibpsa or "?", new_ibpsa or "?"),
              "- Branch: `{}` (from `{}`, merging `{}`)".format(branch, main, copy_branch),
              "- Date: {}".format(datetime.date.today().isoformat()), ""]

    changed = git("diff", "--name-status", "--no-renames", base, copy_branch, "--", LIBRARY).splitlines()
    changed = [l.split("\t", 1) for l in changed]
    changed_paths = {p for _, p in changed}

    # 1. Reference results: IDEAS keeps its own results in case of a conflict.
    conflicts = git("diff", "--name-only", "--diff-filter=U").split()
    refres_conflicts = [p for p in conflicts if p.startswith(REF_RES_DIR)]
    for p in refres_conflicts:
        if not git_ok("checkout", "--ours", "--", p):
            git("rm", "-q", "--", p)   # deleted in IDEAS
            continue
        git("add", "--", p)

    # .copiedFiles.txt always follows the copy branch.
    if COPIED_FILES in conflicts:
        git("checkout", "--theirs", "--", COPIED_FILES)
        git("add", "--", COPIED_FILES)

    # 2. Frozen files: always keep the IDEAS version.
    frozen = [p for p, e in deviations.items() if e["decision"] == "frozen" and p in changed_paths]
    for p in frozen:
        if git_ok("cat-file", "-e", "{}:{}".format(main, p)):
            git("checkout", main, "--", p)
        else:
            git("rm", "-q", "--ignore-unmatch", "--", p)
        git("add", "-A", "--", p)

    # 3. package.order conflicts: combine both sides.
    for p in [p for p in conflicts if p.endswith("/package.order")]:
        try:
            ours = git("show", ":2:" + p).split()
            theirs = git("show", ":3:" + p).split()
        except MergeError:
            continue
        with open(os.path.join(IDEAS_REPO, p), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(merge_package_order(ours, theirs)) + "\n")
        git("add", "--", p)

    remaining = git("diff", "--name-only", "--diff-filter=U").split()

    def section(title, items, note=None):
        report.append("## {} ({})".format(title, len(items)))
        if note:
            report.append(note)
        if not items:
            report.append("None.")
        elif len(items) > 15:   # collapsed on GitHub, e.g. when pasted in a pull request
            report.extend(["", "<details><summary>Show all</summary>", ""])
            report.extend("- `{}`".format(i) for i in items)
            report.extend(["", "</details>"])
        else:
            report.extend("- `{}`".format(i) for i in items)
        report.append("")

    section("Conflicts to resolve manually", remaining)
    reg_changed = sorted(p for p in deviations if p in changed_paths and p not in frozen)
    section("Registered deviations also changed in IBPSA: review them", reg_changed)
    section("Frozen files changed in IBPSA: IDEAS version kept, check the upstream change",
            sorted(frozen))
    refres_changed = sorted(p for p in changed_paths if p.startswith(REF_RES_DIR))
    section("Reference results changed in IBPSA", refres_changed,
            "Conflicts were resolved with the IDEAS version ({}). Run the unit tests and "
            "update the reference results where needed.".format(len(refres_conflicts)))

    # 4. IDEAS-only files using IBPSA classes that were deleted.
    removed = []
    if old_ibpsa and new_ibpsa and os.path.isdir(args.ibpsa):
        diff = git("diff", "--name-status", "-M", old_ibpsa, new_ibpsa, "--", "IBPSA",
                   cwd=args.ibpsa, check=False).splitlines()
        for l in diff:
            parts = l.split("\t")
            if parts[0][0] in "DR" and parts[1].endswith(".mo"):
                removed.append((classes_of(parts[1]),
                                classes_of(parts[2]) if parts[0][0] == "R" else None))
    copied = set(read_copied_files(copy_branch))
    users = []
    for old_cls, new_cls in removed:
        hits = git("grep", "-l", "-F", "-w", old_cls, "--", LIBRARY, check=False).split()
        for h in hits:
            if h not in copied:
                users.append("`{}` uses `{}`{}".format(
                    h, old_cls, " (renamed to `{}`)".format(new_cls) if new_cls else " (deleted)"))
    section("IDEAS-only files using deleted or renamed IBPSA classes", users)

    if old_ibpsa and new_ibpsa and os.path.isdir(args.ibpsa):
        conv = git("diff", old_ibpsa, new_ibpsa, "--", CONVERSION_DIR, cwd=args.ibpsa,
                   check=False)
        conv = [l[1:].strip() for l in conv.splitlines()
                if l.startswith("+") and not l.startswith("+++") and "convert" in l]
        section("New conversion rules in IBPSA: check whether IDEAS-only models need them",
                conv)

        # Files that BuildingsPy does not merge, but that IDEAS has to follow manually.
        for src, title in NOT_MERGED:
            diff = git("diff", old_ibpsa, new_ibpsa, "--", src, cwd=args.ibpsa, check=False)
            lines = [l for l in diff.splitlines()
                     if l[:1] in "+-" and not l.startswith(("+++", "---"))]
            if src == "IBPSA/package.mo":
                lines = [l for l in lines if re.search(r"uses\(|version|conversion", l)]
            section(title, [l.strip() for l in lines][:40])

    if not remaining:
        git("commit", "-q", "--no-edit")
        cmd_check(args, report, main="HEAD")
    else:
        report.append("Run `python ibpsa-merge/mergeIBPSA.py check --main-branch HEAD` after "
                      "committing the merge to check the deviations.")

    os.makedirs(args.workdir, exist_ok=True)
    path = os.path.join(args.workdir, "merge-report-{}.md".format(branch))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    log("\n".join(report))
    log("Report written to {}".format(path))

    if remaining:
        log("\nResolve the conflicts above, then run: git commit")
        return 2
    log("\nMerge committed on {}.".format(branch))
    return 0


def cmd_merge(args):
    rc = cmd_copy(args)
    if rc:
        return rc
    return cmd_integrate(args)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--copy-branch", default=DEFAULT_COPY_BRANCH,
                   help="branch with the unmodified IBPSA copy (default: %(default)s)")
    p.add_argument("--main-branch", default=DEFAULT_MAIN_BRANCH,
                   help="IDEAS development branch (default: %(default)s)")
    p.add_argument("--ibpsa", default=DEFAULT_IBPSA_REPO,
                   help="path to the modelica-ibpsa git repository (default: %(default)s)")
    p.add_argument("--workdir", default=DEFAULT_WORKDIR,
                   help="directory for temporary worktrees and the report (default: %(default)s)")
    sub = p.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="report deviations of the main branch from IBPSA")
    check.add_argument("--strict", action="store_true",
                       help="exit with 1 if there are unregistered or cosmetic deviations")
    copy_cmd = sub.add_parser("copy", help="copy IBPSA onto the copy branch and commit")
    integrate = sub.add_parser("integrate", help="merge the copy branch into a new branch")
    merge = sub.add_parser("merge", help="copy + integrate")
    for s in (copy_cmd, merge):
        s.add_argument("--commit", default="origin/master",
                       help="IBPSA commit to merge (default: %(default)s)")
        s.add_argument("--no-fetch", dest="fetch", action="store_false",
                       help="do not fetch the IBPSA repository first")
        s.add_argument("--keep-worktrees", action="store_true",
                       help="keep the temporary worktrees for inspection")
    for s in (integrate, merge):
        s.add_argument("--branch", help="name of the merge branch (default: ibpsa_merge_<sha>)")
        s.set_defaults(strict=False)

    args = p.parse_args(argv)
    try:
        return {"check": cmd_check, "copy": cmd_copy,
                "integrate": cmd_integrate, "merge": cmd_merge}[args.command](args)
    except MergeError as e:
        log("ERROR: {}".format(e))
        return 1


if __name__ == "__main__":
    sys.exit(main())
