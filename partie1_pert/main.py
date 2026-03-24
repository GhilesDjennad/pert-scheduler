from src.loader import load_data, build_task_map
from src.pert import (
    validate_tasks,
    compute_levels,
    compute_earliest_start,
    compute_successors,
    compute_latest_start,
    compute_total_float_and_set_is_critical
)
from src.graph_drawer import draw_pert_graph

filename = "tasks"

tasks = load_data(filename + ".json")
tasks_map = build_task_map(tasks)

if validate_tasks(tasks, tasks_map):
    compute_levels(tasks, tasks_map)
    compute_earliest_start(tasks, tasks_map)
    compute_successors(tasks, tasks_map)
    compute_latest_start(tasks, tasks_map)
    compute_total_float_and_set_is_critical(tasks)

    for task in tasks:
        print(task)

    draw_pert_graph(tasks, tasks_map, filename + "_output")
else:
    print("Les données sont invalides.")