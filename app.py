from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Sample data matching the design
TODOS = [
    {
        "id": 1,
        "text": "Go to gym",
        "date": "2023-02-05",
        "priority": "low",
        "tag": "Health",
        "completed": False,
        "list": "Life"
    },
    {
        "id": 2,
        "text": "Take out the bins",
        "date": "2023-02-04",
        "priority": "high",
        "tag": "Home",
        "completed": False,
        "list": "Life"
    },
    {
        "id": 3,
        "text": "Buy groceries",
        "date": "2023-02-04",
        "priority": "mid",
        "tag": "Shopping",
        "completed": True,
        "list": "Life"
    },
    {
        "id": 4,
        "text": "Read book",
        "date": "2023-02-04",
        "priority": "low",
        "tag": "Personal",
        "completed": True,
        "list": "Life"
    }
]

LISTS = ["Life", "Work"]


@app.route('/')
def index():
    return render_template('students.html', todos=TODOS, lists=LISTS)


@app.route('/api/todos', methods=['GET', 'POST'])
def handle_todos():
    if request.method == 'GET':
        return jsonify(TODOS)
    elif request.method == 'POST':
        data = request.json
        new_id = max([todo['id'] for todo in TODOS], default=0) + 1
        new_todo = {
            "id": new_id,
            "text": data.get('text', ''),
            "date": data.get('date', datetime.today().strftime('%Y-%m-%d')),
            "priority": data.get('priority', 'mid'),
            "tag": data.get('tag', 'General'),
            "completed": False,
            "list": data.get('list', 'Life')
        }
        TODOS.append(new_todo)
        return jsonify(new_todo), 201


@app.route('/api/todos/<int:todo_id>', methods=['PUT', 'DELETE'])
def handle_todo(todo_id):
    todo = next((t for t in TODOS if t['id'] == todo_id), None)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404

    if request.method == 'PUT':
        data = request.json
        todo.update(data)
        return jsonify(todo)
    elif request.method == 'DELETE':
        TODOS.remove(todo)
        return jsonify({'success': True})


if __name__ == '__main__':
    app.run(debug=True)