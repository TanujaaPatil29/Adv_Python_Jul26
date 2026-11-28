
from flask import Blueprint, request, jsonify

from app.models.faculty import Faculty
from app.services import faculty_service

faculty_api = Blueprint("faculty_api", __name__)


@faculty_api.route("/faculty", methods=["GET"])
def get_faculty():
    return jsonify(faculty_service.list_faculty())


@faculty_api.route("/faculty/<faculty_id>", methods=["GET"])
def get_faculty_by_id(faculty_id):
    faculty = faculty_service.get_faculty(faculty_id)

    if not faculty:
        return jsonify({"error": "Faculty not found"}), 404

    return jsonify(faculty)


@faculty_api.route("/faculty", methods=["POST"])
def add_faculty():
    try:
        data = request.get_json()

        faculty = Faculty(
            data["faculty_id"],
            data["name"],
            data["age"],
            data["email"],
            data["department"]
        )

        result = faculty_service.add_faculty(faculty)
        return jsonify(result.to_dict()), 201

    except (ValueError, KeyError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@faculty_api.route("/faculty/<faculty_id>", methods=["PUT"])
def update_faculty(faculty_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "No update data provided"}), 400

    data.pop("faculty_id", None)

    try:
        result = faculty_service.update_faculty(faculty_id, **data)

        if not result:
            return jsonify({"error": "Faculty not found"}), 404

        return jsonify(result.to_dict() if hasattr(result, "to_dict") else result)

    except (ValueError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@faculty_api.route("/faculty/<faculty_id>", methods=["DELETE"])
def delete_faculty(faculty_id):
    result = faculty_service.remove_faculty(faculty_id)

    if not result:
        return jsonify({"error": "Faculty not found"}), 404

    return jsonify({"message": "Faculty deleted successfully"})
