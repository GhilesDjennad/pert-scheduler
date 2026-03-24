from src.models import Task

t1 = Task(1, "Task 1", 15, [2, 3])
t2 = Task(2, "Task 2", 15, [1, 3])
t3 = Task(3, "Task 3", 15, [1, 2])

print(t1.predecessors)