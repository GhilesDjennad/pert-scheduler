"""
- Lire le fichier JSON
- Extraire les données
- Créer les objets Task
- Retourner une liste de tâches
"""

import json
from pathlib import Path
from src.models import Task

def load_data(filename):
    base_dir = Path(__file__).resolve().parent.parent
    data_path = base_dir / "data" / filename

    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    tasks = []
    
    for task_data in data:
        task_id = task_data['id']
        task_name = task_data['name']
        task_duration = task_data['duration']
        task_predecessors = task_data['predecessors']
        tasks.append(Task(task_id, task_name, task_duration, task_predecessors))
        
    return tasks

def build_task_map(tasks):
    tasks_map = {}
    
    for task in tasks:
        tasks_map[task.task_id] = task
        
    return tasks_map
        
  