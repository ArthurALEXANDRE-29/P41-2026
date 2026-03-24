# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Sorting algorithm benchmarking project (P41-2026) comparing 6 sorting algorithms across 3 languages (C, Java, Python). Measures execution time (ns) and memory (KB) across multiple data sizes and types. Results CSV is designed for analysis in RStudio.

## Build & Run Commands

```bash
make all          # Full pipeline: compile, generate data, run benchmarks, hypothesis
make compile      # Compile C (gcc -O0) and Java only
make generate     # Generate test data files in data/
make run          # Run all benchmarks (outputs to results/results.csv)
make hypothesis   # Run hypothesis test (requires matplotlib, numpy)
make clean        # Remove all generated files
```

Individual language builds:
```bash
make -C c         # Compile C → c/sort_benchmark(.exe on Windows)
make -C java      # Compile Java → java/*.class
```

Running a single benchmark:
```bash
./c/sort_benchmark data/random_10000.txt quick       # Linux/macOS
c/sort_benchmark.exe data/random_10000.txt quick      # Windows
cd java && java Main ../data/random_10000.txt quick
python3 python/main.py data/random_10000.txt quick
```

Output format (CSV to stdout): `langage,algo,n,temps_ns,memoire_kb`

## Architecture

- **Sorting algorithms** implemented identically in 3 languages with the same interface:
  - `c/sorts.c` + `c/sorts.h` — C implementations
  - `java/Sorts.java` — Java implementations
  - `python/sorts.py` — Python implementations
- **Benchmark harnesses** (`c/main.c`, `java/Main.java`, `python/main.py`) — read a data file, run a named sort, output one CSV line with timing and memory. Each harness verifies the array is sorted after the sort completes.
- **`generator/generator.py`** — generates test data files (random, sorted, reversed, constant) with a fixed seed (42)
- **`hypothesis/hypothesis.py`** — tests whether data type affects sorting performance (n=10000, Python sorts only), imports from `python/sorts.py` and `generator/generator.py`

## Key Details

- Sort names used everywhere: `insertion`, `quick`, `merge`, `bubble`, `selection`, `native`
- SIZES: `100 1000 10000 100000 500000 1000000` — large range to show O(NlogN) vs O(N²) curves
- O(n²) sorts (`insertion`, `bubble`, `selection`) are skipped for sizes > MAX_SLOW (10000) in the Makefile
- C is compiled with `-O0` (no optimization) intentionally for fair benchmarking
- Quicksort uses **3-way partitioning (Dutch National Flag)** + median-of-three in all languages — handles constant/duplicate arrays in O(n)
- Python & Java quicksort are iterative (stack-based) to avoid recursion limits / stack overflow on large arrays
- Merge sort skips fusion when `arr[mid] <= arr[mid+1]` (already sorted optimization) in all languages
- Bubble sort uses last-swap index optimization (not just a boolean flag) in all languages
- Each benchmark combination runs 5 repetitions; results CSV intended for RStudio analysis
- Python dependencies: `matplotlib`, `numpy` (for hypothesis only)

## Windows Compatibility

- `c/Makefile` detects `$(OS) == Windows_NT` to produce `.exe` and link `-lpsapi` instead of `-lm`
- `c/main.c` uses `#ifdef _WIN32` for `QueryPerformanceCounter` (timing) and `GetProcessMemoryInfo` (memory) instead of POSIX `clock_gettime` / `getrusage`
- The root Makefile also detects Windows to set `C_BIN` to `sort_benchmark.exe`
- Java may not be available (`javac` not found) — the Makefile will error on `make compile` if JDK is missing; C and Python work independently
