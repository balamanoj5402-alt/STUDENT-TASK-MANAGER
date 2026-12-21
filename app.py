import streamlit as st
from task_operations import add_task, edit_task, complete_task, delete_task

st.set_page_config(
    page_title="Student Task Manager",
    page_icon="📚",
    layout="wide"
)

if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.title("📚 Student Task Manager")
st.write("Manage your daily tasks easily!")
st.divider()

# Add Task
st.subheader("➕ Add New Task")

new_task = st.text_input("Enter your task", key="new_task")

if st.button("Add Task"):
    if new_task.strip():
        add_task(st.session_state.tasks, new_task.strip())
        st.success("Task added successfully!")
        st.rerun()
    else:
        st.warning("Please enter a task.")

st.divider()

col1, col2 = st.columns(2)

# Pending Tasks
with col1:
    st.subheader("📝 Pending Tasks")

    pending = [t for t in st.session_state.tasks if not t["completed"]]

    if pending:
        for task in pending:
            st.write(f'{task["id"]}. {task["title"]}')

            new_title = st.text_input(
                "Edit task",
                value=task["title"],
                key=f'edit_{task["id"]}'
            )

            if st.button("Save Edit", key=f'save_{task["id"]}'):
                edit_task(
                    st.session_state.tasks,
                    task["id"],
                    new_title
                )
                st.success("Task updated!")
                st.rerun()

            if st.button("Complete", key=f'complete_{task["id"]}'):
                complete_task(st.session_state.tasks, task["id"])
                st.success("Task completed!")
                st.rerun()

            if st.button("Delete", key=f'delete_{task["id"]}'):
                delete_task(st.session_state.tasks, task["id"])
                st.success("Task deleted!")
                st.rerun()
    else:
        st.info("No pending tasks")

# Completed Tasks
with col2:
    st.subheader("✅ Completed Tasks")

    completed = [t for t in st.session_state.tasks if t["completed"]]

    if completed:
        for task in completed:
            st.write("✔️", task["title"])
    else:
        st.info("No completed tasks")
