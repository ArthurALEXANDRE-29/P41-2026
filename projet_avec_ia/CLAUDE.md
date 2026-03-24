# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Sorting algorithm benchmarking project (P41-2026) that compares 6 sorting algorithms across 3 languages (C, Java, Python). Measures execution time (ns) and memory (KB) across multiple data sizes and types, then generates comparison graphs and a hypothesis test.

## Build & Run Commands

```bash
make all          # Full pipeline: compile, generate data, run benchmarks, graphs, hypothesis
make compile      # Compile C (gcc -O0) and Java only
make generate     # Generate test data files in data/
make run          # Run all benchmarks (outputs to results/results.csv)
make graphs       # Generate comparison graphs (requires matplotlib)
make hypothesis   # Run hypothesis test (requires matplotlib, numpy)
make clean        # Remove all generated files
```

Individual language builds:
```bash
make -C c         # Compile C → c/sort_benchmark
make -C java      # Compile Java → java/*.class
```

Running a single benchmark:
```bash
./c/sort_benchmark data/random_10000.txt quick
cd java && java Main ../data/random_10000.txt quick
python3 python/main.py data/random_10000.txt quick
```

Output format (CSV to stdout): `langage,tri,taille,temps_ns,memoire_kb`

## Architecture

- **Sorting algorithms** are implemented identically in 3 languages with the same interface:
  - `c/sorts.c` + `c/sorts.h` — C implementations
  - `java/Sorts.java` — Java implementations
  - `python/sorts.py` — Python implementations
- **Benchmark harnesses** (`c/main.c`, `java/Main.java`, `python/main.py`) — read a data file, run a named sort, output one CSV line with timing and memory
- **`generator/generator.py`** — generates test data files (random, sorted, reversed, constant) with a fixed seed (42)
- **`results/generate_graphs.py`** — reads `results/results.csv`, produces time and memory comparison plots
- **`hypothesis/hypothesis.py`** — tests whether data type affects sorting performance (n=10000, Python sorts only), imports from `python/sorts.py` and `generator/generator.py`

## Key Details

- Sort names used everywhere: `insertion`, `quick`, `merge`, `bubble`, `selection`, `native`
- O(n²) sorts (`insertion`, `bubble`, `selection`) are skipped for sizes > 10000 in the Makefile
- C is compiled with `-O0` (no optimization) intentionally for fair benchmarking
- Quicksort uses median-of-three pivot strategy in all languages
- Python quicksort is iterative (stack-based) to avoid recursion limits
- Each benchmark combination runs 5 repetitions; graphs show averaged results
- Python dependencies: `matplotlib`, `numpy` (for graphs/hypothesis only)
