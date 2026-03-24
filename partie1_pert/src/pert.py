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
                
def compute_earliest_start(tasks, tasks_map):
    # Les tâches sans prédécesseur commencent à 0
    for task in tasks:
        if not task.predecessors:
            task.earliest_start = 0

    # Tant qu'il reste des tâches sans date au plus tôt
    while any(task.earliest_start is None for task in tasks):
        for task in tasks:
            # On ignore les tâches déjà traitées
            if task.earliest_start is not None:
                continue

            # Vérifier si tous les prédécesseurs ont déjà un earliest_start
            all_predecessors_have_earliest_start = True
            predecessors_finish_times = []

            for predecessor_id in task.predecessors:
                predecessor_task = tasks_map[predecessor_id]

                if predecessor_task.earliest_start is None:
                    all_predecessors_have_earliest_start = False
                    break

                predecessors_finish_times.append(
                    predecessor_task.earliest_start + predecessor_task.duration
                )

            # Si tous les prédécesseurs ont une date au plus tôt, alors on peut calculer celle de la tâche
            if all_predecessors_have_earliest_start:
                task.earliest_start = max(predecessors_finish_times)
                
def compute_successors(tasks, tasks_map):
    for task in tasks:
        task.successors = []
        
    for task in tasks:
        for predecessor_id in task.predecessors:
            predecessor_task = tasks_map[predecessor_id]
            predecessor_task.successors.append(task.task_id)
            
def compute_latest_start(tasks, tasks_map):
    # Les tâches sans successeur ont comme date au plus tard leur date au plus tôt
    for task in tasks:
        if not task.successors:
            task.latest_start = task.earliest_start

    # Tant qu'il reste des tâches sans date au plus tard
    while any(task.latest_start is None for task in tasks):
        for task in tasks:
            # On ignore les tâches déjà traitées
            if task.latest_start is not None:
                continue

            # Vérifier si tous les successeurs ont déjà un latest_start
            all_successors_have_latest_start = True
            successors_latest_start_times = []

            for successor_id in task.successors:
                successor_task = tasks_map[successor_id]

                if successor_task.latest_start is None:
                    all_successors_have_latest_start = False
                    break

                successors_latest_start_times.append(
                    successor_task.latest_start - task.duration
                )

            # Si tous les successeurs ont une date au plus tard, alors on peut calculer celle de la tâche
            if all_successors_have_latest_start:
                task.latest_start = min(successors_latest_start_times)
                
def compute_total_float_and_set_is_critical(tasks):
    for task in tasks:
        task.total_float = task.latest_start - task.earliest_start
        task.is_critical = (task.total_float == 0)
        

    