#!/usr/bin/env python3
"""
Script de benchmark autonome — génère les données, lance les tris, produit les CSV.

Usage:
    py results/run_benchmarks.py

Stratégie par paliers (pour éviter les temps d'exécution trop longs) :
    - Petites tailles (≤ 10 000)  : Python + C, tous les tris
    - Moyennes tailles (≤ 50 000) : Python tris rapides + C tous les tris
    - Grandes tailles (≤ 500 000) : C uniquement, tris rapides
    - Tris O(n²) : Python ≤ 5 000, C ≤ 50 000

Produit dans results/ :
    resultats_bruts.csv            — toutes les mesures individuelles
    resultats_moyennes.csv         — moyennes par (langage, tri, taille, type)
    resultats_random.csv           — filtré par type de données
    resultats_sorted.csv
    resultats_reversed.csv
    resultats_constant.csv
    resultats_hypothese.csv        — filtré sur n=10000 (pour test hypothèse)
"""

import sys
import os
import time
import csv
import subprocess
import statistics

# --- Chemins ---
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "python"))
sys.path.insert(0, os.path.join(ROOT, "generator"))

from sorts import (
    insertion_sort, quick_sort, merge_sort,
    bubble_sort, selection_sort, native_sort,
)
import generator

# --- Configuration ---
SIZES = [100, 1000, 10000, 50000, 100000, 200000, 500000]
DATA_TYPES = ["random", "sorted", "reversed", "constant"]
REPEATS = 3
SEED = 42

ALL_SORTS = {
    "insertion": insertion_sort,
    "quick": quick_sort,
    "merge": merge_sort,
    "bubble": bubble_sort,
    "selection": selection_sort,
    "native": native_sort,
}

SLOW_SORTS = {"insertion", "bubble", "selection"}
FAST_SORTS = {"quick", "merge", "native"}

# Limites par langage pour les tris O(n²)
MAX_SLOW_PYTHON = 5000
MAX_SLOW_C = 50000

# Limite maximale pour Python (même tris rapides)
MAX_PYTHON = 50000

# Au-delà : C uniquement, tris rapides uniquement
MAX_C_ALL = 50000  # C fait tous les tris jusqu'à cette taille

RESULTS_DIR = os.path.join(ROOT, "results")
DATA_DIR = os.path.join(ROOT, "data")

# Détection du binaire C (.exe sous Windows)
C_BIN = os.path.join(ROOT, "c", "sort_benchmark.exe")
if not os.path.isfile(C_BIN):
    C_BIN = os.path.join(ROOT, "c", "sort_benchmark")

sys.setrecursionlimit(1000000)


def generate_data(size, data_type):
    return generator.GENERATORS[data_type](size, SEED)


def ensure_data_file(size, data_type):
    os.makedirs(DATA_DIR, exist_ok=True)
    filepath = os.path.join(DATA_DIR, f"{data_type}_{size}.txt")
    if not os.path.exists(filepath):
        data = generate_data(size, data_type)
        with open(filepath, "w") as f:
            for val in data:
                f.write(f"{val}\n")
    return filepath


def run_python_sort(sort_name, sort_fn, data):
    arr = list(data)
    start = time.perf_counter_ns()
    sort_fn(arr)
    end = time.perf_counter_ns()
    # Vérification rapide
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            print(f"  ERREUR: Python {sort_name} n'a pas trié correctement!", file=sys.stderr)
            return None
    return end - start, 0


def run_c_sort(data_file, sort_name):
    if not os.path.isfile(C_BIN):
        return None
    try:
        result = subprocess.run(
            [C_BIN, data_file, sort_name],
            capture_output=True, text=True, timeout=120
        )
        if result.returncode != 0:
            return None
        parts = result.stdout.strip().split(",")
        if len(parts) >= 5:
            return int(parts[3]), int(parts[4])
    except (subprocess.TimeoutExpired, Exception) as e:
        print(f"  C timeout/erreur: {e}", file=sys.stderr)
    return None


