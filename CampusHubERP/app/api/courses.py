
from flask import Blueprint, request, jsonify

from app.models.course import Course
from app.services import course_service

course_api = Blueprint("course_api", __name__)


@course_api.route("/courses", methods=["GET"])
def get_courses():
    return jsonify(course_service.list_courses())


@course_api.route("/courses/<course_code>", methods=["GET"])
def get_course(course_code):
    course = course_service.get_course(course_code)

    if not course:
        return jsonify({"error": "Course not found"}), 404

    return jsonify(course)


@course_api.route("/courses", methods=["POST"])
def add_course():
    try:
        data = request.get_json()

        course = Course(
            data["course_code"],
            data["course_name"],
            data["credits"]
        )

        result = course_service.add_course(course)
        return jsonify(result.to_dict()), 201

    except (ValueError, KeyError, TypeError) as e:
        return jsonify({"error": str(e)}), 400


@course_api.route("/courses/<course_code>", methods=["PUT"])
def update_course(course_code):
    data = request.get_json()

    if not data:
        return jsonify({"error": "No update data provided"}), 400

    data.pop("course_code", None)

    result = course_service.update_course(course_code, **data)

    if not result:
        return jsonify({"error": "Course not found"}), 404

    return jsonify(result.to_dict() if hasattr(result, "to_dict") else result)


@course_api.route("/courses/<course_code>", methods=["DELETE"])
def delete_course(course_code):
    result = course_service.remove_course(course_code)

    if not result:
        return jsonify({"error": "Course not found"}), 404

    return jsonify({"message": "Course deleted successfully"})
