def topological_sort(tasks):

    dependencies = {task["task_id"]: task["depends_on"].copy() for task in tasks}

    completed_tasks = set()

    ready_tasks = [task_id for task_id, deps in dependencies.items() if not deps]

    execution_order = []

    while ready_tasks:
        current_task = ready_tasks.pop(0)

        if current_task in completed_tasks:
            continue

        completed_tasks.add(current_task)
        execution_order.append(current_task)

        for task_id, deps in dependencies.items():
            if current_task in deps:
                deps.remove(current_task)

                if not deps:
                    ready_tasks.append(task_id)

    if len(completed_tasks) != len(tasks):
        raise ValueError("Circular dependency detected!")

    return execution_order


tasks = [
    {"task_id": 1, "depends_on": []},
    {"task_id": 2, "depends_on": [1]},
    {"task_id": 3, "depends_on": [1]},
    {"task_id": 4, "depends_on": [2, 3]},
]

# tasks = [{"task_id": 1, "depends_on": [2]}, {"task_id": 2, "depends_on": [1]}]

result = topological_sort(tasks)

print(result)
