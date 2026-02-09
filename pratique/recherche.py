#!/usr/bin/python3

import random
import argparse

# 
def genere_tableau(n, m):
    """
    Génère un tableau n entiers aléatoires entre 0 et m
    :param n: nombre d'entiers
    :param max: valeur maximale des entiers
    """
    return [random.randint(0, m) for i in range(n)]


# Recherche séquentielle d'un élément dans un tableau
def rechercheNaive(tab, x):
    """
    Recherche séquentielle d'un élément dans un tableau
    :param tab: tableau d'entiers
    :param x: entier à rechercher
    """
    trouve = False
    for i in range(len(tab)):
        if tab[i] == x:
            trouve = True
    return trouve

# Recherche séquentielle d'un élément dans un tableau
def rechercheRapide(tab, x):
    """
    Recherche séquentielle d'un élément dans un tableau
    :param tab: tableau d'entiers
    :param x: entier à rechercher
    """
    for i in range(len(tab)):
        if tab[i] == x:
            return True
    return False


# Main 
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("algo", help="Algorithme de recherche à utiliser (Naive ou Rapide)", type=str)
    parser.add_argument("n", help="Taille du tableau", type=int)
    parser.add_argument("m", help="Valeur maximale des entiers", type=int)
    args = parser.parse_args()

    # Génère un tableau de taille n
    tab = genere_tableau(args.n, args.m)
    # print(tab)

    # Recherche d'un élément aléatoire
    x = random.randint(0, args.m)
    # print("Recherche de l'élément", x, "avec l'algorithme", args.algo)
    for nxp in range(300):
        if args.algo == "Naive":
            rechercheNaive(tab, x)
        if args.algo == "Rapide":
            rechercheRapide(tab, x)
        if args.algo not in ["Naive", "Rapide"]:
            print("Algorithme inconnu")

# Appel de la fonction main
if __name__ == "__main__":
    main()