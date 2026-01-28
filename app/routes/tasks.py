from flask import Blueprint, render_template, request, redirect, url_for, session
from app import db
from app.models import Task

tasks_bp = Blueprint('tasks', __name__, url_prefix='/tasks')

@tasks_bp.route('/')
def tasks():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    tasks = Task.query.filter_by(user_id=session['user_id']).all()
    return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    task = Task(title=title, user_id=session['user_id'])
    db.session.add(task)
    db.session.commit()
    return redirect(url_for('tasks.tasks'))

@tasks_bp.route('/update/<int:id>')
def update(id):
    task = Task.query.get_or_404(id)

    if task.status == 'Pending':
        task.status = 'Ongoing'
    elif task.status == 'Ongoing':
        task.status = 'Done'
    else:
        task.status = 'Pending'

    db.session.commit()
    return redirect(url_for('tasks.tasks'))

@tasks_bp.route('/delete/<int:id>')
def delete(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('tasks.tasks'))
