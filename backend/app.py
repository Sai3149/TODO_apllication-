from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Create database connection
def get_db_connection():
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table if not exists
conn = get_db_connection()

conn.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    completed INTEGER DEFAULT 0
)
''')

conn.commit()
conn.close()

# Get all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = get_db_connection()

    tasks = conn.execute('SELECT * FROM tasks').fetchall()

    conn.close()

    return jsonify([dict(task) for task in tasks])

# Add new task
@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    task = data.get('task')

    conn = get_db_connection()

    conn.execute(
        'INSERT INTO tasks (task) VALUES (?)',
        (task,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task added successfully"
    })

# Delete task
@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):

    conn = get_db_connection()

    conn.execute(
        'DELETE FROM tasks WHERE id = ?',
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task deleted successfully"
    })

# Mark task completed
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):

    conn = get_db_connection()

    conn.execute(
        'UPDATE tasks SET completed = 1 WHERE id = ?',
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task completed"
    })
    # Edit task
@app.route('/tasks/edit/<int:id>', methods=['PUT'])
def edit_task(id):

    data = request.json
    updated_task = data.get('task')

    conn = get_db_connection()

    conn.execute(
    'UPDATE tasks SET task = ?, completed = 0 WHERE id = ?',
    (updated_task, id)
)

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task updated successfully"
    })

if __name__ == '__main__':
    app.run(debug=True)