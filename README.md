# goit-algo2-hw-02

This repository follows the structure of `goit-algo-fp` and
`goit-algo2-hw-01` and completes both tasks from the second GoIT Algorithms 2
homework on greedy algorithms and dynamic programming:

- Task 1: optimize a priority-aware queue of jobs for a 3D printer
- Task 2: maximize rod-cutting profit with memoization and tabulation

## Requirements

- Python `3.11` or newer
- [`uv`](https://docs.astral.sh/uv/) for the Python environment
- Node.js `20` or newer
- `pnpm` `10.12.2` (the version declared in `package.json`)

The algorithms use only the Python standard library. The `dev` and `docs`
dependency groups add coverage measurement and Sphinx documentation.

## Quick Start

Install all dependencies, run the tests, and launch the overview CLI:

```bash
pnpm install
pnpm run setup:python
pnpm test
pnpm start
```

## Project Structure

```text
goit-algo2-hw-02/
├── main.py
├── pyproject.toml
├── package.json
├── uv.lock
├── pnpm-lock.yaml
├── pnpm-workspace.yaml
├── README.md
├── goit_algo2_hw_02/
│   ├── __init__.py
│   ├── cli.py
│   ├── task_01.py
│   └── task_02.py
├── sphinx/
│   ├── conf.py
│   ├── index.rst
│   ├── api.rst
│   ├── _templates/
│   └── _static/
├── tests/
│   ├── test_package_exports.py
│   ├── test_task_01.py
│   └── test_task_02.py
└── website/
    ├── docs/
    ├── src/
    ├── docusaurus.config.js
    ├── package.json
    └── sidebars.js
```

## Task 1: 3D-Printer Queue Optimization

The function `optimize_printing(print_jobs, constraints)` in
[`goit_algo2_hw_02/task_01.py`](goit_algo2_hw_02/task_01.py) applies a greedy
strategy:

1. Convert and validate jobs and printer limits with `dataclass` structures.
2. Stably sort the jobs by priority (`1` is highest and `3` is lowest).
3. Add jobs to the current batch until the next job would exceed the maximum
   volume or maximum item count.
4. Add the slowest model's time for each simultaneous batch.

```python
from goit_algo2_hw_02 import optimize_printing

jobs = [
    {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
    {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
    {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
]
constraints = {"max_volume": 300, "max_items": 2}

print(optimize_printing(jobs, constraints))
# {'print_order': ['M2', 'M1', 'M3'], 'total_time': 270}
```

Run the standalone demo:

```bash
uv --cache-dir .uv-cache run python -m goit_algo2_hw_02.task_01
```

Pass custom jobs as JSON:

```bash
uv --cache-dir .uv-cache run python -m goit_algo2_hw_02.task_01 \
  --jobs-json '[{"id":"A","volume":10,"priority":1,"print_time":25}]' \
  --max-volume 100 \
  --max-items 2
```

### Task 1 Conclusions

- A stable priority sort ensures that urgent academic work is processed first
  while preserving the request order among jobs with equal priority.
- Every batch respects both the total-volume and model-count constraints.
- Simultaneous models contribute only the maximum individual print time to the
  batch duration.
- Sorting costs `O(n log n)` time; the greedy batching pass costs `O(n)` time.
- The implementation uses `O(n)` auxiliary space and leaves all inputs intact.
- Invalid priorities, duplicate IDs, impossible jobs, non-positive values, and
  incomplete inputs are rejected with clear exceptions.

## Task 2: Rod Cutting

The functions `rod_cutting_memo(length, prices)` and
`rod_cutting_table(length, prices)` in
[`goit_algo2_hw_02/task_02.py`](goit_algo2_hw_02/task_02.py) solve the same
optimization problem through two dynamic-programming strategies.

```python
from goit_algo2_hw_02 import rod_cutting_memo, rod_cutting_table

prices = [2, 5, 7, 8, 10]

print(rod_cutting_memo(5, prices))
# {'max_profit': 12, 'cuts': [1, 2, 2], 'number_of_cuts': 2}

print(rod_cutting_table(5, prices))
# {'max_profit': 12, 'cuts': [2, 2, 1], 'number_of_cuts': 2}
```

Run the standalone demo:

```bash
uv --cache-dir .uv-cache run python -m goit_algo2_hw_02.task_02
```

Pass a custom rod length and price table:

```bash
uv --cache-dir .uv-cache run python -m goit_algo2_hw_02.task_02 \
  --length 4 \
  --prices 3 5 6 7
```

### Task 2 Conclusions

- Memoization solves the problem top-down and caches every remaining rod
  length, preventing repeated recursive work.
- Tabulation treats the problem as an unbounded knapsack and fills profit states
  bottom-up while remembering the final piece used by each state.
- Both methods return maximum profit, the selected piece lengths, and the number
  of physical cuts (`len(cuts) - 1`).
- Both methods run in `O(n²)` time and require `O(n)` dynamic-programming space.
- Strict tie handling makes the results deterministic and reproduces the two
  cut orders shown in the assignment.
- Non-positive lengths or prices, wrong types, empty price tables, and mismatched
  length/price counts are rejected before computation.

## Assignment Scenarios

The automated suite covers every required scenario from the assignment.

| Scenario | Expected result |
| --- | --- |
| Same-priority print jobs | order `M1, M2, M3`; `270` minutes |
| Mixed-priority print jobs | order `M2, M1, M3`; `270` minutes |
| Combined volume exceeds a batch | order `M1, M2, M3`; `450` minutes |
| Rod length `5`, prices `2, 5, 7, 8, 10` | profit `12`; `2` cuts |
| Rod length `3`, prices `1, 3, 8` | profit `8`; no cuts |
| Rod length `4`, prices `3, 5, 6, 7` | profit `12`; three cuts |

Additional tests cover empty queues, stable ordering, floating-point capacity,
item limits, malformed input, duplicate IDs, impossible jobs, reconstruction
invariants, package exports, and all CLI entry points.

## Run

The main Python workflow uses `uv`.

Install the environment:

```bash
uv --cache-dir .uv-cache sync --group dev --group docs
```

Equivalent `pnpm` wrapper:

```bash
pnpm run setup:python
```

Run the overview CLI:

```bash
uv --cache-dir .uv-cache run python main.py
```

Optional `pnpm` wrapper:

```bash
pnpm start
```

Use `--help` with either task module to see all available arguments.

## Tests

Run the test suite:

```bash
uv --cache-dir .uv-cache run python -m unittest discover -s tests -q
```

Optional `pnpm` wrapper:

```bash
pnpm test
```

Run tests with branch coverage:

```bash
uv --cache-dir .uv-cache run --group dev python -m coverage run -m unittest discover -s tests -q
uv --cache-dir .uv-cache run --group dev python -m coverage report -m
```

Run the same complete coverage workflow through `pnpm`:

```bash
pnpm coverage
```

## Documentation

The documentation setup mirrors both reference repositories:

- Sphinx generates API reference pages from Python docstrings
- Docusaurus contains the assignment overview and task notes
- `pnpm` manages the documentation website

Install both the JavaScript and Python documentation dependencies:

```bash
pnpm install
pnpm run setup:python
```

Generate only the Sphinx API reference in `website/static/python-api`:

```bash
pnpm docs:api
```

Start the Docusaurus development server. This regenerates the Sphinx API first
and then starts the site with live reload:

```bash
pnpm docs:start
```

Create an optimized production build in `website/build`:

```bash
pnpm docs:build
```

Preview the existing production build locally:

```bash
pnpm docs:serve
```

Generated documentation directories are intentionally excluded from Git.

## pnpm Command Reference

| Command | Purpose |
| --- | --- |
| `pnpm run setup:python` | Synchronize the `dev` and `docs` Python groups |
| `pnpm start` | Run the overview Python CLI |
| `pnpm test` | Run all unit tests |
| `pnpm coverage:run` | Execute tests and collect branch coverage |
| `pnpm coverage:report` | Print the most recently collected coverage report |
| `pnpm coverage` | Collect and print coverage in one command |
| `pnpm docs:api` | Generate the Sphinx API reference |
| `pnpm docs:start` | Generate the API and start the documentation dev server |
| `pnpm docs:build` | Generate the API and build the production site |
| `pnpm docs:serve` | Serve the existing production site locally |

The `preinstall` script prevents accidental installation with npm or Yarn; use
`pnpm install` for this workspace.
