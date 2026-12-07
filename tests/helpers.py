"""Shared setup for tests that run the workflow against a temporary SQLite database."""

from adapters.fake_calendar import FakeCalendarAdapter
from adapters.logging_calendar import LoggingCalendarDecorator
from adapters.sqlite_database import connect, initialize_database
from adapters.sqlite_memory import SQLiteMemoryStore
from adapters.sqlite_repository import SQLiteStudyRepository
from agent.orchestrator import StudyPlanningOrchestrator
from agent.planner import Planner
from agent.planning_policy import PlanningPolicy


def build_orchestrator(database, calendar_fails=False, policy=None):
    """Create the production workflow wired to a fresh database and the fake calendar."""
    initialize_database(database)
    return StudyPlanningOrchestrator(
        planner=Planner(policy=policy or PlanningPolicy()),
        calendar=LoggingCalendarDecorator(FakeCalendarAdapter(should_fail=calendar_fails)),
        memory=SQLiteMemoryStore(database),
        repository=SQLiteStudyRepository(database),
    )


def query_one(database, sql, parameters=()):
    """Return the first column of the first row of a query."""
    connection = connect(database)
    try:
        return connection.execute(sql, parameters).fetchone()[0]
    finally:
        connection.close()


LATEST_STATE = "SELECT status FROM planning_requests ORDER BY request_id DESC LIMIT 1"
