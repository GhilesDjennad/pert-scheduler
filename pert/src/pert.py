"""
Fonctions de calcul liées à l'ordonnancement PERT.
"""

def validate_tasks(tasks, tasks_map):
    # Vérifie que chaque identifiant de tâche est unique
    for i in range(len(tasks) - 1):
        task_id = tasks[i].task_id
        for j in range(i + 1, len(tasks)):
            if tasks[j].task_id == task_id:
                return False

    # Vérifie que :
    # - le nom de la tâche n'est pas vide
    # - la durée est valide (non négative)
    # - la liste des prédécesseurs est bien une liste
    for task in tasks:
        if task.name == "" or task.duration < 0 or not isinstance(task.predecessors, list):
            return False

    # Vérifie que :
    # - chaque prédécesseur existe bien dans le dictionnaire des tâches
    # - une tâche ne dépend pas d'elle-même
    for task in tasks:
        for predecessor in task.predecessors:
            if predecessor not in tasks_map or predecessor == task.task_id:
                return False

    # Si toutes les vérifications passent, les données sont valides
    return True


def compute_levels(tasks, task_map):
    # Attribue le niveau 0 aux tâches sans prédécesseur
    for task in tasks:
        if not task.predecessors:
            task.level = 0

    # Continue tant qu'il reste des tâches sans niveau
    while any(task.level is None for task in tasks):
        for task in tasks:
            # Ignore les tâches dont le niveau est déjà calculé
            if task.level is not None:
                continue

            # Vérifie si tous les prédécesseurs ont déjà un niveau
            all_predecessors_have_level = True
            predecessors_levels = []

            for predecessor_id in task.predecessors:
                predecessor_task = task_map[predecessor_id]

                if predecessor_task.level is None:
                    all_predecessors_have_level = False
                    break

                predecessors_levels.append(predecessor_task.level)

            # Si tous les prédécesseurs ont un niveau,
            # le niveau de la tâche courante est :
            # max(niveaux des prédécesseurs) + 1
            if all_predecessors_have_level:
                task.level = max(predecessors_levels) + 1


def compute_earliest_start(tasks, tasks_map):
    # Les tâches sans prédécesseur commencent au plus tôt à la date 0
    for task in tasks:
        if not task.predecessors:
            task.earliest_start = 0

    # Continue tant qu'il reste des tâches sans date au plus tôt
    while any(task.earliest_start is None for task in tasks):
        for task in tasks:
            # Ignore les tâches déjà traitées
            if task.earliest_start is not None:
                continue

            # Vérifie si tous les prédécesseurs ont déjà une date au plus tôt
            all_predecessors_have_earliest_start = True
            predecessors_finish_times = []

            for predecessor_id in task.predecessors:
                predecessor_task = tasks_map[predecessor_id]

                if predecessor_task.earliest_start is None:
                    all_predecessors_have_earliest_start = False
                    break

                # Date de fin au plus tôt du prédécesseur
                predecessors_finish_times.append(
                    predecessor_task.earliest_start + predecessor_task.duration
                )

            # Si tous les prédécesseurs sont calculés,
            # la tâche commence au plus tôt à la plus grande
            # date de fin de ses prédécesseurs
            if all_predecessors_have_earliest_start:
                task.earliest_start = max(predecessors_finish_times)


def compute_successors(tasks, tasks_map):
    # Réinitialise d'abord la liste des successeurs de chaque tâche
    for task in tasks:
        task.successors = []

    # Reconstruit les successeurs à partir des prédécesseurs
    # Si une tâche B a A comme prédécesseur,
    # alors B est un successeur de A
    for task in tasks:
        for predecessor_id in task.predecessors:
            predecessor_task = tasks_map[predecessor_id]
            predecessor_task.successors.append(task.task_id)


def compute_latest_start(tasks, tasks_map):
    # Les tâches sans successeur sont des tâches finales :
    # leur date au plus tard est égale à leur date au plus tôt
    for task in tasks:
        if not task.successors:
            task.latest_start = task.earliest_start

    # Continue tant qu'il reste des tâches sans date au plus tard
    while any(task.latest_start is None for task in tasks):
        for task in tasks:
            # Ignore les tâches déjà traitées
            if task.latest_start is not None:
                continue

            # Vérifie si tous les successeurs ont déjà une date au plus tard
            all_successors_have_latest_start = True
            successors_latest_start_times = []

            for successor_id in task.successors:
                successor_task = tasks_map[successor_id]

                if successor_task.latest_start is None:
                    all_successors_have_latest_start = False
                    break

                # Date de début au plus tard possible pour la tâche courante
                # afin que son successeur puisse commencer à temps
                successors_latest_start_times.append(
                    successor_task.latest_start - task.duration
                )

            # Si tous les successeurs sont calculés,
            # la tâche commence au plus tard à la plus petite
            # valeur autorisée par ses successeurs
            if all_successors_have_latest_start:
                task.latest_start = min(successors_latest_start_times)


def compute_total_float_and_set_is_critical(tasks):
    # Calcule la marge totale de chaque tâche
    # puis marque comme critique toute tâche de marge nulle
    for task in tasks:
        task.total_float = task.latest_start - task.earliest_start
        task.is_critical = (task.total_float == 0)