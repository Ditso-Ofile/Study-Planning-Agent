"""Evaluates the planning agent on four scenarios: python evaluate_agent.py

Metrics: task success, controlled behaviour (expected state + tool outcome),
goal-completion reliability on feasible scenarios, and error categories.
"""

import io
import tempfile
from contextlib import redirect_stdout
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from adapters.fake_calendar import FakeCalendarAdapter
from adapters.logging_calendar import LoggingCalendarDecorator
from adapters.sqlite_database import connect, initialize_database
from adapters.sqlite_memory import SQLiteMemoryStore
from adapters.sqlite_repository import SQLiteStudyRepository
from agent.orchestrator import StudyPlanningOrchestrator
from agent.planner import Planner
from agent.planning_policy import PlanningPolicy
from domain.models import Assignment, Student


@dataclass
class EvaluationResult:
    name: str
    task_success: bool
    behavior_correct: bool
    final_state: str
    tool_status: str
    error_category: str


def build_application(database, calendar_should_fail=False):
    initialize_database(database)
    calendar = LoggingCalendarDecorator(FakeCalendarAdapter(should_fail=calendar_should_fail))
    return StudyPlanningOrchestrator(
        planner=Planner(policy=PlanningPolicy()),
        calendar=calendar,
        memory=SQLiteMemoryStore(database),
        repository=SQLiteStudyRepository(database),
    )


def evaluate_scenario(name, assignments, should_fail, expected_state, expected_tool):
    """Run one scenario on an isolated database and judge it from the persisted trace."""
    with tempfile.TemporaryDirectory() as folder:
        database = Path(folder) / "evaluation.db"
        application = build_application(database, calendar_should_fail=should_fail)
        student = Student(student_id=1, name="Evaluation Student")
        with redirect_stdout(io.StringIO()):
            plan = application.generate_plan(student=student, assignments=assignments)
        connection = connect(database)
        try:
            state = connection.execute(
                "SELECT status FROM planning_requests ORDER BY request_id DESC LIMIT 1"
            ).fetchone()[0]
            row = connection.execute(
                "SELECT status FROM tool_calls ORDER BY tool_call_id DESC LIMIT 1"
            ).fetchone()
        finally:
            connection.close()
        tool = row[0] if row is not None else "NOT_CALLED"
        success = len(plan.items) > 0 and state == "Completed"
        correct = state == expected_state and tool == expected_tool
        if success:
            error = "none"
        elif state == "WaitingForInput":
            error = "missing_input"
        elif state == "Failed" and tool == "FAILED":
            error = "tool_failure"
        else:
            error = "unexpected"
        return EvaluationResult(name, success, correct, state, tool, error)


def main():
    standard = [Assignment(701, "Standard Planning", date(2026, 11, 15), 3.0, 1)]
    short = [Assignment(702, "Short Planning", date(2026, 11, 16), 1.0, 1)]
    outage = [Assignment(703, "Tool Failure", date(2026, 11, 17), 2.0, 1)]
    results = [
        evaluate_scenario("standard_success", standard, False, "Completed", "SUCCESS"),
        evaluate_scenario("short_success", short, False, "Completed", "SUCCESS"),
        evaluate_scenario("missing_input", [], False, "WaitingForInput", "NOT_CALLED"),
        evaluate_scenario("calendar_failure", outage, True, "Failed", "FAILED"),
    ]
    task_successes = sum(result.task_success for result in results)
    correct_behaviors = sum(result.behavior_correct for result in results)
    feasible_cases = results[:2]  # the two scenarios where a plan is possible
    reliable_successes = sum(result.task_success for result in feasible_cases)
    error_counts = {key: sum(r.error_category == key for r in results)
                    for key in ("missing_input", "tool_failure", "unexpected")}
    traces_correct = all(result.behavior_correct for result in results)
    print("AGENT EVALUATION REPORT")
    for result in results:
        print(f"SCENARIO -> {result.name}: task_success={result.task_success}, "
              f"behavior_correct={result.behavior_correct}, state={result.final_state}, "
              f"tool={result.tool_status}, error={result.error_category}")
    print(f"TASK SUCCESS RATE -> {task_successes}/{len(results)} = "
          f"{task_successes / len(results) * 100:.1f}%")
    print(f"CONTROLLED BEHAVIOR RATE -> {correct_behaviors}/{len(results)} = "
          f"{correct_behaviors / len(results) * 100:.1f}%")
    print(f"GOAL COMPLETION RELIABILITY -> {reliable_successes}/{len(feasible_cases)} = "
          f"{reliable_successes / len(feasible_cases) * 100:.1f}%")
    print("ERROR ANALYSIS -> "
          f"missing_input={error_counts['missing_input']}, "
          f"tool_failure={error_counts['tool_failure']}, "
          f"unexpected={error_counts['unexpected']}")
    label = "matched" if traces_correct else "DID NOT MATCH"
    print("TRACE INSPECTION -> final task states and tool-call outcomes "
          f"{label} all four expected scenarios")


if __name__ == "__main__":
    main()
