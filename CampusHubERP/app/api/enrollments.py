
from flask import Blueprint, request, jsonify

from app.models.enrollment import Enrollment
from app.services import enrollment_service

enrollment_api = Blueprint("enrollment_api", __name__)


@enrollment_api.route("/enrollments", methods=["GET"])
def get_enrollments():
    return jsonify(enrollment_service.list_enrollments())


@enrollment_api.route("/enrollments", methods=["POST"])
def add_enrollment():
    try:
        data = request.get_json()

        enrollment = Enrollment(
            data["enrollment_id"],
            data["student_id"],
            data["course_code"]
        )

        result = enrollment_service.add_enrollment(enrollment)
        return jsonify(result.to_dict()), 201

    except (ValueError, KeyError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@enrollment_api.route("/enrollments/<enrollment_id>", methods=["DELETE"])
def delete_enrollment(enrollment_id):
    result = enrollment_service.remove_enrollment(enrollment_id)

    if not result:
        return jsonify({"error": "Enrollment not found"}), 404

    return jsonify({"message": "Enrollment deleted successfully"})
