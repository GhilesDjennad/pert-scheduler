from src.loader import load_data

tasks = load_data("tasks.json")

for task in tasks:
    print(task)
