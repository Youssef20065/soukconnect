# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 – Développement web et génie logiciel (INNIA, Settat).

## Monôme

| Nom | Compte GitHub | Rôle au TP |
|---|---|---|
| Youssef ADNANE | [Youssef20065](https://github.com/Youssef20065) | Pilote et copilote |

Projet réalisé individuellement avec l'accord de l'enseignant.

## Choix de la pile pour le TP8 (mini-ADR)

- **Décision :** API REST développée avec FastAPI, dans la continuité du domaine métier écrit en Python aux TP2 à TP7.
- **Raisons :** validation des données et documentation OpenAPI intégrées (`/docs`), écosystème Python adapté au volet IA et réutilisation du code métier existant.
- **Conséquence :** le contrat de l'API conserve les mêmes principes que celui de l'atelier A5 en NestJS, notamment les montants exprimés en centimes et les codes HTTP.

### Technologies utilisées

- Python 3.12
- FastAPI : API REST.
- Pydantic : validation des données et DTO.
- Uvicorn : serveur web.
- Pytest et pytest-cov : tests et couverture.
- Ruff : vérification et formatage du code.
- HTML, CSS et JavaScript : interface web.
- TF-IDF : recherche de passages pour l'assistant RAG.

## Installer le projet

```bash
git clone https://github.com/Youssef20065/soukconnect.git
cd soukconnect

python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## Lancer le projet

| Objectif | Commande ou adresse |
|---|---|
| Lancer l'application | `uvicorn soukconnect.api:app --reload` |
| Interface web | http://127.0.0.1:8000/ |
| Documentation interactive de l'API | http://127.0.0.1:8000/docs |
| Schéma OpenAPI | http://127.0.0.1:8000/openapi.json |
| Lancer les tests | `python -m pytest -v` |
| Mesurer la couverture | `python -m pytest --cov --cov-report=term-missing` |
| Évaluer l'assistant | `python -m mesures.evaluer_assistant` |
| Mesures du TP5 | `python -m mesures.bench_tp5` |

## API REST (`/api/v1`)

| Méthode | Ressource | Action | Succès | Erreurs |
|---|---|---|---|---|
| GET | `/produits?q=&categorie=&prixMin=&prixMax=` | Lister et filtrer les produits | 200 | 422 |
| GET | `/produits/{sku}` | Consulter un produit | 200 | 404 |
| GET | `/categories` | Consulter l'arbre des catégories | 200 | – |
| POST | `/paniers` | Créer un panier | 201 | – |
| POST | `/paniers/{id}/lignes` | Ajouter un produit au panier | 200 | 404, 409, 422 |
| DELETE | `/paniers/{id}/lignes/{sku}` | Retirer un produit | 200 | 404 |
| POST | `/commandes` | Créer et payer une commande | 201 | 400, 402, 409 |
| GET | `/commandes/{numero}` | Consulter une commande (`X-Client-Email`) | 200 | 403, 404 |
| POST | `/commandes/{numero}/expedition` | Expédier une commande | 200 | 409 |
| DELETE | `/commandes/{numero}` | Annuler une commande | 204 | 409 |
| POST | `/assistant/questions` | Poser une question à l'assistant | 200 | 422 |

Les données échangées sont validées avec Pydantic. Les montants exposés par l'API sont exprimés en centimes.

## Architecture

```mermaid
flowchart LR
    web["web/ · HTML, CSS, JS"] -->|fetch JSON| api["api.py · routes et DTO"]
    api --> services["service_commande · service_catalogue"]
    services --> domaine["Domaine : Produit, Panier, Commande, Paiement"]
    services --> depots["depots.py · dépôts en mémoire"]
    api --> assistant["assistant.py · RAG"]
    assistant --> faq[("donnees/faq/*.md")]
```

### Patterns de conception utilisés

- **Strategy :** stratégies de remise, de livraison et de génération de l'assistant.
- **Factory :** création des moyens de paiement.
- **Facade :** orchestration des commandes avec `ServiceCommande`.
- **Observer :** notification des alertes de stock.
- **Command :** encapsulation des actions sur le panier.
- **Composite :** organisation des catégories.
- **Repository :** séparation de l'accès aux données.
- **DTO :** transfert et validation des données exposées par l'API.

## Assistant client (RAG)

L'assistant recherche des passages pertinents dans les fichiers Markdown du dossier `donnees/faq/` grâce à TF-IDF.

Il propose :
- Une réponse extractive fondée sur les documents de la boutique.
- La citation de la source utilisée.
- Un refus poli lorsque le score de pertinence est inférieur au seuil défini.
- Des protections contre les tentatives d'injection de prompt.
- Une option de génération locale avec Ollama (`GenerateurOllama`), permettant de ne pas transmettre les données à un service externe.

### Évaluation de l'assistant

Évaluation réalisée sur 14 questions de référence :

| Indicateur | Résultat |
|---|---:|
| Nombre de questions | 14 |
| hit@1 | 100 % |
| hit@3 | 100 % |

Les 14 questions retrouvent leur source attendue en première position.

Commande :

```bash
python -m mesures.evaluer_assistant
```

## Tests et qualité du code

Les tests automatisés sont exécutés avec Pytest.

Commande :

```bash
python -m pytest --cov --cov-report=term-missing
```

### Résultats des tests TP8

| Indicateur | Résultat |
|---|---:|
| Tests exécutés | 198 |
| Tests réussis | 198 |
| Tests échoués | 0 |
| Couverture totale | 95,18 % |
| Couverture minimale exigée | 80 % |

Le seuil minimal de couverture de 80 % est atteint et dépassé.

### Vérification avec Ruff

```bash
ruff check .
ruff format --check .
```

### SonarQube Cloud

Le projet fait l'objet d'un suivi de qualité avec SonarQube Cloud.

Le Quality Gate doit être vérifié avant la livraison finale.

## Limites connues

- **Données en mémoire :** les données sont perdues au redémarrage de l'application. Une base PostgreSQL pourrait remplacer les dépôts en mémoire.
- **Authentification :** l'en-tête `X-Client-Email` simule l'identité du client et ne constitue pas une authentification réelle.
- **Concurrence sur le stock :** les accès concurrents ne sont pas protégés par une transaction de base de données.
- **Assistant RAG :** la pertinence des réponses dépend des informations disponibles dans les documents FAQ.

## Structure du dépôt

```text
soukconnect/
    code de l'application : domaine, services, API et assistant

tests/
    tests automatisés avec Pytest

web/
    interface web HTML, CSS et JavaScript

donnees/
    documents de la boutique, FAQ et jeu d'évaluation

mesures/
    scripts de mesure et d'évaluation

docs/
    conception, mesures, revues et documentation

IA.md
    journal d'utilisation de l'IA
```

## Avancement du projet

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests et qualité
- [x] TP7 · Travail collaboratif
- [x] TP8 · API web et volet IA

## SonarQube Cloud – Quality Dashboard

![SonarQube Dashboard](docs/Screenshot_20-12-2026_173852_sonarcloud.io.jpeg)

---

**Projet réalisé par Youssef ADNANE – M114 – INNIA, Settat.**