
import unittest
from unittest.mock import patch

from app.services.student_service import (
    add_student,
    get_student,
    update_student,
    remove_student
)


class TestStudentService(unittest.TestCase):

    @patch("app.services.student_service.log_activity")
    @patch("app.services.student_service.repository")
    def test_add_student(self, mock_repo, mock_log):
        student = type("Student", (), {
            "to_dict": lambda self: {
                "student_id": "ST999",
                "name": "Test Student",
                "age": 20,
                "email": "test@gmail.com",
                "department": "Computer Science"
            }
        })()

        mock_repo.get_record.side_effect = [None]
        mock_repo.add_record.return_value = True

        result = add_student(student)

        self.assertTrue(result)
        mock_repo.get_record.assert_called_once()

    @patch("app.services.student_service.repository")
    def test_get_student(self, mock_repo):
        mock_repo.get_record.return_value = {"student_id": "ST999"}
        result = get_student("ST999")
        self.assertEqual(result["student_id"], "ST999")

    @patch("app.services.student_service.log_activity")
    @patch("app.services.student_service.repository")
    def test_update_student(self, mock_repo, mock_log):
        mock_repo.update_record.return_value = True
        result = update_student("ST999", email="new@gmail.com")
        self.assertTrue(result)

    @patch("app.services.student_service.log_activity")
    @patch("app.services.student_service.repository")
    def test_remove_student(self, mock_repo, mock_log):
        mock_repo.delete_record.return_value = True
        result = remove_student("ST999")
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
