
from flask import Flask

from app.api.student import student_api
from app.api.faculty import faculty_api
from app.api.courses import course_api
from app.api.enrollments import enrollment_api


def create_app():
    app = Flask(__name__)

    app.register_blueprint(student_api)
    app.register_blueprint(faculty_api)
    app.register_blueprint(course_api)
    app.register_blueprint(enrollment_api)

    return app
