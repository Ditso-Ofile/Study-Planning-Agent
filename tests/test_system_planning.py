"""System test: the full planning workflow on a temporary database."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

from domain.models import Assignment, Student
from tests.helpers import LATEST_STATE, build_orchestrator, query_one


class StudyPlanningSystemTests(unittest.TestCase):
    def test_successful_plan_is_generated_and_persisted(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "system-test.db"
            application = build_orchestrator(database)
            student = Student(student_id=1, name="System Test Student")
            assignments = [Assignment(501, "Testing", date(2026, 11, 10), estimated_hours=3.0, priority=1)]
            with redirect_stdout(io.StringIO()):
                plan = application.generate_plan(student=student, assignments=assignments)

            self.assertEqual(1, len(plan.items))
            self.assertEqual(2.0, plan.items[0].planned_hours)
            self.assertEqual("Completed", query_one(database, LATEST_STATE))
            self.assertEqual(1, query_one(database, "SELECT COUNT(*) FROM study_plans"))
            self.assertEqual(1, query_one(database, "SELECT COUNT(*) FROM tool_calls WHERE status = 'SUCCESS'"))


if __name__ == "__main__":
    unittest.main()
