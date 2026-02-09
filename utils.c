




// Creation de tableau
int* creer_tableau_rand(size_t n, size_t m){
    int* tab = malloc(n * sizeof(int));
    if (tab == NULL) return NULL;
    for(size_t i = 0; i < n; i++){
        tab[i] = rand() % m; // valeurs entre 0 et m-1
    }
    return tab;
}

// longueur tab
size_t longueur(int tab){
    return sizeof(tab) / sizeof(tab[0]);
}


// Complexité algo = O(n^2);
// Meilleur cas: O(n)
// Pire cas: O(n^2)
// Cas moyen: O(n^2)
// tri par insertion
void tri_insertion(int* T){
    for(size_t i = 1; i <= longueur(T) - 1; i++){ 
        size_t cle = T[i];
        j = i - 1;


        while (j >= 0 && T[j] > cle) {
            T[j + 1] = T[j]
            j = j - 1

        T[j + 1] = cle
        }
    }
}

// Complexité algo = O(n log(n));
// Meilleur cas: O(n log(n))
// Pire cas: O(n log(n))
// Cas moyen: O(n log(n))
// tri fusion
tri_fusion(T)
    if (length(T) <= 1){
        return T;
    }

    milieu = partie entière de longueur(T) / 2
    size_t mid = length(T) / 2;
    size_t left = 
    gauche = sous_tableau(T, 0, milieu - 1)
    droite = sous_tableau(T, milieu, longueur(T) - 1)

    gauche = tri_fusion(gauche)
    droite = tri_fusion(droite)

    retourner fusion(gauche, droite)

fusion(gauche, droite)
    résultat = tableau vide
    i = 0
    j = 0

    tant que i < longueur(gauche) et j < longueur(droite) faire
        si gauche[i] <= droite[j] alors
            résultat[i+j] = gauche[i]
            i = i + 1
        sinon
            résultat[i+j] = droite[j]
            j = j + 1

    tant que i < longueur(gauche) faire
        résultat[i+j] = gauche[i]
        i = i + 1

    tant que j < longueur(droite) faire
        résultat[i+j] = droite[j]
        j = j + 1

    retourner résultat



// Complexité algo = O(n log(n));
// Meilleur cas: O(n log(n))
// Pire cas: O(n log(n))
// Cas moyen: O(n log(n))
// tri rapide
tri_rapide(T, début, fin)
    si début < fin alors
        pivot_index = partition(T, début, fin)
        tri_rapide(T, début, pivot_index - 1)
        tri_rapide(T, pivot_index + 1, fin)

partition(T, début, fin)
    pivot = T[fin]
    i = début - 1

    pour j = début à fin - 1 faire
        si T[j] <= pivot alors
            i = i + 1
            échanger T[i] et T[j]

    échanger T[i + 1] et T[fin]
    retourner i + 1