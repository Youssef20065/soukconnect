

# Rapport TP5 – Arbres et complexité

## 1. Objectif

L'objectif de ce TP est de comparer les performances de trois méthodes de recherche de produits selon leur prix : la recherche linéaire, l'arbre binaire de recherche et la recherche avec `bisect`.

## 2. Prédictions

Avant de réaliser les mesures, je prévois les résultats suivants :

- **Recherche linéaire :** son temps d'exécution devrait augmenter proportionnellement au nombre de produits, car elle parcourt les éléments un par un.
- **Arbre binaire de recherche :** il devrait être plus rapide que la recherche linéaire si l'arbre est équilibré. Sa complexité moyenne est de \(O(\log n)\).
- **Recherche avec bisect :** elle devrait être très performante pour localiser un intervalle dans une liste triée, avec une complexité de \(O(\log n)\) pour la recherche initiale.

## 3. Tableau des prédictions

| Nombre de produits (n) | Recherche linéaire | Arbre binaire | Bisect |
|---:|---|---|---|
| 1 000 | Lente | Rapide | Très rapide |
| 10 000 | Très lente | Rapide | Très rapide |
| 100 000 | Très lente | Moyennement rapide | Très rapide |

## 4. Analyse théorique

La recherche linéaire devrait être la moins performante lorsque le nombre de produits augmente, car elle doit examiner les éléments successivement.

L'arbre binaire peut offrir de bonnes performances lorsque sa hauteur reste faible. Cependant, s'il est déséquilibré, sa complexité peut atteindre \(O(n)\).

La méthode `bisect` devrait être efficace pour trouver les limites d'un intervalle dans une liste déjà triée. La recherche de position est logarithmique, tandis que le parcours des éléments correspondants dépend du nombre de résultats trouvés.

## 5. Conclusion

D'après mes prédictions, `bisect` devrait être la méthode la plus rapide, suivie de l'arbre binaire équilibré. La recherche linéaire devrait être la plus lente pour un grand nombre de produits.

Ces prédictions devront être comparées aux résultats réels du benchmark afin de vérifier les performances de chaque méthode.




## 1. Tableau REEL

   n |    h |   linéaire |     arbre |    bisect   (ms/requête)
     1000 |   23 |     0.0870 |    0.0029 |    0.0006
    10000 |   30 |     0.8378 |    0.0031 |    0.0008
   100000 |   39 |     9.3878 |    0.0026 |    0.0010

## 2. Interprétation

Les résultats confirment que la recherche linéaire devient plus lente lorsque le nombre de produits augmente. Entre 1 000 et 100 000 produits, son temps passe de 0,0870 ms à 9,3878 ms, soit une multiplication par environ 108.

L'arbre binaire conserve de bonnes performances : son temps reste proche de 0,003 ms par requête. Sa hauteur augmente seulement de 23 à 39 lorsque le nombre de produits passe de 1 000 à 100 000. La méthode `bisect` est la plus rapide dans nos mesures, avec un temps compris entre 0,0006 et 0,0010 ms.

La construction de l'arbre dégénéré montre cependant un problème important. Lorsque les prix sont insérés dans l'ordre croissant, sa hauteur devient égale au nombre de produits. Le temps de construction est multiplié par environ quatre chaque fois que la taille double, ce qui correspond au comportement quadratique O(n²).

Pour l'écran « produits entre 100 et 300 DH » de SoukConnect, je recommande une liste triée avec `bisect` ou un arbre binaire équilibré. L'équilibrage est indispensable pour éviter qu'un arbre binaire devienne dégénéré et perde ses bonnes performances.

