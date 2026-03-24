from src.loader import load_data, build_task_map

tasks = load_data("tasks.json")

tasks_map = build_task_map(tasks)