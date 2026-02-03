#include <stdbool.h>
#include <stddef.h>
#include <stdlib.h>
#include <time.h>

// Complexité algo = O(n);
// Meilleur cas: O(1)
// Pire cas: O(n)
// Cas moyen: O(n)
// Recherche naïve
bool recherche(tab, v){
  size_t n = longueur(tab);
  bool res = false;
  for(size_t i = 0; i < n; i++):
    if (tab[i] == v: res = true){
        res = true;
    }
  return res;
}

// Pour l'algorithme de recherche rapide
// Complexité: 
// Meilleur cas: O(1)
// Pire cas: O(n)
// Cas moyen: O(n)
// nb_cas_tot = m**n
// nb_cas_meilleur = m**(n-1)
// nb_cas_pire = (m-1)**n

// recherche rapide
bool recherche_rapide(int tab, int v){
    size_t n = longueur(tab);
    for(size_t i = 0; i < n; i++):
        if (tab[i] == v){
            return true;
        }
    return false;
}

// Complexité algo = log(2)(n);
// Meilleur cas: O(1)
// Pire cas: O(log(n))
// Cas moyen: O(log(n))
// recherche dochotomique
bool recherche_dichotomique(int tab, int v){
    size_t n = longueur(tab);
    size_t gauche = 0;
    size_t droit = 0;
    bool res = false;
    while (gauche <= droit){
        size_t milieu = (gauche + droit) / 2;
        if (tab[milieu] == v){
            res = true;
            return res;
        }
        else if (tab[milieu] < v){
            gauche = milieu + 1;
        }
        else{
            droit = milieu - 1;
        }
    }
}