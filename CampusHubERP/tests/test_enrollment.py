
import unittest
from unittest.mock import patch

from app.services.enrollment_service import (
    add_enrollment,
    remove_enrollment,
    list_enrollments
)


class TestEnrollmentService(unittest.TestCase):

    @patch("app.services.enrollment_service.log_activity")
    @patch("app.services.enrollment_service.repository")
    def test_add_enrollment(self, mock_repo, mock_log):

        enrollment = type("Enrollment", (), {
            "to_dict": lambda self: {
                "enrollment_id": "EN999",
                "student_id": "ST999",
                "course_code": "CS999"
            }
        })()

        mock_repo.get_record.side_effect = [
            None,
            {"student_id": "ST999"},
            {"course_code": "CS999"}
        ]

        mock_repo.add_record.return_value = True

        result = add_enrollment(enrollment)

        self.assertTrue(result)

    @patch("app.services.enrollment_service.repository")
    def test_add_enrollment_student_missing(self, mock_repo):

        enrollment = type("Enrollment", (), {
            "to_dict": lambda self: {
                "enrollment_id": "EN999",
                "student_id": "ST999",
                "course_code": "CS999"
            }
        })()

        mock_repo.get_record.return_value = None

        with self.assertRaises(ValueError):
            add_enrollment(enrollment)

    @patch("app.services.enrollment_service.repository")
    def test_remove_enrollment(self, mock_repo):

        mock_repo.delete_record.return_value = True

        result = remove_enrollment("EN999")

        self.assertTrue(result)

    @patch("app.services.enrollment_service.repository")
    def test_list_enrollments(self, mock_repo):

        mock_repo.get_all.return_value = []

        result = list_enrollments()

        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
