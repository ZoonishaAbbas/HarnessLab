from flask import Flask, request, redirect, url_for, render_template_string, g
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.config['DATABASE'] = os.path.join(app.root_path, 'tasks.db')
app.config['SECRET_KEY'] = 'your-secret-key'

# ---------- Database helpers ----------
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

app.teardown_appcontext(close_db)

def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
    ''')
    db.commit()

# ---------- Routes ----------
@app.route('/')
def index():
    return redirect(url_for('dashboard'))

@app.route('/dashboard')
@app.route('/dashboard/<status>')
def dashboard(status='all'):
    db = get_db()
    if status == 'completed':
        tasks = db.execute('SELECT * FROM tasks WHERE completed = 1 ORDER BY created_at DESC').fetchall()
    elif status == 'pending':
        tasks = db.execute('SELECT * FROM tasks WHERE completed = 0 ORDER BY created_at DESC').fetchall()
    else:
        tasks = db.execute('SELECT * FROM tasks ORDER BY created_at DESC').fetchall()

    total = db.execute('SELECT COUNT(*) FROM tasks').fetchone()[0]
    completed = db.execute('SELECT COUNT(*) FROM tasks WHERE completed = 1').fetchone()[0]
    pending = db.execute('SELECT COUNT(*) FROM tasks WHERE completed = 0').fetchone()[0]

    return render_template_string(BASE_TEMPLATE, tasks=tasks, total=total,
                                  completed=completed, pending=pending,
                                  current_status=status)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    if title:
        db = get_db()
        db.execute('INSERT INTO tasks (title, description, completed, created_at) VALUES (?, ?, 0, ?)',
                   (title, description, datetime.utcnow().isoformat()))
        db.commit()
    return redirect(url_for('dashboard'))

@app.route('/complete/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    db = get_db()
    db.execute('UPDATE tasks SET completed = 1 WHERE id = ?', (task_id,))
    db.commit()
    return redirect(request.referrer or url_for('dashboard'))

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    db = get_db()
    db.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    db.commit()
    return redirect(request.referrer or url_for('dashboard'))

# ---------- Templates ----------
BASE_TEMPLATE = '''
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>To-Do Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <!-- Bootstrap CDN -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { padding-top: 56px; }
        .sidebar { height: 100vh; position: fixed; top: 56px; left: 0; width: 200px; background: #f8f9fa; padding-top: 1rem; }
        .content { margin-left: 220px; padding: 1rem; }
        .card { margin-bottom: 1rem; }
        .task-completed { text-decoration: line-through; color: gray; }
    </style>
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark bg-dark fixed-top">
  <div class="container-fluid">
    <a class="navbar-brand" href="{{ url_for('dashboard') }}">To-Do Dashboard</a>
  </div>
</nav>

<div class="sidebar">
    <ul class="nav flex-column">
        <li class="nav-item"><a class="nav-link {% if current_status == 'all' %}active{% endif %}" href="{{ url_for('dashboard') }}">All Tasks</a></li>
        <li class="nav-item"><a class="nav-link {% if current_status == 'pending' %}active{% endif %}" href="{{ url_for('dashboard', status='pending') }}">Pending</a></li>
        <li class="nav-item"><a class="nav-link {% if current_status == 'completed' %}active{% endif %}" href="{{ url_for('dashboard', status='completed') }}">Completed</a></li>
    </ul>
</div>

<div class="content">
    <div class="row">
        <div class="col-md-4"><div class="card text-white bg-primary"><div class="card-body"><h5 class="card-title">Total Tasks</h5><p class="card-text">{{ total }}</p></div></div></div>
        <div class="col-md-4"><div class="card text-white bg-success"><div class="card-body"><h5 class="card-title">Completed</h5><p class="card-text">{{ completed }}</p></div></div></div>
        <div class="col-md-4"><div class="card text-white bg-warning"><div class="card-body"><h5 class="card-title">Pending</h5><p class="card-text">{{ pending }}</p></div></div></div>
    </div>

    <h3 class="mt-4">Add New Task</h3>
    <form action="{{ url_for('add_task') }}" method="post" class="row g-3">
        <div class="col-md-4"><input type="text" name="title" class="form-control" placeholder="Title" required></div>
        <div class="col-md-6"><input type="text" name="description" class="form-control" placeholder="Description"></div>
        <div class="col-md-2"><button type="submit" class="btn btn-primary w-100">Add</button></div>
    </form>

    <h3 class="mt-4">Task List</h3>
    {% if tasks %}
    <table class="table table-striped">
        <thead>
            <tr><th>#</th><th>Title</th><th>Description</th><th>Status</th><th>Created At</th><th>Actions</th></tr>
        </thead>
        <tbody>
        {% for task in tasks %}
            <tr class="{% if task.completed %}task-completed{% endif %}">
                <td>{{ task.id }}</td>
                <td>{{ task.title }}</td>
                <td>{{ task.description }}</td>
                <td>{{ 'Completed' if task.completed else 'Pending' }}</td>
                <td>{{ task.created_at }}</td>
                <td>
                    {% if not task.completed %}
                    <form action="{{ url_for('complete_task', task_id=task.id) }}" method="post" style="display:inline;">
                        <button type="submit" class="btn btn-sm btn-success">Mark Done</button>
                    </form>
                    {% endif %}
                    <form action="{{ url_for('delete_task', task_id=task.id) }}" method="post" style="display:inline;">
                        <button type="submit" class="btn btn-sm btn-danger">Delete</button>
                    </form>
                </td>
            </tr>
        {% endfor %}
        </tbody>
    </table>
    {% else %}
    <p>No tasks found.</p>
    {% endif %}
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
'''
if __name__ == "__main__":
    with app.app_context():
        init_db()

    app.run(debug=True)