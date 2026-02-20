from flask import Blueprint, jsonify, request
from models import db, Task

task_bp = Blueprint('tasks', __name__)

# GET all tasks
@task_bp.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    result = []

    for t in tasks:
        result.append({
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "status": t.status,
            "created_at": t.created_at
        })

    return jsonify(result), 200


# CREATE new task
@task_bp.route('/tasks', methods=['POST'])
def create_task():
    data = request.json

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Title cannot be empty"}), 400

    new_task = Task(
        title=title,
        description=data.get("description", "").strip(),
        status="Pending"
    )

    db.session.add(new_task)
    db.session.commit()

    return jsonify({"message": "Task created successfully"}), 201


# UPDATE task
@task_bp.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.json

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    allowed_status = ["Pending", "Completed"]

    if "title" in data:
        title = data["title"].strip()
        if not title:
            return jsonify({"error": "Title cannot be empty"}), 400
        task.title = title

    if "status" in data:
        if data["status"] not in allowed_status:
            return jsonify({"error": "Invalid status value"}), 400
        task.status = data["status"]

    if "description" in data:
        task.description = data["description"].strip()

    db.session.commit()

    return jsonify({"message": "Task updated successfully"}), 200


# DELETE task
@task_bp.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted successfully"}), 200