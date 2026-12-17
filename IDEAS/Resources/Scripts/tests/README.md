IDEAS testing framework
============
Currently, the IDEAS library is tested using Dymola version 2026x Refresh 1. 



The tests are implemented using the [BuildingsPy](https://simulationresearch.lbl.gov/modelica/buildingspy/) 
framework to implement regression testing on example models of the library. 
A Docker image with Dymola (`dymimg`) is defined to encapsulate all dependencies and consistently run the tests either 
locally or in the server. 
The testing framework automates the tests using GitHub Actions with a self-hosted runner of the Sysi Team at KU Leuven called 
*blizz* (from *blizzard-the-calculation-wizard*). 
The tests used to run in Travis, but a major refactoring was implemented in 
[this PR](https://github.com/open-ideas/IDEAS/pull/1319) to benefit from the free-tier of GitHub Actions.

The core components of the testing framework are:
- **Dockerfile** (in `IDEAS/Resources/Scripts/tests/`): defines the Docker image with all software dependencies needed 
to run the tests. The major ones are Dymola and BuildingsPy. 
- **Makefile** (in `IDEAS/Resources/Scripts/tests/`): provides a series of shortcuts with the main commands to implement 
the tests. 
- **runUnitTests.py** (in `bin/`): main script to run the tests. 
- **github-actions.yml** (in `IDEAS/.github/workflows/`): defines the jobs to automatically trigger the tests in the 
server. 

## Running tests in GitHub Actions 
The tests in GitHub Actions are automatically triggered with every push in a pull request. Hence, the user does not 
have to do anything to start the tests other than openning a pull request and pushing to its associated branch. 
Note that the tests will be triggered also for pull requests across forks. 

Four jobs are defined in the `github-actions.yml` file:
- *Packages* reads the list of packages to test from `packages.toml` (in `IDEAS/Resources/Scripts/tests/`) and checks 
with `check_packages.py` that every regression test belongs to exactly one tested or excluded package. 
When you add a new package with regression tests, add it to `packages.toml`. You can run the check locally with 
`python IDEAS/Resources/Scripts/tests/check_packages.py` (Python 3.11 or later).
It also checks with `check_reference_results.py` that every `.mos` file has the name of the model it tests and exactly 
one reference result, and that the entries in `conf.yml` are sorted by model name.
- *Static checks* runs on a GitHub-hosted runner, in parallel with the tests. It checks with `check_modelica_files.py` 
that the `.mo` files follow these rules of the 
[Modelica Language Specification 3.7](https://specification.modelica.org/maint/3.7/):
  - strings contain no invalid escape sequences, such as `\e`; write a backslash as `\\` 
  ([section 2.4.4](https://specification.modelica.org/maint/3.7/lexical-structure.html#strings)),
  - the file `A.mo` only defines the class `A`, and the `package.mo` of the directory `A` the package `A` 
  ([section 13.4.2](https://specification.modelica.org/maint/3.7/packages.html#mapping-a-package-class-hierarchy-into-a-single-file-nonstructured-entity)),
  - every file starts with the within clause of its enclosing package, e.g. `within IDEAS.Fluid.Taps.Examples;` in 
  `IDEAS/Fluid/Taps/Examples/Tap.mo` 
  ([section 13.4.3](https://specification.modelica.org/maint/3.7/packages.html#the-within-clause)),
  - every directory has a `package.mo`, and no directory `A` is next to a file `A.mo` 
  ([section 13.4.1](https://specification.modelica.org/maint/3.7/packages.html#directory-hierarchy-mapping)),
  - every file is stored in UTF-8 without byte order mark (BOM); save it as "UTF-8" instead of "UTF-8 with BOM" 
  ([section 13.4](https://specification.modelica.org/maint/3.7/packages.html#file-system-mapping-of-package-class)).

  The docstring of the script describes the checks in detail. In GitHub Actions, the script also shows each error 
  as an annotation on the summary page of the run and in the tab *Files changed* of the pull request (at most 10 
  annotations; the log lists all errors). The job also 
validates the HTML syntax of the documentation with `bin/runUnitTests.py --validate-html-only`, and checks that the `package.order` files are sorted 
as BuildingsPy writes them. To fix a failing check of the `package.order` files, run 
`python -c "import buildingspy.development.refactor as r; r.write_package_order('.', recursive=True)"` in `IDEAS/` 
and commit the changes.
- *Test* runs one job per package on the private runner, to simulate the models and compare against reference results. 
A failing package does not stop the other packages. The results, the logs and the funnel comparison files of each 
package are kept as the artifact `logs-<package>` of the run.
- *Regression tests* shows an overview of all packages, with the messages of the failed packages, on the summary page 
of the run, under the title *Regression tests summary*.

Every test job explicitly sets `INTERACTIVE=false` to run the tests in 
''batch mode'', that is, no new reference results are generated since we are only interested in checking whether tests 
pass when running in the server. 
It is possible to generate new reference results and visually compare trajectories with previous references when running 
the tests locally.

## Running tests locally
The requirements to run tests locally are:

- **Docker**: to spin the containers where the tests run. 
- **Make**: to invoke the make commands from the `Makefile`. This is trivial for Mac and Linux OS, but you may need to 
install some make proxy if you are working in Windows. 
- **A Dymola installation file and license**: Dymola is commercial software and as such we cannot distribute it. 
You may work with a standalone license or with a pool license. If you are working with the pool license at KU Leuven, 
you need to connect to the B-Zone for the license to access the server.

The steps to run the tests locally are:

### 1. Set working directory
Change working directory to tests folder:
```bash
cd /IDEAS/Resources/Scripts/tests
```

### 2. Set environment variables 
The Dockerfile assumes that the following envrionment variables are set:
- `DYMOLAPATH`: points to a directory that contains the Dymola zip installation file and the `dymola.lic` license file.
- `DYMOLAFILE`: name of the Dymola zip installation file within the `DYMOLAPATH` directory.
- `DYMOLAVERSION` specifies the Dymola version.

For example, you can set these environment variables as follows (note that the specific path, file name and version may 
change in your case):
```bash
export DYMOLAPATH=/path/to/dymola/folder
export DYMOLAFILE=Dymola_2026x_Refresh1.AM_CAT_Dymola.Linux64.1-1.zip
export DYMOLAVERSION=dymola-2026xRefresh1-x86_64
```

### 3. Build the image
Build the `dymimg` image where tests will run:
```bash
make build
```

### 4. Run the test. 
In this case it is set `INTERACTIVE=true` by default. Hence, you only need to specify the package you would like to 
test. For example:
```bash
make test-dymola PACKAGE=\"IDEAS.Examples.PPD12\"
```

### 5. Update references 
Update reference results if needed. When reference result trajectories of some tested models are not exactly the same as 
what they used to be, you will be prompted with a dialog that gives you the option to overwrite them with the new 
simulated trajectories. 

### 6. Compare 
Compare the old references with the new trajectories if needed. Once reference results are updated you can inspect the 
differences with the old trajectories by running the `IDEAS/compare_results.py` script. This file looks into the 
`IDEAS/funnel_comp` auxiliary folder that is created to plot simulation trajectories.

## Developing new tests
As a developer, you may want to implement a new test of a model that you have created. For that, you just need to add a 
new `.mos` file to the `IDEAS/Resources/Scripts/Dymola` directory. Please note that this directory is 
mirroring the structure of the IDEAS library. The new `.mos` file should indicate the model to be simulated,
the start and stop simulation time, and the most relevant variables to be checked. 
The convention is that any variables or parameters that are plotted by these `.mos` files are subject to regression 
testing. 

The tests can be further configured using the 
`IDEAS/Resources/Scripts/BuildingsPy/config.yml` file. See 
[here](https://simulationresearch.lbl.gov/modelica/buildingspy/development.html#module-buildingspy.development.regressiontest) 
for more information on how to define the `.mos` files and the `config.yml` file.
Once the `.mos` file is ready, you just need to run the tests for the package that contains the new model as indicated
in the previous section (*Running tests locally*).
BuildingsPy will detect that there is not yet any reference result for the new model and will give you the option to 
automatically generate one. The reference results are stored as `.txt` files within 
`IDEAS/Resources/ReferenceResults/Dymola`.


## Setting up the private runner
A *runner* is the platform where the tests actually run. This repository uses a private runner, that is, a self-hosted server 
of the Sysi Team at KU Leuven called *blizz* (from *blizzard-the-calculation-wizard*).
[Here](https://docs.github.com/en/actions/hosting-your-own-runners) you can find general information about self-hosted runners 
with GitHub Actions. Normally, the runner is continuously active and listening for new test requests. However, here we specify 
the steps to restart the private runner in case the server needs to be rebooted and for the information of new people who need 
to take over maintenance of the testing suite. 

- In GitHub, go to Settings - Actions - Runners. When the runner is active and properly configured, it looks as follows:
![Alt text](image.png)
- To remove the runner (e.g. because it's not working properly), click the three dots and select "Remove runner". 
- To add a new runner (because it's not showing up or because you've just removed it), click on the "New self-hosted runner" 
green button. Make sure you select the Linux configuration with x64 architecture. You may not need to go through the steps 
at the "Download" section unless you want to reinstall the GitHub Actions runner client functionality. If you want to skip 
the "Download" section, go straight ahead to the "Configure" Section to configure and activate the runner.  
![Alt text](image-1.png)
- More specifically, we typically use the following commands:
```
cd /home/actions-runner
nohup ./run.sh &
```
Where [`nohup`](https://www.digitalocean.com/community/tutorials/nohup-command-in-linux) allows you to run a command even 
if you close the terminal. 
The [`&` symbol](https://www.digitalocean.com/community/tutorials/nohup-command-in-linux#starting-a-process-in-the-background-using-nohup) 
tells the command to run in the background, the output will be redirected to a `nohup.out` file. 
- If when running the tests you keep getting errors of the type:
![Alt text](image-2.png)
You may want to remove the contents from the `_work` directory to start from a clean workspace. 
Not removing the `_work` directory could lead to permission errors when running the unit tests after reconfiguration
You can remove such directory as follows:
```
cd /home/actions-runner
rm -rf _work
```
This folder will be recreated by GitHub Actions upon checking out the repository code to run the tests.  