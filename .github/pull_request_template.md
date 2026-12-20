
## Quoi

US-31 · Permettre à un client ayant reçu un produit de publier une note et un commentaire.

## Comment

- Création du module `soukconnect/avis.py`.
- Utilisation des classes `Avis` et `ServiceAvis`.
- Vérification de la livraison du produit avant publication.
- Validation de la note (1 à 5) et du commentaire (500 caractères maximum).
- Un seul avis par client et par produit.
- Masquage après trois signalements et exclusion de la moyenne.

## Vérifier

- [x] `python -m pytest` : 159 tests réussis.
- [ ] `ruff check .` et `ruff format --check .` sans erreur.
- [ ] CI verte et Quality Gate SonarQube réussie.
- [ ] IA.md mis à jour si une IA a été utilisée.

## Relecteurs

- Binôme : à organiser.
- Revue croisée (autre binôme) : à organiser.
