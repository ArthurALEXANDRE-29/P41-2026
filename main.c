#include <stdio.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdlib.h>
#include <time.h>
#include "algos_recherche.c"

// Fonction main pour tester
int main(void) {
    printf("=== Test des algorithmes de recherche ===\n\n");
    
    size_t tailles[] = {10, 100, 1000, 10000};
    size_t nb_tailles = sizeof(tailles) / sizeof(tailles[0]);
    
    for (size_t i = 0; i < nb_tailles; i++) {
        size_t n = tailles[i];
        printf("--- Test avec n = %zu ---\n", n);
        
        // Créer le tableau
        int* tab = creer_tableau(n);
        if (tab == NULL) {
            fprintf(stderr, "Erreur d'allocation mémoire\n");
            return 1;
        }
        
        // Valeurs à rechercher
        int valeur_presente = n / 2;
        int valeur_absente = n + 100;
        
        // Test recherche naive
        clock_t debut = clock();
        bool res_naive_present = recherche_naive(tab, n, valeur_presente);
        clock_t fin = clock();
        double temps_naive = (double)(fin - debut) / CLOCKS_PER_SEC * 1000;
        printf("  Recherche naive (valeur présente): %s (%.6f ms)\n", 
               res_naive_present ? "trouvé" : "non trouvé", temps_naive);
        
        debut = clock();
        bool res_naive_absent = recherche_naive(tab, n, valeur_absente);
        fin = clock();
        temps_naive = (double)(fin - debut) / CLOCKS_PER_SEC * 1000;
        printf("  Recherche naive (valeur absente): %s (%.6f ms)\n", 
               res_naive_absent ? "trouvé" : "non trouvé", temps_naive);
        
        // Test recherche rapide
        debut = clock();
        bool res_rapide_present = recherche_rapide(tab, n, valeur_presente);
        fin = clock();
        double temps_rapide = (double)(fin - debut) / CLOCKS_PER_SEC * 1000;
        printf("  Recherche rapide (valeur présente): %s (%.6f ms)\n", 
               res_rapide_present ? "trouvé" : "non trouvé", temps_rapide);
        
        debut = clock();
        bool res_rapide_absent = recherche_rapide(tab, n, valeur_absente);
        fin = clock();
        temps_rapide = (double)(fin - debut) / CLOCKS_PER_SEC * 1000;
        printf("  Recherche rapide (valeur absente): %s (%.6f ms)\n", 
               res_rapide_absent ? "trouvé" : "non trouvé", temps_rapide);
        
        // Test recherche dichotomique
        debut = clock();
        bool res_dicho_present = recherche_dichotomique(tab, n, valeur_presente);
        fin = clock();
        double temps_dicho = (double)(fin - debut) / CLOCKS_PER_SEC * 1000;
        printf("  Recherche dichotomique (valeur présente): %s (%.6f ms)\n", 
               res_dicho_present ? "trouvé" : "non trouvé", temps_dicho);
        
        debut = clock();
        bool res_dicho_absent = recherche_dichotomique(tab, n, valeur_absente);
        fin = clock();
        temps_dicho = (double)(fin - debut) / CLOCKS_PER_SEC * 1000;
        printf("  Recherche dichotomique (valeur absente): %s (%.6f ms)\n", 
               res_dicho_absent ? "trouvé" : "non trouvé", temps_dicho);
        
        free(tab);
        printf("\n");
    }
    
    return 0;
}