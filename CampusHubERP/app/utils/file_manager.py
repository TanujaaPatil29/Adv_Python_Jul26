from pathlib import Path

from app.utils.generators import (
    student_report,
    faculty_report,
    course_report
)


class ReportWriter:
    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        Path(self.filename).parent.mkdir(parents=True, exist_ok=True)
        self.file = open(self.filename, "w", encoding="utf-8")
        return self

    def write(self, data):
        self.file.write(str(data) + "\n")

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()


def generate_reports():
    reports = [
        ("reports/students.txt", student_report()),
        ("reports/faculty.txt", faculty_report()),
        ("reports/courses.txt", course_report())
    ]

    for filename, records in reports:
        with ReportWriter(filename) as report:
            for record in records:
                report.write(record)

    print("All reports generated successfully.")