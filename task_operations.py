def add_task(tasks, title):
    """Add a new task."""
    task = {
        "id": max([t["id"] for t in tasks], default=0) + 1,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    return task


def edit_task(tasks, task_id, new_title):
    """Edit an existing task."""
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_title
            return True
    return False


def complete_task(tasks, task_id):
    """Mark a task as completed."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False


def delete_task(tasks, task_id):
    """Delete a task."""
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False


# Basic testing
if __name__ == "__main__":
    tasks = []

    add_task(tasks, "Learn Python")
    add_task(tasks, "Practice Git")

    print("Added Tasks:", tasks)

    edit_task(tasks, 1, "Learn Advanced Python")
    print("After Editing:", tasks)

    complete_task(tasks, 1)
    print("After Completing:", tasks)

    delete_task(tasks, 2)
    print("After Deleting:", tasks)