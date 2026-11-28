
from flask import Blueprint, request, jsonify

from app.models.student import Student
from app.services import student_service

student_api = Blueprint("student_api", __name__)


@student_api.route("/students", methods=["GET"])
def get_students():
    return jsonify(student_service.list_students())


@student_api.route("/students/<student_id>", methods=["GET"])
def get_student(student_id):
    student = student_service.get_student(student_id)

    if not student:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student)


@student_api.route("/students", methods=["POST"])
def add_student():
    try:
        data = request.get_json()

        student = Student(
            data["student_id"],
            data["name"],
            data["age"],
            data["email"],
            data["department"]
        )

        result = student_service.add_student(student)
        return jsonify(result.to_dict()), 201

    except (ValueError, KeyError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@student_api.route("/students/<student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "No update data provided"}), 400

    data.pop("student_id", None)

    try:
        result = student_service.update_student(student_id, **data)

        if not result:
            return jsonify({"error": "Student not found"}), 404

        return jsonify(result.to_dict() if hasattr(result, "to_dict") else result)

    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@student_api.route("/students/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    result = student_service.remove_student(student_id)

    if not result:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"})
