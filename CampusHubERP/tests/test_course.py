
import unittest
from unittest.mock import patch

from app.services.course_service import (
    add_course,
    get_course,
    update_course,
    remove_course
)


class TestCourseService(unittest.TestCase):

    @patch("app.services.course_service.log_activity")
    @patch("app.services.course_service.repository")
    def test_add_course(self, mock_repo, mock_log):
        course = type("Course", (), {
            "to_dict": lambda self: {
                "course_code": "CS999",
                "course_name": "Testing Python",
                "credits": 4
            }
        })()

        mock_repo.get_record.return_value = None
        mock_repo.add_record.return_value = True

        result = add_course(course)

        self.assertTrue(result)

    @patch("app.services.course_service.repository")
    def test_get_course(self, mock_repo):
        mock_repo.get_record.return_value = {"course_code": "CS999"}

        result = get_course("CS999")

        self.assertEqual(result["course_code"], "CS999")

    @patch("app.services.course_service.log_activity")
    @patch("app.services.course_service.repository")
    def test_update_course(self, mock_repo, mock_log):
        mock_repo.update_record.return_value = True

        result = update_course("CS999", course_name="Advanced Python")

        self.assertTrue(result)

    @patch("app.services.course_service.log_activity")
    @patch("app.services.course_service.repository")
    def test_remove_course(self, mock_repo, mock_log):
        mock_repo.delete_record.return_value = True

        result = remove_course("CS999")

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
