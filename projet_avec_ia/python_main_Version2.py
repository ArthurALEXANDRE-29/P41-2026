#!/usr/bin/env python3
"""
Programme principal pour mesurer les performances des tris en Python.

Usage:
    python3 main.py <fichier_données> <nom_tri>
"""

import sys
import time
import tracemalloc
from sorts import (
    insertion_sort,
    quick_sort,
    merge_sort,
    bubble_sort,
    selection_sort,
    native_sort,
)

SORTS = {
    "insertion": insertion_sort,
    "quick": quick_sort,
    "merge": merge_sort,
    "bubble": bubble_sort,
    "selection": selection_sort,
    "native": native_sort,
}

# Augmenter la limite de récursion pour quicksort/mergesort sur grands tableaux
sys.setrecursionlimit(1000000)


def read_data(filename):
    with open(filename, "r") as f:
        return [int(line.strip()) for line in f if line.strip()]


def is_sorted(arr):
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            return False
    return True


def main():
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <fichier_données> <nom_tri>", file=sys.stderr)
        print(f"Tris disponibles: {', '.join(SORTS.keys())}", file=sys.stderr)
        sys.exit(1)

    data_file = sys.argv[1]
    sort_name = sys.argv[2]

    if sort_name not in SORTS:
        print(f"Tri inconnu: {sort_name}", file=sys.stderr)
        sys.exit(1)

    arr = read_data(data_file)
    n = len(arr)

    sort_fn = SORTS[sort_name]

    # Mesure mémoire avec tracemalloc
    tracemalloc.start()

    # Mesure du temps
    start_time = time.perf_counter_ns()
    sort_fn(arr)
    end_time = time.perf_counter_ns()

    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    time_ns = end_time - start_time
    memory_kb = peak_memory // 1024

    if not is_sorted(arr):
        print(f"ERREUR: le tableau n'est pas trié après {sort_name}!", file=sys.stderr)
        sys.exit(1)

    # Sortie CSV: langage,tri,taille,temps_ns,memoire_kb
    print(f"Python,{sort_name},{n},{time_ns},{memory_kb}")


if __name__ == "__main__":
    main()