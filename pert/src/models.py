"""
Structures de données pour la modélisation des tâches du projet PERT.
"""

class Task:
    def __init__(self, task_id, name, duration, predecessors):
        # Identifiant unique de la tâche
        self.task_id = task_id
        
        # Nom descriptif de la tâche
        self.name = name
        
        # Durée de la tâche
        self.duration = duration
        
        # Liste des identifiants des tâches prédécesseurs
        self.predecessors = predecessors
        
        # Liste des identifiants des tâches successeurs
        # Cette liste est calculée plus tard à partir des prédécesseurs
        self.successors = []
        
        # Date de début au plus tôt
        # Calculée après l'analyse du réseau PERT
        self.earliest_start = None
        
        # Date de début au plus tard
        # Calculée après l'analyse inverse du réseau
        self.latest_start = None
        
        # Marge totale de la tâche
        self.total_float = None
        
        # Indique si la tâche est critique ou non
        self.is_critical = False
        
        # Niveau de la tâche dans le graphe PERT
        self.level = None

    def __repr__(self):
        # Représentation technique de l'objet (débogage)
        return (
            f"Task(id={self.task_id}, name='{self.name}', duration={self.duration}, "
            f"predecessors={self.predecessors}, successors={self.successors}, "
            f"earliest_start={self.earliest_start}, latest_start={self.latest_start}, "
            f"total_float={self.total_float}, is_critical={self.is_critical}, "
            f"level={self.level})"
        )

    def __str__(self):
        # Représentation lisible de la tâche,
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