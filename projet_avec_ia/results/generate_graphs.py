#!/usr/bin/env python3
"""
Génère les graphiques de comparaison des performances à partir du fichier results.csv.

Usage:
    python3 generate_graphs.py <results.csv> <output_dir>
"""

import sys
import os
import csv
import matplotlib.pyplot as plt
from collections import defaultdict


def read_results(filename):
    """Lit le fichier CSV et retourne les données structurées."""
    data = []
    with open(filename, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 5:
                continue
            # Ignorer l'en-tête si présent
            if row[0] == "langage":
                continue
            lang = row[0].strip()
            sort_name = row[1].strip()
            size = int(row[2].strip())
            time_ns = int(row[3].strip())
            memory_kb = int(row[4].strip())
            data.append({
                "lang": lang,
                "sort": sort_name,
                "size": size,
                "time_ns": time_ns,
                "memory_kb": memory_kb,
            })
    return data


def aggregate_data(data):
    """Agrège les données par (langage, tri, taille) en faisant la moyenne des répétitions."""
    groups = defaultdict(list)
    for entry in data:
        key = (entry["lang"], entry["sort"], entry["size"])
        groups[key].append(entry)

    aggregated = []
    for key, entries in groups.items():
        avg_time = sum(e["time_ns"] for e in entries) / len(entries)
        avg_memory = sum(e["memory_kb"] for e in entries) / len(entries)
        aggregated.append({
            "lang": key[0],
            "sort": key[1],
            "size": key[2],
            "time_ns": avg_time,
            "memory_kb": avg_memory,
        })
    return aggregated


def plot_time(data, output_dir):
    """Génère le graphique des temps d'exécution."""
    fig, ax = plt.subplots(figsize=(14, 8))

    # Grouper par (langage, tri)
    series = defaultdict(lambda: {"sizes": [], "times": []})
    for entry in data:
        key = f"{entry['lang']} - {entry['sort']}"
        series[key]["sizes"].append(entry["size"])
        series[key]["times"].append(entry["time_ns"] / 1_000_000)  # Convertir en ms

    # Trier chaque série par taille
    for key in series:
        paired = sorted(zip(series[key]["sizes"], series[key]["times"]))
        series[key]["sizes"] = [p[0] for p in paired]
        series[key]["times"] = [p[1] for p in paired]

    # Styles pour les langages
    lang_styles = {"C": "-", "Java": "--", "Python": ":"}
    sort_colors = {
        "insertion": "#e74c3c",
        "quick": "#2ecc71",
        "merge": "#3498db",
        "bubble": "#e67e22",
        "selection": "#9b59b6",
        "native": "#1abc9c",
    }

    for key, values in sorted(series.items()):
        lang, sort_name = key.split(" - ")
        style = lang_styles.get(lang, "-")
        color = sort_colors.get(sort_name, "#333333")
        ax.plot(values["sizes"], values["times"],
                linestyle=style, color=color, marker="o", markersize=4,
                label=key, linewidth=1.5)

    ax.set_xlabel("Taille du tableau (n)", fontsize=12)
    ax.set_ylabel("Temps d'exécution (ms)", fontsize=12)
    ax.set_title("Comparaison des temps d'exécution des algorithmes de tri", fontsize=14)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=8)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "time_comparison.png"), dpi=150)
    plt.close()
    print(f"Graphique temps sauvegardé: {output_dir}/time_comparison.png")


def plot_memory(data, output_dir):
    """Génère le graphique de la consommation mémoire."""
    fig, ax = plt.subplots(figsize=(14, 8))

    series = defaultdict(lambda: {"sizes": [], "memory": []})
    for entry in data:
        key = f"{entry['lang']} - {entry['sort']}"
        series[key]["sizes"].append(entry["size"])
        series[key]["memory"].append(entry["memory_kb"])

    for key in series:
        paired = sorted(zip(series[key]["sizes"], series[key]["memory"]))
        series[key]["sizes"] = [p[0] for p in paired]
        series[key]["memory"] = [p[1] for p in paired]

    lang_styles = {"C": "-", "Java": "--", "Python": ":"}
    sort_colors = {
        "insertion": "#e74c3c",
        "quick": "#2ecc71",
        "merge": "#3498db",
        "bubble": "#e67e22",
        "selection": "#9b59b6",
        "native": "#1abc9c",
    }

    for key, values in sorted(series.items()):
        lang, sort_name = key.split(" - ")
        style = lang_styles.get(lang, "-")
        color = sort_colors.get(sort_name, "#333333")
        ax.plot(values["sizes"], values["memory"],
                linestyle=style, color=color, marker="o", markersize=4,
                label=key, linewidth=1.5)

    ax.set_xlabel("Taille du tableau (n)", fontsize=12)
    ax.set_ylabel("Mémoire utilisée (Ko)", fontsize=12)
    ax.set_title("Comparaison de la consommation mémoire des algorithmes de tri", fontsize=14)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=8)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "memory_comparison.png"), dpi=150)
    plt.close()
    print(f"Graphique mémoire sauvegardé: {output_dir}/memory_comparison.png")


def main():
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <results.csv> <output_dir>")
        sys.exit(1)

    results_file = sys.argv[1]
    output_dir = sys.argv[2]

    os.makedirs(output_dir, exist_ok=True)

    data = read_results(results_file)
    if not data:
        print("Aucune donnée trouvée dans le fichier CSV.")
        sys.exit(1)

    aggregated = aggregate_data(data)
    plot_time(aggregated, output_dir)
    plot_memory(aggregated, output_dir)


if __name__ == "__main__":
    main()