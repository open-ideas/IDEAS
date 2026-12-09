# IBPSA merge

IDEAS contains a copy of the [IBPSA Modelica library](https://github.com/ibpsa/modelica-ibpsa),
in which every `IBPSA` is renamed to `IDEAS`. This folder contains the tooling and procedure
to merge new IBPSA developments into IDEAS.

| File | Content |
|---|---|
| `mergeIBPSA.py` | Merge script |
| `deviations.yml` | Register of intentional deviations of IDEAS from IBPSA |
| `merge-log.md` | Log of all IBPSA merges |

Merges are discussed in [#1513](https://github.com/open-ideas/IDEAS/issues/1513).

## How it works

The branch `894_merge` (the *vendor branch*) holds the IDEAS library as produced by the
[BuildingsPy merger](https://github.com/lbl-srg/BuildingsPy/blob/master/buildingspy/development/merger.py):
an unmodified, renamed copy of IBPSA, plus old versions of the IDEAS-only files.
IDEAS changes are never committed to it.

A merge has two steps:

1. **vendor**: copy a new IBPSA commit onto `894_merge` and commit it.
2. **integrate**: merge `894_merge` into a new branch from `master`.

Because Git merges only the changes between the previous and the new vendor commit,
IBPSA developments are applied to IDEAS, while IDEAS changes to IBPSA files are kept.
If both changed the same lines, Git reports a conflict.

The files that the merger copies are listed in `IDEAS/.copiedFiles.txt`. Files that IBPSA
deletes are also deleted in IDEAS. Files that do not exist in IBPSA (IDEAS-only models)
are never touched.

### What the script does

`vendor`
- checks out the IBPSA commit and `894_merge` in temporary git worktrees, so that your
  working copies are not touched (no `git clean`, no branch switch)
- runs the BuildingsPy merger, including the IBPSA reference results
- copies `Resources/src/fluid/heatpumps/calibration` completely (BuildingsPy does not
  update existing files there)
- keeps the existing order of `package.order` files: new classes are inserted, deleted
  classes are removed (BuildingsPy sorts all `package.order` files alphabetically)
- writes `.copiedFiles.txt` with `/` separators, so that it works on Windows and Linux
- also commits copied files that `.gitignore` excludes, such as `Resources/Data/*.txt`
- commits with the message `IBPSA merge <commit>` and the trailer `IBPSA-Commit: <commit>`

`integrate`
- creates the branch `ibpsa_merge_<commit>` from `master` and merges `894_merge` into it
- resolves conflicts in reference results with the IDEAS version
- resolves conflicts in `.copiedFiles.txt` with the vendor version
- combines conflicting `package.order` files
- restores the IDEAS version of files registered as `frozen` in `deviations.yml`
- commits the merge if no conflicts remain
- writes a report to `../ibpsa-merge-work/merge-report-<branch>.md`, i.e. next to the
  IDEAS repository, outside of it. The report lists the conflicts, the registered
  deviations and reference results that IBPSA changed, IDEAS-only models that use
  deleted IBPSA classes, new IBPSA conversion rules, and changes in files that BuildingsPy
  does not merge (`IBPSA/package.mo`, e.g. the MSL version, and the unit test
  configuration `conf.yml`). Paste it in the pull request description.

`check`
- compares `master` (or `--main-branch`) with `894_merge` and lists all deviations,
  in particular those that are not registered in `deviations.yml`

The script never pushes.

## Deviations from IBPSA

Every IBPSA file that IDEAS modifies must be registered in `deviations.yml`, with a reason
and one of these decisions:

| Decision | Meaning | Merge behaviour |
|---|---|---|
| `keep` | IDEAS keeps its change | IBPSA changes are merged in; conflicts are resolved manually |
| `frozen` | IDEAS always keeps its version | IBPSA changes are reverted by the script and listed in the report |
| `upstream` | IDEAS keeps its change until IBPSA accepts it | as `keep`; remove the entry once IBPSA has the change |

Reference results and `package.order` files are not registered; IDEAS keeps its own
versions of these.

Prefer to contribute changes to IBPSA rather than to deviate. If a change only makes
sense for IDEAS, consider an IDEAS-only model (e.g. extending the IBPSA model) instead
of modifying the IBPSA file. For documentation or code that differs per library,
IBPSA supports `<!-- @include_IDEAS ... -->` and `//@modelica_select_start @remove_IDEAS`
blocks, see the docstrings in the BuildingsPy merger.

Accidental deviations, such as a UTF-8 BOM added by Dymola when saving a file, are listed
by `check` and should be reverted.

## Procedure

### Requirements

- Python 3 with BuildingsPy: `python -m pip install --user buildingspy`
- A clone of [modelica-ibpsa](https://github.com/ibpsa/modelica-ibpsa) next to the IDEAS
  repository (`../modelica-ibpsa`), or pass its location with `--ibpsa <path>`.
- A clean IDEAS working copy (commit or stash your changes).
- An up-to-date local `894_merge` and `master`:

  ```
  git fetch origin
  git branch -f 894_merge origin/894_merge   # or: git fetch origin 894_merge:894_merge
  git switch master && git pull
  ```

All commands are run from the root of the IDEAS repository.

### 1. Check the current state

```
python ibpsa-merge/mergeIBPSA.py check
```

Register or revert unregistered deviations on `master` first, so that the merge starts
from a clean state.

### 2. Merge

```
python ibpsa-merge/mergeIBPSA.py merge --commit <IBPSA commit>
```

`--commit` defaults to `origin/master` of IBPSA (fetched first). This runs `vendor` and
`integrate`; they can also be run separately. Use `--keep-worktrees` to inspect the result
of the BuildingsPy merger.

### 3. Resolve and review

- Resolve the conflicts listed in the report and `git commit`.
- Review the report:
  - *Registered deviations also changed in IBPSA*: check that the IDEAS change is still
    correct and needed.
  - *Frozen files changed in IBPSA*: check whether the IBPSA change should be applied to
    the IDEAS version.
  - *IDEAS-only files using deleted or renamed IBPSA classes* and *New conversion rules*:
    update the IDEAS-only models.
- Run `python ibpsa-merge/mergeIBPSA.py check --main-branch HEAD`.
- Update `IDEAS/Resources/Scripts/BuildingsPy/conf.yml` for new IBPSA models if needed.

### 4. Test and publish

- Run the unit tests (see *Unit testing* in the main [README](../README.md)) and update the reference
  results where the changes are expected.
- Add an entry to `merge-log.md`.
- Push `894_merge` and the merge branch:

  ```
  git push origin 894_merge
  git push -u origin ibpsa_merge_<commit>
  ```

- Open a pull request to `master` and comment in
  [#1513](https://github.com/open-ideas/IDEAS/issues/1513) with a link to it.

Push `894_merge` before the pull request is merged: the next merge starts from it.
