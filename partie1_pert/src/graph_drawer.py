"""
Affichage du graphe PERT avec Graphviz.
L'image est enregistrée automatiquement dans le dossier outputs/.
"""

from pathlib import Path
from graphviz import Digraph


def draw_pert_graph(tasks, tasks_map, filename_output):
    # Création du graphe orienté
    dot = Digraph(comment="PERT Graph", format="png")

    # Orientation horizontale : gauche -> droite
    dot.attr(rankdir="LR")

    # Style global
    dot.attr(
        "graph",
        splines="ortho",
        nodesep="0.8",
        ranksep="1.0",
        bgcolor="white"
    )
    dot.attr(
        "node",
        shape="plaintext",
        fontname="Helvetica"
    )
    dot.attr(
        "edge",
        fontname="Helvetica",
        arrowsize="0.8"
    )

    # Ajouter les nœuds
    for task in tasks:
        border_color = "red" if task.is_critical else "black"
        text_color = "red" if task.is_critical else "black"
        fill_color = "#fff5f5" if task.is_critical else "white"

        # Nœud HTML-like en 3 parties
        label = f"""<
        <TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="6" COLOR="{border_color}" BGCOLOR="{fill_color}">
            <TR>
                <TD COLSPAN="2"><B><FONT COLOR="{text_color}">{task.task_id}</FONT></B></TD>
            </TR>
            <TR>
                <TD><FONT COLOR="black">{task.earliest_start}</FONT></TD>
                <TD><FONT COLOR="black">{task.latest_start}</FONT></TD>
            </TR>
        </TABLE>
        >"""

        dot.node(str(task.task_id), label=label)

    # Ajouter les arêtes
    for task in tasks:
        for predecessor_id in task.predecessors:
            predecessor_task = tasks_map[predecessor_id]

            # Arc critique si :
            # - les deux tâches sont critiques
            # - la tâche courante commence exactement à la fin du prédécesseur
            is_critical_edge = (
                predecessor_task.is_critical
                and task.is_critical
                and task.earliest_start == predecessor_task.earliest_start + predecessor_task.duration
            )

            if is_critical_edge:
                dot.edge(
                    str(predecessor_id),
                    str(task.task_id),
                    color="red",
                    penwidth="2.2"
                )
            else:
                dot.edge(
                    str(predecessor_id),
                    str(task.task_id),
                    color="black",
                    penwidth="1.2"
                )

    # Construire le chemin de sortie
    base_dir = Path(__file__).resolve().parent.parent
    output_dir = base_dir / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / filename_output

    # Graphviz ajoute lui-même l'extension selon format="png"
    dot.render(filename=str(output_path), cleanup=True)