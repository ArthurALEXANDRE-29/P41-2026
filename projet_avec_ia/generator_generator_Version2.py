#!/usr/bin/env python3
"""
Générateur de données pour le projet P41-2026.
Génère des fichiers contenant des tableaux d'entiers pour tester les algorithmes de tri.

Usage:
    python3 generator.py <taille> <type> <fichier_sortie> [seed]

Types disponibles:
    random   - tableau d'entiers aléatoires
    sorted   - tableau déjà trié (ordre croissant)
    reversed - tableau trié en ordre décroissant
    constant - tableau avec une seule valeur répétée

Exemple:
    python3 generator.py 10000 random data/random_10000.txt 42
"""

import sys
import random
import os


def generate_random(n, seed):
    rng = random.Random(seed)
    return [rng.randint(0, n * 10) for _ in range(n)]


def generate_sorted(n, seed):
    return list(range(n))


def generate_reversed(n, seed):
    return list(range(n - 1, -1, -1))


def generate_constant(n, seed):
    return [42] * n


GENERATORS = {
    "random": generate_random,
    "sorted": generate_sorted,
    "reversed": generate_reversed,
    "constant": generate_constant,
}


def main():
    if len(sys.argv) < 4:
        print(f"Usage: {sys.argv[0]} <taille> <type> <fichier_sortie> [seed]")
        print(f"Types disponibles: {', '.join(GENERATORS.keys())}")
        sys.exit(1)

    n = int(sys.argv[1])
    data_type = sys.argv[2]
    output_file = sys.argv[3]
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 42

    if data_type not in GENERATORS:
        print(f"Type inconnu: {data_type}")
        print(f"Types disponibles: {', '.join(GENERATORS.keys())}")
        sys.exit(1)

    data = GENERATORS[data_type](n, seed)

    os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else ".", exist_ok=True)

    with open(output_file, "w") as f:
        for value in data:
            f.write(f"{value}\n")

    print(f"Généré: {output_file} ({n} éléments, type={data_type}, seed={seed})")


if __name__ == "__main__":
    main()