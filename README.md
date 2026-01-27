# P41-2026

## Objectifs pédagogiques

Le projet consiste à comparer les complexités et performances applicatives de différents tris en fonction des données à trier.

- Comprendre la notion de complexité algorithmique.
  - linéaire, logarithmique, quadratique, P, NP, NP-complet, NP-difficile.
- Comprendre la notion de meilleur/pire/moyen cas.
  - identifier ces cas pour chaque tri
- Savoir mesurer des performances applicatives pratiques.
  - csv bien formés, données reproductibles avec une unique commande (+make), bon équilibre de l'échantillonage
- Savoir faire le lien entre la complexité théorique et les performances pratiques.
  - identifier les incohérences entre la théorie et la pratique
- Visualiser des performances applicatives.
  - graphiques lisibles, titrés et légendés, avec échelles permettant les comparaisons

## Grille d'évaluation

# Grille d’évaluation – Projet Complexité Algorithmique

| Critères                                                                         | Non fait (0 pt) | Fait (1) | Bien fait (1.5) | Bien fait sans IA (2) |
| -------------------------------------------------------------------------------- | --------------- | -------- | ------------- | --------------------- |
| Explications de la notion de complexité algorithmique                            |  x              |          |               |                       |
| Explications de la notion de meilleur / pire / moyen cas                         |  x              |          |               |                       |
| Mesure des performances applicatives pratiques                                   |  x              |          |               |                       |
| Lien entre la complexité théorique et les performances pratiques                 |  x              |          |               |                       |
| Visualisation des performances applicatives                                      |  x              |          |               |                       |
| Nombre de tris (3 en C sans IA, 5 + natif dans 3 langages avec IA)               |  x              |          |               |                       |
| Hypothèse (difficulté)                                                           |  x              |          |               |                       |
| Hypothèse (traitement)                                                           |  x              |          |               |                       |
| Identification des limites et conclusion générale                                |  x              |          |               |                       |
| Présentation (1 seul graphe, 1 seule explication)                                |  x              |          |               |                       |

NB : sans IA = sans IA du tout, même juste pour discuter ou débuguer ou améliorer le texte. Une connexion à IA -> version IA.


## Partie théorique

### Complexité algorithmique

### meilleur / pire / moyen cas

## Partie pratique 

### Générateur de données

[Lien vers le code](lien)

Utilisation :
```
Exécutables et paramètres
```

### Comparaison des tris et langages

Tris : 

  - Insertion
  - Rapide
  - fusion
  - ...

Langages :

  - Compilé : [Lien vers le code (par défaut C)](lien)
  - Compilé/interprété : [Lien vers le code (par défaut C# ou Java)](lien)
  - Interprété : [Lien vers le code (par défaut Python)](lien)

#### Description du protocole expérimental

  - Nombre d'expériences par tri/langage : 
  - Plage des paramètres : 
  - Méthode de fixation des paramètres :
  - Description de la machine de test :

```
Description de la machine de test
```

#### Résultats

```
Ligne de commande pour produire les résultats
```

[Lien vers le fichier de données](lien)


##### Temps d'exécution 

`Unique graphique temps d'exécution`

Analyse du graphique

##### Consommation mémoire

`Unique graphique mémoire`

Analyse du graphique

#### Limites et conclusion de la comparaison des tris et langages

Mettre les résultats pratiques en regard des résultats théoriques.

Identifier les limites de l'analyse.

Conclure en une seule phrase.


### Hypothèse

Choisir une hypothèse dans la liste suivante et la vérifier par une expérimentation, ou bien concevoir sa propre hypothèse et la faire valider par son enseignant. Supprimer du README les hypothèses non fouillées.
Le nombre d'étoiles indique la difficulté.

_Attention_ : certaines hypothèses peuvent être fausses.

- Le choix du pivot influence les performances du tri rapide (*)
- C est plus rapide que Java (*)
- Le tri fusion peut être optimisé en terme de vitesse de calcul. (**)
- Les langages compilés sont plus rapides que les langages interprétés. (**)
- La nature des données à trier influence les performances des tris (**)
- Les options du compilateur influencent les performances (**).
- Il existe des optimisations du tri rapide pour avoir une complexité optimale sur les tableaux constants et strictement décroissants (**).
- Le tri rapide est plus complexe mais plus rapide que le tri fusion (**)
- Le tri fusion peut être optimisé en terme d'allocation mémoire. (**)
- Les tris génériques (void*, template...) sont plus lents. (***)
- Détecter la nature des données permet de gagner en temps d'exécution (***)
- Le tri insertion permet d'optimiser le tri fusion et le ti rapide. (***)
- Python est ralenti par l'absence de typage. (***)

#### Description du protocole expérimental 

#### Résultats

### Conclusion générale

