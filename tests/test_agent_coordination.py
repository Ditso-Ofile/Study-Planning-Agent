"""Integration tests: AgentCoordinator with both agents and real SQLite memory."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path

from adapters.sqlite_memory import SQLiteMemoryStore
from agent.coordinator import AgentCoordinator
from agent.planning_agent import PlanningAgent
from agent.planning_policy import PlanningPolicy
from agent.reflection_agent import ReflectionAgent
from domain.models import Assignment, Student
from tests.helpers import build_orchestrator, query_one


def build_coordinator(database):
    policy = PlanningPolicy()
    orchestrator = build_orchestrator(database, policy=policy)
    return AgentCoordinator(PlanningAgent(orchestrator), ReflectionAgent(policy), SQLiteMemoryStore(database))


class AgentCoordinationIntegrationTests(unittest.TestCase):
    def test_completed_plan_is_reflected_and_memory_records_acceptance(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "coordination.db"
            coordinator = build_coordinator(database)
            assignments = [Assignment(801, "Agent Integration", date(2026, 11, 20), 1.5, 1)]
            output = io.StringIO()
            with redirect_stdout(output):
                plan = coordinator.run(Student(1, "Coordination Student"), assignments)
            reflection_events = query_one(
                database,
                "SELECT COUNT(*) FROM memory_events WHERE message = 'Reflection accepted the generated study plan'",
            )
            self.assertEqual(1, len(plan.items))
            self.assertEqual(1, reflection_events)
            self.assertIn("REFLECTION -> ACCEPTED", output.getvalue())

    def test_reflection_verdict_is_linked_to_its_planning_request(self):
        with tempfile.TemporaryDirectory() as folder:
            database = Path(folder) / "trace.db"
            coordinator = build_coordinator(database)
            with redirect_stdout(io.StringIO()):
                coordinator.run(Student(1, "Trace Student"), [Assignment(901, "Trace", date(2026, 12, 10), 1.0, 1)])
            request_id = query_one(database, "SELECT request_id FROM planning_requests")
            linked = query_one(database, "SELECT request_id FROM memory_events WHERE message LIKE 'Reflection %'")
            self.assertEqual(request_id, linked)


if __name__ == "__main__":
    unittest.main()
