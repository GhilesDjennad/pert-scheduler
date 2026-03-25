"""
Fonctions de chargement des données du projet PERT.
- Lire le fichier JSON
- Extraire les données
- Créer les objets Task
- Retourner une liste de tâches
"""

import json
from pathlib import Path
from src.models import Task

def load_data(filename):
    # Récupère le dossier racine de la partie 1 (partie1_pert/)
    base_dir = Path(__file__).resolve().parent.parent
    
    # Construit le chemin complet vers le fichier JSON situé dans data/
    data_path = base_dir / "data" / filename

    # Ouvre et lit le contenu du fichier JSON
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    # Liste qui contiendra les objets Task créés à partir du JSON
    tasks = []
    
    # Parcourt chaque tâche lue dans le fichier JSON
    for task_data in data:
        # Extraction des champs nécessaires
        task_id = task_data["id"]
        task_name = task_data["name"]
        task_duration = task_data["duration"]
        task_predecessors = task_data["predecessors"]
        
        # Création de l'objet Task puis ajout dans la liste
        tasks.append(Task(task_id, task_name, task_duration, task_predecessors))
        
    # Retourne la liste complète des tâches
    return tasks


def build_task_map(tasks):
    # Dictionnaire permettant d'accéder rapidement à une tâche via son identifiant
    # Format : {task_id: task}
    tasks_map = {}
    
    # Parcourt toutes les tâches et les ajoute dans le dictionnaire
    for task in tasks:
        tasks_map[task.task_id] = task
        
    # Retourne le dictionnaire des tâches
    return tasks_map