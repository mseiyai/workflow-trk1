VALID_STATUSES = ("pending", "in_progress", "done")


def filter_tasks(tasks, status=None):
    if status is not None and status not in VALID_STATUSES:
        raise ValueError(f"Unknown status filter: {status}")

    if status is None:
        return list(tasks)

    matching_tasks = []

    for task in tasks:
        if task["status"] == status:
            matching_tasks.append(task)

    return matching_tasks
