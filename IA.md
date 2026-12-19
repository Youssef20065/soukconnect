# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-12-19 | TP1 | Claude | « Dis-moi exactement ce que je dois faire pour le TP1 » (avec le lien de la page du TP) | Le résumé des 9 étapes et les commandes | Rien : le déroulé suit la page du TP | Comparaison avec la page du TP |
| 2026-12-19 | TP1 | Claude | « No module named pytest / ruff n'est pas reconnu » (message d'erreur collé) | L'explication : le terminal n'utilisait pas le `.venv` ; réactiver avec `.venv\Scripts\Activate.ps1` | Rien | `python -c "import sys; print(sys.executable)"` affiche le `.venv` ; les tests passent |
| 2026-12-19 | TP1 | Claude | « Que signifie W292 No newline at end of file ? » (sortie de ruff collée) | L'explication (ligne vide manquante en fin de fichier) et la commande `ruff format .` | Rien | `ruff check .` et `ruff format --check .` sans erreur |
| 2026-12-19 | TP1 | Claude | « Comment sélectionner l'interpréteur Python dans VS Code ? » | Installer l'extension Python, puis « Python: Select Interpreter » | Rien | Le terminal s'ouvre avec `(.venv)` |