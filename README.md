# PERT : ordonnancement de projet en Python

Une application Python qui lit un projet décrit dans un fichier JSON (tâches, durées, prédécesseurs), vérifie les données, puis calcule :
- les dates de début au plus tôt et au plus tard ;
- les marges ;
- le chemin critique.

Elle dessine ensuite le diagramme PERT avec Graphviz, en mettant le chemin critique en rouge.

Projet réalisé en Licence 3 Informatique à l'Université de Picardie Jules Verne (module MQD, mars 2026). Il correspond à la partie du projet consacrée à la méthode PERT.

## Sommaire

1. [Aperçu](#aperçu)
2. [Fonctionnalités](#fonctionnalités)
3. [Prérequis](#prérequis)
4. [Installation et exécution](#installation-et-exécution)
5. [Format des données](#format-des-données)
6. [Structure du dépôt](#structure-du-dépôt)
7. [Méthode de calcul](#méthode-de-calcul)
8. [Jeux de données et résultats](#jeux-de-données-et-résultats)
9. [Limites connues](#limites-connues)
10. [Auteur](#auteur)

## Aperçu

Le diagramme généré pour `tasks2.json`, un projet de 20 tâches :

![Diagramme PERT généré pour tasks2.json](pert/outputs/tasks2_output.png)

Chaque case donne le numéro de la tâche, puis ses dates de début au plus tôt (à gauche) et au plus tard (à droite). Les tâches et les liens du chemin critique sont en rouge.

## Fonctionnalités

- Lecture des tâches depuis un fichier JSON
- Validation des données avant tout calcul :
  - identifiants uniques ;
  - nom non vide ;
  - durée positive ou nulle ;
  - prédécesseurs donnés sous forme de liste et existants ;
  - aucune tâche qui dépend d'elle-même.
- Calcul du niveau de chaque tâche, c'est-à-dire de l'ordre dans lequel les tâches peuvent s'exécuter
- Calcul des dates de début au plus tôt et au plus tard
- Calcul de la marge totale et repérage des tâches critiques (marge nulle)
- Affichage du détail de chaque tâche dans la console
- Génération automatique du diagramme PERT en PNG avec Graphviz

## Prérequis

| Outil | Usage |
|---|---|
| Python 3 | Lancer le programme |
| Paquet Python `graphviz` | Construire le diagramme depuis Python |
| Graphviz (logiciel) | Dessiner l'image : [graphviz.org/download](https://graphviz.org/download/) |

## Installation et exécution

```bash
git clone https://github.com/GhilesDjennad/pert-scheduler.git
cd pert-scheduler
pip install graphviz
cd pert
python main.py
```

Le programme affiche le détail de chaque tâche, puis enregistre le diagramme dans `pert/outputs/tasks_output.png`.

Pour changer de jeu de données, modifiez cette ligne de `pert/main.py` :

```python
filename = "tasks"
```

Les valeurs possibles sont `tasks`, `tasks2` et `invalid_tasks`. Le diagramme est enregistré sous le nom `<filename>_output.png`.

## Format des données

Un projet est une liste de tâches. Chaque tâche a un identifiant, un nom, une durée et la liste de ses prédécesseurs :

```json
[
  { "id": 1, "name": "Analyse des besoins", "duration": 3, "predecessors": [] },
  { "id": 2, "name": "Conception", "duration": 2, "predecessors": [1] },
  { "id": 3, "name": "Préparation de l'environnement", "duration": 1, "predecessors": [1] }
]
```

## Structure du dépôt

```text
pert-scheduler/
├── pert/
│   ├── main.py               point d'entrée : chargement, validation, calculs, affichage
│   ├── src/
│   │   ├── models.py         classe Task : données d'entrée et résultats calculés
│   │   ├── loader.py         lecture du fichier JSON et dictionnaire des tâches
│   │   ├── pert.py           validation et calculs PERT
│   │   └── graph_drawer.py   diagramme PERT avec Graphviz
│   ├── data/
│   │   ├── tasks.json            projet simple (7 tâches)
│   │   ├── tasks2.json           projet plus dense (20 tâches)
│   │   └── invalid_tasks.json    données volontairement incorrectes
│   └── outputs/              diagrammes générés
├── documentation/
│   ├── PERT.pdf              rapport du projet
│   └── Diapo_PERT.pdf        diapositives de présentation
└── README.md
```

## Méthode de calcul

| Calcul | Règle |
|---|---|
| Niveau | 0 pour une tâche sans prédécesseur, sinon le plus grand niveau de ses prédécesseurs + 1 |
| Début au plus tôt | 0 pour une tâche sans prédécesseur, sinon la plus grande date de fin au plus tôt de ses prédécesseurs |
| Successeurs | Déduits des prédécesseurs : si B dépend de A, B est un successeur de A |
| Début au plus tard | Pour une tâche finale, égal au début au plus tôt. Sinon, le plus petit début au plus tard de ses successeurs, moins sa propre durée |
| Marge totale | Début au plus tard − début au plus tôt |
| Tâche critique | Tâche dont la marge totale est nulle |

Les dates se calculent par propagation : une tâche n'est traitée que lorsque toutes celles dont elle dépend ont déjà leur résultat.

## Jeux de données et résultats

| Fichier | Tâches | Durée totale | Résultat |
|---|---|---|---|
| `tasks.json` | 7 | 12 | Chemin critique 1 → 2 → 4 → 6 → 7 ; les tâches 3 et 5 ont une marge de 1 |
| `tasks2.json` | 20 | 29 | Chemin critique 1 → 3 → 4 → 10 → 13 → 14 → 15 → 17 → 19 → 20, avec deux branches critiques en parallèle entre 4 et 10 (par 5 et par 6) |
| `invalid_tasks.json` | 6 | – | Données refusées : « Les données sont invalides. » |

`invalid_tasks.json` contient 6 erreurs volontaires, une par règle de validation :
- un identifiant en double ;
- un nom vide ;
- un prédécesseur inexistant ;
- une durée négative ;
- des prédécesseurs qui ne sont pas une liste ;
- une tâche qui dépend d'elle-même.

## Limites connues

- **Les cycles ne sont pas détectés.** Si A dépend de B et B de A, la validation accepte les données, puis le calcul des niveaux tourne indéfiniment.
- **Plusieurs tâches finales.** Chaque tâche sans successeur reçoit une date au plus tard égale à sa date au plus tôt, donc une marge nulle. Si une tâche finale se termine avant la fin du projet, elle est marquée critique à tort. Les deux jeux de données fournis n'ont qu'une tâche finale, donc leurs résultats sont justes.
- **Le jeu de données se choisit en modifiant `main.py`**, pas en argument de la ligne de commande.

## Auteur

**Ghiles Djennad**, Licence 3 Informatique, Université de Picardie Jules Verne.
