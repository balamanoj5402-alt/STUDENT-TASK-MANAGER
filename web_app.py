
import streamlit as st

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

if st.button("Add Task"):
    if new_task.strip():
        st.session_state.tasks.append(new_task)
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Pending Tasks")

    if st.session_state.tasks:
        for i, task in enumerate(st.session_state.tasks):
            st.write(f"{i+1}. {task}")

            if st.button("Complete", key=f"complete_{i}"):
                st.session_state.completed.append(task)
                st.session_state.tasks.pop(i)
                st.rerun()
    else:
        st.info("No pending tasks")

with col2:
    st.subheader("✅ Completed Tasks")

    if st.session_state.completed:
        for task in st.session_state.completed:
            st.write("✔️", task)
    else:
        st.info("No completed tasks")
