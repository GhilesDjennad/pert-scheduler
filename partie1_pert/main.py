from src.loader import load_data, build_task_map
from src.pert import validate_tasks, compute_levels

tasks = load_data("tasks.json")
tasks_map = build_task_map(tasks)

if validate_tasks(tasks, tasks_map):
    compute_levels(tasks, tasks_map)

    for task in tasks:
        print(task)
else:
    print("Les données sont invalides.")