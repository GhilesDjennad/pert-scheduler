# projet_mqd_pert_simplexe
---

### 1. Partie 1 : Ordonnancement de projet par la méthode PERT
Cette partie permet de modéliser un projet à partir des tâches, des durées et des contraintes de précédence, puis de :
- Construire le réseau PERT,
- Calculer les dates au plus tôt et au plus tard,
- Calculer les marges,
- Identifier le chemin critique,
- Afficher le diagramme du projet.

### 2. Partie 2 : Modélisation linéaire et méthode du simplexe
Cette partie permet de résoudre un problème de programmation linéaire quelconque en :
- Transformant le modèle en forme exploitable,
- Construisant le tableau initial,
- Appliquant la phase 1 si nécessaire,
- Poursuivant avec la phase 2 du simplexe,
- Affichant la solution optimale ou les cas particuliers (irréalisable, non borné, etc.).

## Structure du projet

- `partie1_pert/` : code de la partie PERT
- `partie2_simplexe/` : code de la partie simplexe
- `documentation/` : documents explicatifs et présentation
- `README.md` : présentation du projet

## Objectif
Développer une application en Python capable de traiter automatiquement les deux types de problèmes étudiés dans le projet: 
- L'ordonnancement par PERT
- La résolution de modèles linéaires par le simplexe.