
import unittest
from unittest.mock import patch

from app.services.faculty_service import (
    add_faculty,
    get_faculty,
    update_faculty,
    remove_faculty
)


class TestFacultyService(unittest.TestCase):

    @patch("app.services.faculty_service.log_activity")
    @patch("app.services.faculty_service.repository")
    def test_add_faculty(self, mock_repo, mock_log):
        faculty = type("Faculty", (), {
            "to_dict": lambda self: {
                "faculty_id": "FC999",
                "name": "Test Faculty",
                "age": 35,
                "email": "faculty@gmail.com",
                "department": "Computer Science"
            }
        })()

        mock_repo.get_record.return_value = None
        mock_repo.add_record.return_value = True

        result = add_faculty(faculty)

        self.assertTrue(result)

    @patch("app.services.faculty_service.repository")
    def test_get_faculty(self, mock_repo):
        mock_repo.get_record.return_value = {"faculty_id": "FC999"}

        result = get_faculty("FC999")

        self.assertEqual(result["faculty_id"], "FC999")

    @patch("app.services.faculty_service.log_activity")
    @patch("app.services.faculty_service.repository")
    def test_update_faculty(self, mock_repo, mock_log):
        mock_repo.update_record.return_value = True

        result = update_faculty("FC999", email="new@gmail.com")

        self.assertTrue(result)

    @patch("app.services.faculty_service.log_activity")
    @patch("app.services.faculty_service.repository")
    def test_remove_faculty(self, mock_repo, mock_log):
        mock_repo.delete_record.return_value = True

        result = remove_faculty("FC999")

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
