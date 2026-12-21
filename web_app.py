
import streamlit as st
import database

database.create_database()

st.set_page_config(
    page_title="Student Task Manager",
    page_icon="📚",
    layout="wide"
)

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "completed" not in st.session_state:
    st.session_state.completed = []

st.title("📚 Student Task Manager")
st.write("Manage your daily tasks easily!")

st.divider()

st.subheader("➕ Add New Task")

new_task = st.text_input("Enter your task")
description = st.text_area("Enter task description")

if st.button("Add Task"):
    if new_task.strip():
        database.add_task(new_task, description)
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task.")

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.subheader("📋 Pending Tasks")

    tasks = database.get_tasks()

    pending_tasks = [
        task for task in tasks
        if task[3] == "Pending"
    ]

    if pending_tasks:
        for task in pending_tasks:
            st.write(task[1])
            st.caption(task[2])

            if st.button("Complete", key=f"complete_{task[0]}"):
                database.complete_task(task[0])
                st.rerun()

            if st.button("Delete", key=f"delete_{task[0]}"):
                database.delete_task(task[0])
                st.rerun()
    else:
        st.info("No pending tasks")
with col2:
    st.subheader("✅ Completed Tasks")

    tasks = database.get_tasks()

    completed_tasks = [
        task for task in tasks
        if task[3] == "Completed"
    ]

    if completed_tasks:
        for task in completed_tasks:
            st.write("✔️", task[1])
    else:
        st.info("No completed tasks")