def should_run(sort_name, size, lang):
    """Détermine si cette combinaison (tri, taille, langage) doit être exécutée."""
    is_slow = sort_name in SLOW_SORTS

    if lang == "Python":
        if size > MAX_PYTHON:
            return False
        if is_slow and size > MAX_SLOW_PYTHON:
            return False
        return True

    if lang == "C":
        if is_slow and size > MAX_SLOW_C:
            return False
        return True

    return False


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    all_results = []

    c_available = os.path.isfile(C_BIN)
    if not c_available:
        print(f"[WARN] Binaire C non trouvé ({C_BIN}), tris C ignorés.")
        print(f"       Compiler: cd c && gcc -Wall -O0 -std=c11 -o sort_benchmark.exe main.c sorts.c -lpsapi")

    # --- Compter le nombre total de tâches ---
    total = 0
    for size in SIZES:
        for data_type in DATA_TYPES:
            for sort_name in ALL_SORTS:
                if should_run(sort_name, size, "Python"):
                    total += REPEATS
                if c_available and should_run(sort_name, size, "C"):
                    total += REPEATS
    done = 0

    print(f"=== Benchmarks : {total} runs ({len(SIZES)} tailles × {len(DATA_TYPES)} types) ===")
    print(f"    Python : tris rapides <= {MAX_PYTHON:,}, tris O(n2) <= {MAX_SLOW_PYTHON:,}")
    print(f"    C      : tris rapides <= {max(SIZES):,}, tris O(n2) <= {MAX_SLOW_C:,}")
    print()

    start_total = time.perf_counter()

    for size in SIZES:
        for data_type in DATA_TYPES:
            data_file = ensure_data_file(size, data_type)
            base_data = generate_data(size, data_type)

            for sort_name, sort_fn in ALL_SORTS.items():
                # --- Python ---
                if should_run(sort_name, size, "Python"):
                    for rep in range(REPEATS):
                        done += 1
                        print(f"\r  [{done}/{total}] Py  {sort_name:10s} {data_type:10s} n={size:<7d} rep={rep+1}", end="", flush=True)
                        result = run_python_sort(sort_name, sort_fn, base_data)
                        if result:
                            all_results.append({
                                "langage": "Python", "tri": sort_name,
                                "taille": size, "type": data_type,
                                "temps_ns": result[0], "memoire_kb": result[1],
                            })

                # --- C ---
                if c_available and should_run(sort_name, size, "C"):
                    for rep in range(REPEATS):
                        done += 1
                        print(f"\r  [{done}/{total}] C   {sort_name:10s} {data_type:10s} n={size:<7d} rep={rep+1}", end="", flush=True)
                        c_result = run_c_sort(data_file, sort_name)
                        if c_result:
                            all_results.append({
                                "langage": "C", "tri": sort_name,
                                "taille": size, "type": data_type,
                                "temps_ns": c_result[0], "memoire_kb": c_result[1],
                            })

    elapsed = time.perf_counter() - start_total
    print(f"\n\n  Temps total : {elapsed:.1f}s")

    # --- Écriture des CSV ---
    fieldnames = ["langage", "tri", "taille", "type", "temps_ns", "memoire_kb"]

    bruts_path = os.path.join(RESULTS_DIR, "resultats_bruts.csv")
    with open(bruts_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_results)
    print(f"\n[OK] {bruts_path} ({len(all_results)} lignes)")

    # Moyennes
    groups = {}
    for r in all_results:
        key = (r["langage"], r["tri"], r["taille"], r["type"])
        groups.setdefault(key, []).append(r["temps_ns"])

    moyennes = []
    for (lang, tri, taille, dtype), times in sorted(groups.items()):
        moyennes.append({
            "langage": lang,
            "tri": tri,
            "taille": taille,
            "type": dtype,
            "temps_ns_moy": int(statistics.mean(times)),
            "temps_ms_moy": round(statistics.mean(times) / 1_000_000, 3),
        })

    moy_fields = ["langage", "tri", "taille", "type", "temps_ns_moy", "temps_ms_moy"]
    moy_path = os.path.join(RESULTS_DIR, "resultats_moyennes.csv")
    with open(moy_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=moy_fields)
        writer.writeheader()
        writer.writerows(moyennes)
    print(f"[OK] {moy_path} ({len(moyennes)} lignes)")

    # CSV par type de données
    for dtype in DATA_TYPES:
        filtered = [r for r in moyennes if r["type"] == dtype]
        path = os.path.join(RESULTS_DIR, f"resultats_{dtype}.csv")
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=moy_fields)
            writer.writeheader()
            writer.writerows(filtered)
        print(f"[OK] {path} ({len(filtered)} lignes)")

    # Hypothèse (n=10000)
    hypo = [r for r in moyennes if r["taille"] == 10000]
    hypo_path = os.path.join(RESULTS_DIR, "resultats_hypothese.csv")
    with open(hypo_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=moy_fields)
        writer.writeheader()
        writer.writerows(hypo)
    print(f"[OK] {hypo_path} ({len(hypo)} lignes)")

    print("\n=== Terminé ! ===")


if __name__ == "__main__":
    main()
