"""Unit tests for the session-length rule (written first, TDD)."""

import unittest

from agent.planning_policy import PlanningPolicy


class PlanningPolicyUnitTests(unittest.TestCase):
    def setUp(self):
        self.policy = PlanningPolicy()

    def test_caps_long_assignment_at_two_hours(self):
        self.assertEqual(2.0, self.policy.session_hours(3.5))

    def test_preserves_short_assignment_estimate(self):
        self.assertEqual(1.5, self.policy.session_hours(1.5))

    def test_rejects_negative_estimated_hours(self):
        with self.assertRaisesRegex(ValueError, "Estimated hours must not be negative"):
            self.policy.session_hours(-1.0)


if __name__ == "__main__":
    unittest.main()
