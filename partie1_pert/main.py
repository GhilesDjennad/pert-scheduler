"""
Point d'entrée de la partie 1 du projet PERT.
"""

from src.loader import load_data, build_task_map
from src.pert import (
    validate_tasks,
    compute_levels,
    compute_earliest_start,
    compute_successors,
    compute_latest_start,
    compute_total_float_and_set_is_critical
)
from src.graph_drawer import draw_pert_graph

# Nom de base du fichier de données à utiliser
filename = "invalid_tasks"

# Chargement des tâches depuis le fichier JSON
tasks = load_data(filename + ".json")

# Construction d'un dictionnaire {task_id: task}
# pour accéder rapidement aux tâches par leur identifiant
tasks_map = build_task_map(tasks)

# Vérification que les données sont valides avant de lancer les calculs
if validate_tasks(tasks, tasks_map):
    # Calcul des niveaux des tâches dans le graphe
    compute_levels(tasks, tasks_map)
    
    # Calcul des dates de début au plus tôt
    compute_earliest_start(tasks, tasks_map)
    
    # Calcul des successeurs à partir des prédécesseurs
    compute_successors(tasks, tasks_map)
    
    # Calcul des dates de début au plus tard
    compute_latest_start(tasks, tasks_map)
    
    # Calcul des marges totales et détection des tâches critiques
    compute_total_float_and_set_is_critical(tasks)

    # Affichage des résultats dans la console
    for task in tasks:
        print(task)

    # Dessin et enregistrement automatique du diagramme PERT
    draw_pert_graph(tasks, tasks_map, filename + "_output")
else:
    # Message affiché si les données du projet sont invalides
    print("Les données sont invalides.")