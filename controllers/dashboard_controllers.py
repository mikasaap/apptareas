from flask import Blueprint, render_template, request, redirect, url_for, session
from models.database import get_db_connection
#from flask_login import login_required
dashboard_bp = Blueprint('dashboard', __name__, template_folder='../views/dashboard', url_prefix='/dashboard')


@dashboard_bp.route('/')
#@login_required
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('dashboard/index.html', tasks=tasks)

@dashboard_bp.route('/new', methods=['GET', 'POST'])
def new_task():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        user_id = session.get('user_id')  # Asegúrate de que el usuario esté autenticado
        conn = get_db_connection()
        conn.execute('INSERT INTO tasks (title, description, user_id) VALUES (?, ?, ?)',
                     (title, description, user_id))
        conn.commit()
        conn.close()
        return redirect(url_for('dashboard.index'))
    return render_template('dashboard/formtask.html')

@dashboard_bp.route('/edit/<int:task_id>')
def edit_task(task_id):
    conn = get_db_connection()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    conn.close()
    if task is None:
        return 'Tarea no encontrada', 404
    return render_template('dashboard/formtask.html', task=task)

@dashboard_bp.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard.index'))