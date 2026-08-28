---
sidebar_position: 1
slug: /
---

# Overview

This website documents the second GoIT Algorithms 2 homework and its greedy and
dynamic-programming tasks.

## Stack

- `uv` manages the Python environment and dependencies
- `coverage` measures Python branch coverage
- Sphinx generates the Python API reference from docstrings
- Docusaurus provides the main documentation site
- `pnpm` manages the Docusaurus workspace

## Commands

Sync Python dependencies:

```bash
uv --cache-dir .uv-cache sync --group dev --group docs
```

Run the Python overview CLI:

```bash
uv --cache-dir .uv-cache run python main.py
```

Run tests:

```bash
uv --cache-dir .uv-cache run python -m unittest discover -s tests -q
```

Measure test coverage:

```bash
uv --cache-dir .uv-cache run --group dev python -m coverage run -m unittest discover -s tests -q
uv --cache-dir .uv-cache run --group dev python -m coverage report -m
```

## Tasks

- Task 1 greedily schedules priority-aware 3D-print jobs in valid batches.
- Task 2 solves rod cutting through memoization and tabulation.
