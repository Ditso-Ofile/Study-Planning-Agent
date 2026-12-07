"""Unit tests for the ReflectionAgent checks (no database, no tools)."""

import unittest
from datetime import date

from agent.planning_policy import PlanningPolicy
from agent.reflection_agent import ReflectionAgent
from domain.models import Assignment, PlanItem, Student, StudyPlan


class ReflectionAgentUnitTests(unittest.TestCase):
    def setUp(self):
        self.student = Student(1, "Reflection Student")
        self.first = Assignment(701, "Reflection", date(2026, 11, 17), 2.0, 1)
        self.second = Assignment(702, "Coordination", date(2026, 11, 19), 1.5, 2)
        self.assignments = [self.first, self.second]
        self.reviewer = ReflectionAgent(PlanningPolicy())

    def test_accepts_complete_policy_compliant_plan(self):
        plan = StudyPlan(self.student)
        plan.items.append(PlanItem(self.first, "Monday 14:00-16:00", 2.0))
        plan.items.append(PlanItem(self.second, "Tuesday 10:00-12:00", 1.5))
        result = self.reviewer.review(self.assignments, plan)
        self.assertTrue(result.accepted)
        self.assertEqual([], result.issues)

    def test_rejects_missing_assignment(self):
        plan = StudyPlan(self.student)
        plan.items.append(PlanItem(self.first, "Monday 14:00-16:00", 2.0))
        result = self.reviewer.review(self.assignments, plan)
        self.assertFalse(result.accepted)
        self.assertIn("missing assignments [702]", result.issues)

    def test_rejects_session_over_two_hours(self):
        plan = StudyPlan(self.student)
        plan.items.append(PlanItem(self.first, "Monday 14:00-16:00", 3.0))
        plan.items.append(PlanItem(self.second, "Tuesday 10:00-12:00", 1.5))
        result = self.reviewer.review(self.assignments, plan)
        self.assertFalse(result.accepted)
        self.assertIn("one or more sessions violate the planning policy", result.issues)


if __name__ == "__main__":
    unittest.main()
