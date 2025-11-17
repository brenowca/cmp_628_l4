# CMP628 – List 4, Exercise 2

This repository contains the code and experiments for Exercise 2 of List 4,
focusing on implementing and evaluating pattern database (PDB) and canonical
PDB heuristics in the Fast Downward planning system.

## Contents

- `fast-downward/`: Fast Downward planner source code and scripts.
- `castle/`: PDDL instances for the single-PDB experiments.
- `nomystery-opt11-strips/`: PDDL instances for the canonical PDB experiments.
- `run-ex-c`: Bash script to run Exercise 2(c) experiments on `castle`.
- `run-ex-e`: Bash script to run Exercise 2(e) experiments on `nomystery`.
- `analysis/`: Python scripts to parse logs and generate tables and plots.
- `report/`: LaTeX sources for the final report (and generated figures/tables).
- `results/`: Directory where experimental logs and processed data are stored.

## Dependencies

- C++ compiler, CMake, and GNU Make (for Fast Downward).
- Python 3 (for running Fast Downward and analysis scripts).
- Python packages: `matplotlib`, `pandas` (for plotting).
- A LaTeX distribution with `latexmk` (or adapt `report/Makefile` accordingly).

On Debian/Ubuntu, the Fast Downward dependencies can be installed with:

```bash
sudo apt install cmake g++ make python3
```

You may need to install LaTeX and Python plotting libraries separately.

## Building Fast Downward

From the repository root:

```bash
make build
```

This runs `./build.py` inside `fast-downward/` and compiles the planner.

To run the built-in projection tests for Exercise 2(a):

```bash
make test-projections
```

## Running Experiments

All experiments enforce a 60 second time limit and 2 GB memory limit using
`ulimit`, as required in the assignment.

### Exercise 2(c): Single PDB on `castle`

Run:

```bash
make exp-2c
```

This executes `run-ex-c`, which:

- For each `castle/castle-8-5-*-cards.pddl` instance and `k` in `{1000, 100000}`:
  - Uses `pdb(pattern=greedy(k))` to generate a pattern.
  - Runs the built-in `pdb` heuristic.
  - Runs the `planopt_pdb` implementation with the same pattern.
- Logs relevant statistics (`Expanded until last jump`, `Search time`,
  `Total time`) to `results/ex2c/raw.log`.

### Exercise 2(e): Canonical PDBs on `nomystery`

Run:

```bash
make exp-2e
```

This executes `run-ex-e`, which:

- For each `nomystery-opt11-strips/p0i.pddl` instance:
  - Uses a predefined pattern collection `C`.
  - Runs built-in canonical PDBs `cpdbs(manual_patterns(C))`.
  - Runs a single PDB with `pdb(pattern=greedy(1000))`.
  - Runs `planopt_cpdbs(patterns=C)`.
- Logs statistics to `results/ex2e/raw.log`.

To run all experiments:

```bash
make experiments
```

## Parsing Results and Generating Plots

After running experiments:

```bash
make tables
make plots
```

This runs the analysis scripts in `analysis/`:

- `parse_ex2c.py` and `parse_ex2e.py`:
  - Parse raw logs under `results/`.
  - Produce CSV files and LaTeX tables in `report/tables/`.
- `plot_results.py`:
  - Reads the CSV files.
  - Generates PDF plots in `report/figs/`.

## Building the Report

To build the LaTeX report (including tables and plots):

```bash
make report
```

This will:

- Ensure tables and plots are generated.
- Run `latexmk -pdf main.tex` inside `report/`.
  - The final PDF is `report/main.pdf`.

You can also build the report manually with:

```bash
cd report
make
```

## Cleaning

To remove LaTeX auxiliary files:

```bash
make clean
```

To additionally remove Fast Downward builds and experimental results:

```bash
make distclean
```

