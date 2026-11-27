from concurrent.futures import ThreadPoolExecutor
from app.utils.file_manager import ReportWriter
from app.utils.generators import (
    student_report,
    faculty_report,
    course_report
)


def write_report(filename, records):
    with ReportWriter(filename) as report:
        for record in records:
            report.write(record)
    print(filename, "completed")


def generate_reports_parallel():
    tasks = [
        ("reports/students.txt", student_report()),
        ("reports/faculty.txt", faculty_report()),
        ("reports/courses.txt", course_report())
    ]

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [
            executor.submit(write_report, filename, records)
            for filename, records in tasks
        ]

        for future in futures:
            future.result()

    print("All reports generated using threads.")