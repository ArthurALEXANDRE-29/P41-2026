# TD Complexité algorithmique et performances applicatives

## Complexité et meilleur/pire/moyen cas

Soit `tab_rand(n, m)` un générateur de `n` entiers aléatoires entre `0` et `m-1`.

```
$ tab_rand(10, 100)
[ 7, 42, 91, 18, 64, 3, 56, 80, 29, 97 ]
```

### Recherche naïve

Soit `recherche(tab, v)` un algorithme naïf de recherche qui retourne `vrai` si `v` dans `tab`, sinon `faux`.

```
recherche(tab, v):
  n = longueur(tab)
  résultat = faux
  pour i de 0 à n-1:
    si tab[i] == v: résultat = vrai
  retourner résultat
```

#### Quels sont la nature, le nombre d'opérations et la complexité du meilleur, pire et moyen cas ?

- meilleur des cas
    - nature : 
    - nombre d'opérations : 
    - complexité :

- pire des cas
    - nature : 
    - nombre d'opérations : 
    - complexité :

- cas moyen 
    - nature : 
    - nombre d'opérations : 
    - complexité :

#### Conclusion

### Recherche améliorée 

#### Proposez un algorithme amélioré `recherche_rapide(tab, v)` et étudiez ses meilleure/moyen/pire cas

```
recherche_rapide(tab, v):

```

- meilleur des cas
    - nature : 
    - nombre d'opérations : 
    - complexité :

- pire des cas
    - nature : 
    - nombre d'opérations : 
    - complexité :

- cas moyen 
    - nature : 
    - nombre d'opérations : 
    - complexité :

#### Conclusion


### Recherche dichotomique 

#### Proposez un algorithme de recherche dichotomique `recherche_dichotomique(tab, v)` et étudiez ses meilleure/moyen/pire cas

```
recherche_rapide(tab, v):

```

- meilleur des cas
    - nature : 
    - nombre d'opérations : 
    - complexité :

- pire des cas
    - nature : 
    - nombre d'opérations : 
    - complexité :

- cas moyen 
    - nature : 
    - nombre d'opérations : 
    - complexité :


#### tri et recherche

Soit trois tris :
- `tri_naïf` de complexité `O(n²)`
- `tri_rapide`  de complexité `O(n log n)`
- `tri_ultra_rapide`  de complexité `O(n)`

#### Etudiez l'opportunité théorique de coupler tri et recherche pour gagner en complexité.

#### Conclusion


## Algorithmes de tri

Pour chacun des tris :
- expliquez le fonctionnement ;
- identifiez le nombre d'opérations, la complexité alogithmique et les meilleurs/pires/moyens cas ;
- donnez un ordre théorique d'efficacité.

### Tri par insertion

```
tri_insertion(T)
    pour i = 1 à longueur(T) - 1 faire
        clé = T[i]
        j = i - 1

        tant que j >= 0 et T[j] > clé faire
            T[j + 1] = T[j]
            j = j - 1

        T[j + 1] = clé
```


### Tri fusion

```
tri_fusion(T)
    si longueur(T) <= 1 alors
        retourner T

    milieu = partie entière de longueur(T) / 2
    gauche = sous_tableau(T, 0, milieu - 1)
    droite = sous_tableau(T, milieu, longueur(T) - 1)

    gauche = tri_fusion(gauche)
    droite = tri_fusion(droite)

    retourner fusion(gauche, droite)
```

```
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
```


### Tri rapide

```
tri_rapide(T, début, fin)
    si début < fin alors
        pivot_index = partition(T, début, fin)
        tri_rapide(T, début, pivot_index - 1)
        tri_rapide(T, pivot_index + 1, fin)
```

```
partition(T, début, fin)
    pivot = T[fin]
    i = début - 1

    pour j = début à fin - 1 faire
        si T[j] <= pivot alors
            i = i + 1
            échanger T[i] et T[j]

    échanger T[i + 1] et T[fin]
    retourner i + 1
```
