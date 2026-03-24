"""
Fonctions de calcul liées à l'ordonnancement PERT.
"""

def validate_tasks(tasks, tasks_map):

    # Vérification que chaque id est unique
    for i in range(len(tasks) - 1):
        task_id = tasks[i].task_id
        for j in range(i + 1, len(tasks)):
            if tasks[j].task_id == task_id:
                return False

    # Vérification des noms, durées et prédécesseurs
    for task in tasks:
        if task.name == "" or task.duration < 0 or not isinstance(task.predecessors, list):
            return False

    # Vérification que chaque prédécesseur existe et qu'une tâche ne dépend pas d'elle-même
    for task in tasks:
        for predecessor in task.predecessors:
            if predecessor not in tasks_map or predecessor == task.task_id:
                return False

    return True