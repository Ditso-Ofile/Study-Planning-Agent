"""Acceptance tests written as Given / When / Then user scenarios."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

from domain.models import Assignment, Student
from tests.helpers import LATEST_STATE, build_orchestrator, query_one

STUDENT = Student(student_id=1, name="Acceptance Student")


class AcceptanceWorkflowTests(unittest.TestCase):
    def run_workflow(self, database, assignments, calendar_fails=False):
        application = build_orchestrator(database, calendar_fails=calendar_fails)
        with redirect_stdout(io.StringIO()):
            return application.generate_plan(STUDENT, assignments)

    def test_given_valid_assignment_when_plan_requested_then_plan_completes(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "success.db"
            plan = self.run_workflow(database, [Assignment(601, "Acceptance Testing", date(2026, 11, 11), 1.5, 1)])
            self.assertEqual(1, len(plan.items))
            self.assertEqual(1.5, plan.items[0].planned_hours)
            self.assertEqual("Completed", query_one(database, LATEST_STATE))

    def test_given_no_assignments_when_plan_requested_then_agent_waits_for_input(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "missing.db"
            plan = self.run_workflow(database, [])
            self.assertEqual(0, len(plan.items))
            self.assertEqual("WaitingForInput", query_one(database, LATEST_STATE))
            self.assertEqual(0, query_one(database, "SELECT COUNT(*) FROM tool_calls"))

    def test_given_calendar_outage_when_plan_requested_then_failure_is_controlled(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "failure.db"
            assignments = [Assignment(602, "Failure Handling", date(2026, 11, 12), 2.0, 1)]
            plan = self.run_workflow(database, assignments, calendar_fails=True)
            self.assertEqual(0, len(plan.items))
            self.assertEqual("Failed", query_one(database, LATEST_STATE))
            self.assertEqual(1, query_one(database, "SELECT COUNT(*) FROM tool_calls WHERE status = 'FAILED'"))
            # NFR-04: the failure must not delete the student's input.
            self.assertEqual(1, query_one(database, "SELECT COUNT(*) FROM assignments WHERE assignment_id = 602"))


if __name__ == "__main__":
    unittest.main()
