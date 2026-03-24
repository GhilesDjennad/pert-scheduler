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

def compute_levels(tasks, task_map):
    # Les tâches sans prédécesseur sont au niveau 0
    for task in tasks:
        if not task.predecessors:
            task.level = 0

    # On continue tant qu'il reste des tâches sans niveau
    while any(task.level is None for task in tasks):
        for task in tasks:
            # On ignore les tâches déjà traitées
            if task.level is not None:
                continue

            # Vérifier si tous les prédécesseurs ont déjà un niveau
            all_predecessors_have_level = True
            predecessors_levels = []

            for predecessor_id in task.predecessors:
                predecessor_task = task_map[predecessor_id]

                if predecessor_task.level is None:
                    all_predecessors_have_level = False
                    break

                predecessors_levels.append(predecessor_task.level)

            # Si tous les prédécesseurs ont un niveau, alors on peut calculer celui de la tâche
            if all_predecessors_have_level:
                task.level = max(predecessors_levels) + 1