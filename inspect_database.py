"""Prints the contents of study_planning_agent.db and the trace of the latest request."""

import sqlite3
from pathlib import Path

DATABASE_FILE = Path("study_planning_agent.db")
TABLES = ["students", "assignments", "planning_requests", "study_plans", "plan_items", "memory_events", "tool_calls"]

LATEST_PLAN_ROWS = """
    SELECT assignments.title, plan_items.scheduled_slot, plan_items.planned_hours
    FROM plan_items
    JOIN assignments ON assignments.assignment_id = plan_items.assignment_id
    WHERE plan_items.plan_id = (SELECT MAX(plan_id) FROM study_plans)
    ORDER BY plan_items.plan_item_id
"""


def main():
    if not DATABASE_FILE.exists():
        raise SystemExit("Database not found. Run: python run.py --reset-db")
    connection = sqlite3.connect(DATABASE_FILE)

    print("DATABASE SUMMARY")
    for table in TABLES:
        count = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table}: {count}")

    request = connection.execute(
        "SELECT request_id, status FROM planning_requests ORDER BY request_id DESC LIMIT 1"
    ).fetchone()
    if request:
        print(f"LATEST REQUEST -> id={request[0]} state={request[1]}")

    plan = connection.execute(
        "SELECT study_plans.plan_id, students.name FROM study_plans "
        "JOIN students ON students.student_id = study_plans.student_id "
        "ORDER BY study_plans.plan_id DESC LIMIT 1"
    ).fetchone()
    if plan:
        print(f"LATEST PLAN -> id={plan[0]} student={plan[1]}")
    for title, slot, hours in connection.execute(LATEST_PLAN_ROWS):
        print(f"PLAN ROW -> {slot}: {title} ({hours} h)")

    if request:
        request_id = request[0]
        for (message,) in connection.execute(
            "SELECT message FROM memory_events WHERE request_id = ? ORDER BY memory_event_id", (request_id,)
        ):
            print(f"MEMORY -> {message}")
        for tool, status, details in connection.execute(
            "SELECT tool_name, status, details FROM tool_calls WHERE request_id = ? ORDER BY tool_call_id", (request_id,)
        ):
            print(f"TOOL CALL -> {tool} {status} ({details})")
    connection.close()


if __name__ == "__main__":
    main()
