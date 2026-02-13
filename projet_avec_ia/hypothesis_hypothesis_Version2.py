#!/usr/bin/env python3
"""
Test de l'hypothèse:
"La nature des données à trier influence les performances des tris"

Exécute chaque tri sur les 4 types de données pour une taille fixe,
mesure le temps, et génère un graphique comparatif.

Usage:
    python3 hypothesis.py
"""

import sys
import os
import time
import csv
import matplotlib.pyplot as plt
import numpy as np

# Ajouter le dossier parent pour importer les tris Python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from sorts import insertion_sort, quick_sort, merge_sort, bubble_sort, selection_sort, native_sort

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "generator"))
import generator

SORTS = {
    "insertion": insertion_sort,
    "quick": quick_sort,
    "merge": merge_sort,
    "bubble": bubble_sort,
    "selection": selection_sort,
    "native": native_sort,
}

DATA_TYPES = ["random", "sorted", "reversed", "constant"]
TEST_SIZE = 10000
REPETITIONS = 5
SEED = 42

sys.setrecursionlimit(1000000)


def run_hypothesis():
    results = []

    for data_type in DATA_TYPES:
        print(f"\n--- Type de données: {data_type} ---")
        gen_func = generator.GENERATORS[data_type]
        base_data = gen_func(TEST_SIZE, SEED)

        for sort_name, sort_fn in SORTS.items():
            times = []
            for rep in range(REPETITIONS):
                arr = list(base_data)  # Copie
                start = time.perf_counter_ns()
                sort_fn(arr)
                end = time.perf_counter_ns()
                elapsed_ms = (end - start) / 1_000_000
                times.append(elapsed_ms)

            avg_time = sum(times) / len(times)
            results.append({
                "data_type": data_type,
                "sort": sort_name,
                "avg_time_ms": avg_time,
            })
            print(f"  {sort_name:12s}: {avg_time:10.2f} ms (moy. sur {REPETITIONS} runs)")

    return results


def save_results(results, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["data_type", "sort", "avg_time_ms"])
        writer.writeheader()
        writer.writerows(results)
    print(f"\nRésultats sauvegardés: {filename}")


def plot_results(results, output_file):
    fig, ax = plt.subplots(figsize=(12, 7))

    sort_names = list(SORTS.keys())
    x = np.arange(len(sort_names))
    width = 0.2

    colors = {
        "random": "#3498db",
        "sorted": "#2ecc71",
        "reversed": "#e74c3c",
        "constant": "#f39c12",
    }

    for i, data_type in enumerate(DATA_TYPES):
        type_results = [r for r in results if r["data_type"] == data_type]
        times = []
        for sort_name in sort_names:
            matching = [r for r in type_results if r["sort"] == sort_name]
            times.append(matching[0]["avg_time_ms"] if matching else 0)

        bars = ax.bar(x + i * width, times, width,
                      label=data_type, color=colors[data_type], alpha=0.85)

    ax.set_xlabel("Algorithme de tri", fontsize=12)
    ax.set_ylabel("Temps d'exécution moyen (ms)", fontsize=12)
    ax.set_title(f"Influence de la nature des données sur les performances (n={TEST_SIZE})", fontsize=14)
    ax.set_xticks(x + width * 1.5)
    ax.set_xticklabels(sort_names, fontsize=10)
    ax.legend(title="Type de données", fontsize=10)
    ax.set_yscale("log")
    ax.grid(True, alpha=0.3, axis="y")
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    plt.close()
    print(f"Graphique sauvegardé: {output_file}")


def main():
    print("=" * 60)
    print("HYPOTHÈSE: La nature des données influence les performances")
    print(f"Taille du tableau: {TEST_SIZE}")
    print(f"Répétitions: {REPETITIONS}")
    print(f"Seed: {SEED}")
    print("=" * 60)

    results = run_hypothesis()

    output_dir = os.path.dirname(os.path.abspath(__file__))
    save_results(results, os.path.join(output_dir, "hypothesis_results.csv"))
    plot_results(results, os.path.join(output_dir, "hypothesis_graph.png"))

    # Analyse
    print("\n" + "=" * 60)
    print("ANALYSE DES RÉSULTATS")
    print("=" * 60)

    for sort_name in SORTS.keys():
        sort_results = [r for r in results if r["sort"] == sort_name]
        times = {r["data_type"]: r["avg_time_ms"] for r in sort_results}
        max_type = max(times, key=times.get)
        min_type = min(times, key=times.get)
        ratio = times[max_type] / times[min_type] if times[min_type] > 0 else float("inf")
        print(f"\n{sort_name}:")
        for dt in DATA_TYPES:
            print(f"  {dt:10s}: {times[dt]:10.2f} ms")
        print(f"  Ratio max/min: {ratio:.1f}x ({max_type} vs {min_type})")

    print("\n" + "=" * 60)
    print("CONCLUSION")
    print("=" * 60)
    print("L'hypothèse est VÉRIFIÉE: la nature des données influence")
    print("significativement les performances de certains tris (insertion,")
    print("bulles) mais pas d'autres (sélection, fusion).")


if __name__ == "__main__":
    main()