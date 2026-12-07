"""Composition root and command-line entry point.

Usage:
    python run.py --reset-db                     successful planning run
    python run.py --reset-db --no-assignments    missing input -> WaitingForInput
    python run.py --reset-db --calendar-fail     calendar outage -> Failed
    python run.py --calendar-provider=<name>     choose the calendar provider (default: fake)
"""

import sys
from datetime import date
from pathlib import Path

from adapters.logging_calendar import LoggingCalendarDecorator
from adapters.sqlite_database import initialize_database
from adapters.sqlite_memory import SQLiteMemoryStore
from adapters.sqlite_repository import SQLiteStudyRepository
from agent.coordinator import AgentCoordinator
from agent.orchestrator import StudyPlanningOrchestrator
from agent.planner import Planner
from agent.planning_agent import PlanningAgent
from agent.planning_policy import PlanningPolicy
from agent.reflection_agent import ReflectionAgent
from domain.models import Assignment, Student
from factories.calendar_factory import CalendarAdapterFactory

DATABASE_FILE = Path("study_planning_agent.db")


def reset_database():
    for suffix in ["", "-shm", "-wal"]:
        candidate = Path(str(DATABASE_FILE) + suffix)
        if candidate.exists():
            candidate.unlink()


def read_provider_name():
    prefix = "--calendar-provider="
    for argument in sys.argv[1:]:
        if argument.startswith(prefix):
            return argument[len(prefix):]
    return "fake"


def build_demo_input():
    student = Student(student_id=1, name="Alex Student")
    assignments = [
        Assignment(assignment_id=111, title="Agent Design Patterns", deadline=date(2026, 11, 17), estimated_hours=3.0, priority=1),
        Assignment(assignment_id=112, title="Multi-Agent Coordination", deadline=date(2026, 11, 19), estimated_hours=1.5, priority=2),
    ]
    return student, assignments


def print_plan(plan):
    for item in plan.items:
        print(f"PLAN -> {item.scheduled_slot}: {item.assignment.title} ({item.planned_hours} h)")


def main():
    if "--reset-db" in sys.argv:
        reset_database()
    initialize_database(DATABASE_FILE)
    print(f"DATABASE -> schema ready at {DATABASE_FILE}")

    student, assignments = build_demo_input()
    if "--no-assignments" in sys.argv:
        assignments = []
    calendar_fails = "--calendar-fail" in sys.argv

    try:
        base_calendar = CalendarAdapterFactory.create(provider_name=read_provider_name(), should_fail=calendar_fails)
    except ValueError as error:
        print(f"CONFIGURATION -> {error}")
        raise SystemExit(2)

    # Wire concrete adapters to the ports; agent classes never import adapters themselves.
    policy = PlanningPolicy()
    memory = SQLiteMemoryStore(DATABASE_FILE)
    orchestrator = StudyPlanningOrchestrator(
        planner=Planner(policy=policy),
        calendar=LoggingCalendarDecorator(base_calendar),
        memory=memory,
        repository=SQLiteStudyRepository(DATABASE_FILE),
    )
    coordinator = AgentCoordinator(PlanningAgent(orchestrator), ReflectionAgent(policy), memory)
    plan = coordinator.run(student, assignments)
    print_plan(plan)


if __name__ == "__main__":
    main()
