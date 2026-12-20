# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-12-19 | TP1 | Claude | « Dis-moi exactement ce que je dois faire pour le TP1 » (avec le lien de la page du TP) | Le résumé des 9 étapes et les commandes | Rien : le déroulé suit la page du TP | Comparaison avec la page du TP |
| 2026-12-19 | TP1 | Claude | « No module named pytest / ruff n'est pas reconnu » (message d'erreur collé) | L'explication : le terminal n'utilisait pas le `.venv` ; réactiver avec `.venv\Scripts\Activate.ps1` | Rien | `python -c "import sys; print(sys.executable)"` affiche le `.venv` ; les tests passent |
| 2026-12-19 | TP1 | Claude | « Que signifie W292 No newline at end of file ? » (sortie de ruff collée) | L'explication (ligne vide manquante en fin de fichier) et la commande `ruff format .` | Rien | `ruff check .` et `ruff format --check .` sans erreur |
| 2026-12-19 | TP1 | Claude | « Comment sélectionner l'interpréteur Python dans VS Code ? » | Installer l'extension Python, puis « Python: Select Interpreter » | Rien | Le terminal s'ouvre avec `(.venv)` |

# Journal d'usage de l'IA

## TP2, audit d'une hiérarchie générée (zone orange)

**Outil** : Claude (assistant IA). L'exemple de code a été produit par l'IA à partir du prompt
ci-dessous, rédigé volontairement à la manière d'une première réponse rapide. Je ne l'ai pas
réutilisé dans mon projet : il sert uniquement à l'audit.

**Prompt** : « Modélise les produits et les paiements de SoukConnect en Python orienté objet. »

### Défauts trouvés

| # | Défaut | Où dans le code | Pourquoi c'est un problème |
|---|--------|-----------------|----------------------------|
| 1 | Héritage sur quatre niveaux | `BaseEntity > Item > PhysicalItem > HandmadeItem` | Chaque niveau n'ajoute presque rien ; modifier la racine casse tout ; hiérarchie rigide |
| 2 | Getters et setters pour tout | `get_name`, `set_price`, `set_id`… | Pas de validation : `set_price(-5)` passe. Ce n'est pas de l'encapsulation, juste du bruit |
| 3 | Classe fourre-tout | `ShopManager` (catalogue + paiements) | Viole la responsabilité unique : elle fait tout |
| 4 | `isinstance` au lieu du polymorphisme | `add_item`, trois branches qui font la même chose | Code dupliqué et inutile ; chaque nouveau type oblige à modifier la méthode |
| 5 | Chaîne `if/elif` sur `payment.type` | `ShopManager.process` | Ajouter un moyen de paiement = modifier la méthode (viole ouvert/fermé) ; il faudrait une interface `MoyenDePaiement` |
| 6 | Noms vagues et anglais/français mélangés | `data`, `process`, `type`, `id` | `data` ne dit pas ce que contient la liste ; `type` et `id` masquent des fonctions natives |
| 7 | Prix et montants en `float` | `price`, `amount` | `0.1 + 0.2 != 0.3` : les centimes dérivent (vu au TP2, étape 2) |
| 8 | Aucune validation ni exception métier | partout | Stock, prix, quantité jamais contrôlés ; un paiement peut avoir un montant négatif |

### Ce que j'aurais fait autrement

- **Une seule classe `Produit`**, avec stock et prix validés par des propriétés (comme dans
  `soukconnect/produit.py`), plutôt qu'une chaîne d'héritage. L'héritage ne viendra qu'au TP3,
  pour des variantes qui se comportent vraiment différemment (sur mesure, numérique).
- **`Decimal` pour tous les montants**, jamais `float`.
- **Des propriétés avec validation** à la place des getters/setters.
- **Une interface `MoyenDePaiement`** (classe abstraite ou `Protocol`) avec une méthode `payer(montant)`,
  implémentée par `Carte`, `Especes`, `Virement` : le polymorphisme remplace le `if/elif`.
- **Des classes à responsabilité unique** : `Cooperative` publie, `Panier` accumule, `Commande`
  gère le cycle de vie. Plus de `ShopManager`.
- **Des exceptions métier nommées** (`StockInsuffisant`, `TransitionInterdite`).
- **Des noms précis et cohérents**, tous en français comme dans le reste du projet.

### Ce que j'ai retenu

Le code généré « fonctionne » à première vue, mais il ne protège aucune règle métier. Un code
qui s'exécute n'est pas un code bien conçu : il faut le relire avec les critères du cours
(encapsulation, SOLID, types adaptés à l'argent).
## TP6
Required test coverage of 80.0% reached. Total coverage: 92.70%
