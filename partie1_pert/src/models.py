"""
Structures de données pour la modélisation des tâches du projet PERT.
"""

class Task:
    def __init__(self, task_id, name, duration, predecessors):
        self.task_id = task_id
        self.name = name
        self.duration = duration
        self.predecessors = predecessors
        
        self.successors = []
        self.earliest_start = None
        self.latest_start = None
        self.total_float = None
        self.is_critical = False
        self.level = None

    def __repr__(self):
        return (
            f"Task(id={self.task_id}, name='{self.name}', duration={self.duration}, "
            f"predecessors={self.predecessors}, successors={self.successors} , earliest_start={self.earliest_start}, "
            f"latest_start={self.latest_start}, total_float={self.total_float}, "
            f"is_critical={self.is_critical}), level={self.level}"
        )

    def __str__(self):
        return (
            f"Tâche {self.task_id} - {self.name}\n"
            f"  Durée : {self.duration}\n"
            f"  Prédécesseurs : {self.predecessors}\n"
            f"  Successeurs : {self.successors}\n"
            f"  Début au plus tôt : {self.earliest_start}\n"
            f"  Début au plus tard : {self.latest_start}\n"
            f"  Marge totale : {self.total_float}\n"
            f"  Critique : {self.is_critical}\n"
            f"  Niveau : {self.level}\n"
        )