from flask import Blueprint, request, jsonify
import models

tasks_bp = Blueprint("tasks", __name__)
VALID_STATUSES = {"pending", "in-progress", "completed"}

@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(models.get_all_tasks()), 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = models.get_task_by_id(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found."}), 404
    return jsonify(task), 200

@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Field 'title' is required."}), 400
    title = data["title"].strip()
    status = data.get("status", "pending")
    if status not in VALID_STATUSES:
        return jsonify({"error": "Status must be: pending, in-progress, or completed"}), 400
    task_id = models.create_task(title, status)
    return jsonify(models.get_task_by_id(task_id)), 201

@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = models.get_task_by_id(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found."}), 404
    data = request.get_json()
    models.update_task(task_id, data.get("title"), data.get("status"))
    return jsonify(models.get_task_by_id(task_id)), 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    if not models.get_task_by_id(task_id):
        return jsonify({"error": f"Task {task_id} not found."}), 404
    models.delete_task(task_id)
    return jsonify({"message": f"Task {task_id} deleted successfully."}), 200