"""
Affichage du graphe PERT avec mise en évidence du chemin critique.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Circle

def draw_pert_graph(tasks, tasks_map, filename_output):
    graph = nx.DiGraph()

    # Ajout des nœuds
    for task in tasks:
        graph.add_node(task.task_id)

    # Ajout des arcs et détection des arcs critiques
    normal_edges = []
    critical_edges = []

    for task in tasks:
        for predecessor_id in task.predecessors:
            graph.add_edge(predecessor_id, task.task_id)

            predecessor_task = tasks_map[predecessor_id]

            # Arc critique si :
            # - les deux tâches sont critiques
            # - la tâche courante commence exactement à la fin du prédécesseur
            if (
                predecessor_task.is_critical
                and task.is_critical
                and task.earliest_start == predecessor_task.earliest_start + predecessor_task.duration
            ):
                critical_edges.append((predecessor_id, task.task_id))
            else:
                normal_edges.append((predecessor_id, task.task_id))

    # Positionnement horizontal par niveaux
    # x = niveau, y = position verticale dans le niveau
    pos = {}
    levels = {}

    for task in tasks:
        levels.setdefault(task.level, []).append(task)

    x_gap = 4.0
    y_gap = 3.0

    for level in sorted(levels.keys()):
        level_tasks = sorted(levels[level], key=lambda t: t.task_id)
        n = len(level_tasks)

        # Centrage vertical des tâches d'un même niveau
        y_start = (n - 1) * y_gap / 2

        for index, task in enumerate(level_tasks):
            x = level * x_gap
            y = y_start - index * y_gap
            pos[task.task_id] = (x, y)

    # Figure
    _, ax = plt.subplots(figsize=(14, 8))
    ax.set_aspect("equal")
    ax.axis("off")

    # Dessin des arcs normaux
    nx.draw_networkx_edges(
        graph,
        pos,
        edgelist=normal_edges,
        edge_color="#444444",
        width=1.8,
        arrows=True,
        arrowsize=22,
        arrowstyle="-|>",
        min_source_margin=20,
        min_target_margin=20,
        ax=ax,
    )

    # Dessin des arcs critiques
    nx.draw_networkx_edges(
        graph,
        pos,
        edgelist=critical_edges,
        edge_color="#d62828",
        width=2.8,
        arrows=True,
        arrowsize=24,
        arrowstyle="-|>",
        min_source_margin=20,
        min_target_margin=20,
        ax=ax,
    )

    # Dessin manuel des nœuds
    radius = 0.62

    for task in tasks:
        x, y = pos[task.task_id]

        # Style du contour selon criticité
        edge_color = "#d62828" if task.is_critical else "#1f1f1f"
        face_color = "#fff5f5" if task.is_critical else "#ffffff"

        # Cercle principal
        circle = Circle(
            (x, y),
            radius=radius,
            facecolor=face_color,
            edgecolor=edge_color,
            linewidth=2.2,
            zorder=3,
        )
        ax.add_patch(circle)

        # Ligne horizontale
        ax.plot(
            [x - radius * 0.94, x + radius * 0.94],
            [y, y],
            color=edge_color,
            linewidth=1.5,
            zorder=4,
        )

        # Ligne verticale uniquement sur la partie basse
        ax.plot(
            [x, x],
            [y - radius * 0.94, y],
            color=edge_color,
            linewidth=1.5,
            zorder=4,
        )

        # Texte haut : id
        ax.text(
            x,
            y + radius * 0.34,
            str(task.task_id),
            ha="center",
            va="center",
            fontsize=11,
            fontweight="bold",
            color=edge_color,
            zorder=5,
        )

        # Bas gauche : date au plus tôt
        ax.text(
            x - radius * 0.28,
            y - radius * 0.42,
            str(task.earliest_start),
            ha="center",
            va="center",
            fontsize=9,
            color="#111111",
            zorder=5,
        )

        # Bas droite : date au plus tard
        ax.text(
            x + radius * 0.28,
            y - radius * 0.42,
            str(task.latest_start),
            ha="center",
            va="center",
            fontsize=9,
            color="#111111",
            zorder=5,
        )

    # Titre
    ax.set_title("Diagramme PERT - Chemin critique en rouge", fontsize=15, pad=20)

    # Ajustement des marges visuelles
    if pos:
        xs = [coord[0] for coord in pos.values()]
        ys = [coord[1] for coord in pos.values()]
        ax.set_xlim(min(xs) - 2.0, max(xs) + 2.5)
        ax.set_ylim(min(ys) - 2.0, max(ys) + 2.0)

    # Enregistrement dans outputs/
    base_dir = Path(__file__).resolve().parent.parent
    output_dir = base_dir / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / filename_output
    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    plt.show()