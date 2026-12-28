import streamlit as st
import uuid
import datetime

# Initialize session state for tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

def add_task(title: str, description: str = ""):
    """Add a new task to the session state."""
    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "description": description,
        "created_at": datetime.datetime.now(),
        "completed": False,
    }
    st.session_state.tasks.append(task)

def delete_task(task_id: str):
    """Delete a task by its ID."""
    st.session_state.tasks = [t for t in st.session_state.tasks if t["id"] != task_id]

def toggle_complete(task_id: str):
    """Toggle the completion status of a task."""
    for task in st.session_state.tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break

def render_task(task):
    """Render a single task with controls."""
    col1, col2, col3 = st.columns([0.6, 0.2, 0.2])
    with col1:
        status = "✅" if task["completed"] else "❌"
        st.markdown(f"**{status} {task['title']}**")
        if task["description"]:
            st.caption(task["description"])
        st.caption(f"Created: {task['created_at'].strftime('%Y-%m-%d %H:%M:%S')}")
    with col2:
        if st.button("✓" if not task["completed"] else "✗", key=f"toggle_{task['id']}"):
            toggle_complete(task["id"])
    with col3:
        if st.button("🗑️", key=f"delete_{task['id']}"):
            delete_task(task["id"])

def main():
    st.set_page_config(page_title="To-Do List Dashboard", layout="wide")
    st.title("🗒️ To-Do List Dashboard")

    # Input form for new tasks
    with st.form("add_task_form", clear_on_submit=True):
        title = st.text_input("Task Title", max_chars=100)
        description = st.text_area("Description (optional)", max_chars=500)
        submitted = st.form_submit_button("Add Task")
        if submitted:
            if title.strip():
                try:
                    add_task(title.strip(), description.strip())
                    st.success("Task added successfully!")
                except Exception as e:
                    st.error(f"Error adding task: {e}")
            else:
                st.warning("Task title cannot be empty.")

    st.markdown("---")

    # Display tasks
    if st.session_state.tasks:
        st.subheader("Current Tasks")
        for task in st.session_state.tasks:
            try:
                render_task(task)
                st.markdown("---")
            except Exception as e:
                st.error(f"Error rendering task {task['id']}: {e}")
    else:
        st.info("No tasks yet. Add a task above!")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        st.error(f"Unexpected error: {e}")