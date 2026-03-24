from src.loader import load_data, build_task_map

tasks = load_data("tasks.json")

for task in tasks:
    print(task)


tasks_map = build_task_map(tasks)
print(tasks_map[3])