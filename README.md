# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Monôme

| Nom | Compte GitHub | Rôle au TP |
|---|---|---|
| Youssef ADNANE | https://github.com/Youssef20065 | pilote |

Projet réalisé seul : les rôles de pilote et de copilote sont tenus par la même personne.


## Installer le projet

```bash
git clone https://github.com/Youssef20065/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell) : .venv\Scripts\Activate.ps1
# Linux / macOS        : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [X] TP2 · Modèle objet
- [X] TP3 · Héritage et interfaces
- [X] TP4 · Structures linéaires
- [X] TP5 · Arbres et complexité
- [X] TP6 · Tests et qualité
- [X] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

## SonarQube Cloud – Quality Dashboard

![SonarQube Dashboard](docs/Screenshot_20-12-2026_173852_sonarcloud.io.jpeg)
