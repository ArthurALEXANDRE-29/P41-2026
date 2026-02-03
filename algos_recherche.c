#include <stdbool.h>
#include <stddef.h>
#include <stdlib.h>
#include <time.h>





// Creation de tableau
int* creer_tableau_rand(size_t n){
    int* tab = malloc(n * sizeof(int));
    if (tab == NULL) return NULL;
    for(size_t i = 0; i < n; i++){
        tab[i] = rand() % 100; // valeurs entre 0 et 99
    }
    return tab;
}

// longueur tab
size_t longueur(int tab){
    return sizeof(tab) / sizeof(tab[0]);
}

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



// recherche rapide
bool recherche_rapide(int tab, int v){
    size_t n = longueur(tab);
    bool res = false;
    for(size_t i = 0; i < n; i++):
        if (tab[i] == v: res = true){
            res = true;
            return res;
        }
    return res;
}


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