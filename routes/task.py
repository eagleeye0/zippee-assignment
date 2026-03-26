from flask import request, jsonify

from models.task import Task, db
from app import app
from .middleware import auth

@app.route("/tasks", methods=["GET"])
@auth
def get_all_tasks():
    # add pagination
    # data = request.get_json()

    tasks = Task.query.all()

    result = []
    for task in tasks:
        result.append({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
            "created_at": task.created_at,
            "updated_at": task.updated_at
        })

    app.logger.info(f"found tasks:{result}")

    return result, 200



@app.route("/task/<int:id>", methods=["GET"])
@auth
def get_task(id):
    task = Task.query.get(id)

    if not task:
        app.logger.info(f"Task not found for id:{id}")
        return jsonify({"error": "Task not found"}), 404

    return jsonify({
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": task.created_at,
        "updated_at": task.updated_at
    }), 200


@app.route("/tasks", methods=["POST"])
@auth
def create_task():
    data = request.get_json()

    if not data or not data.get("title"):
        app.logger.info(f"data not sufficient")
        return jsonify({"error": "Title is required"}), 400

    task = Task(
        title=data["title"],
        description=data.get("description")
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created", "id": task.id}), 201


@app.route("/task/<int:id>", methods=["PATCH"])
@auth
def update_task(id):
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json()
    app.logger.info(f"update data requested:{data}")
    

    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "completed" in data:
        task.completed = data["completed"]

    db.session.commit()

    return jsonify({"message": "Task updated"}), 200


@app.route("/task/<int:id>", methods=["DELETE"])
@auth
def delete_task(id):
    task = Task.query.get(id)

    app.logger.info(f"Task found:{task}")
    if not task:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted"}), 200

