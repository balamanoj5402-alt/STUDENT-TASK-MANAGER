
import database

def add_task(tasks, title):
    database.add_task(title, "")
    return True

def edit_task(tasks, task_id, new_title):
    database.update_task(task_id, new_title, "", "Pending")
    return True

def complete_task(tasks, task_id):
    database.complete_task(task_id)
    return True

def delete_task(tasks, task_id):
    database.delete_task(task_id)
    return True

def get_all_tasks():
    return database.get_tasks()
