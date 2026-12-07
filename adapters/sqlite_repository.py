"""SQLite implementation of StudyRepository."""

from adapters.sqlite_database import connect
from ports.study_repository import StudyRepository


class SQLiteStudyRepository(StudyRepository):
    def __init__(self, database_path):
        self.database_path = database_path

    def _execute(self, sql, parameters=()):
        """Run one write statement in its own transaction and return the new row id."""
        connection = connect(self.database_path)
        cursor = connection.execute(sql, parameters)
        connection.commit()
        connection.close()
        return cursor.lastrowid

    def save_student(self, student):
        self._execute(
            "INSERT INTO students (student_id, name) VALUES (?, ?) "
            "ON CONFLICT(student_id) DO UPDATE SET name = excluded.name",
            (student.student_id, student.name),
        )

    def save_assignments(self, student_id, assignments):
        connection = connect(self.database_path)
        for assignment in assignments:
            connection.execute(
                "INSERT INTO assignments (assignment_id, student_id, title, deadline, estimated_hours, priority) "
                "VALUES (?, ?, ?, ?, ?, ?) "
                "ON CONFLICT(assignment_id) DO UPDATE SET student_id = excluded.student_id, "
                "title = excluded.title, deadline = excluded.deadline, "
                "estimated_hours = excluded.estimated_hours, priority = excluded.priority",
                (
                    assignment.assignment_id,
                    student_id,
                    assignment.title,
                    assignment.deadline.isoformat(),
                    assignment.estimated_hours,
                    assignment.priority,
                ),
            )
        connection.commit()
        connection.close()

    def create_request(self, student_id):
        return self._execute(
            "INSERT INTO planning_requests (student_id, status) VALUES (?, ?)",
            (student_id, "Idle"),
        )

    def update_request_state(self, request_id, state):
        self._execute(
            "UPDATE planning_requests SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE request_id = ?",
            (state, request_id),
        )

    def log_tool_call(self, request_id, tool_name, status, details):
        self._execute(
            "INSERT INTO tool_calls (request_id, tool_name, status, details) VALUES (?, ?, ?, ?)",
            (request_id, tool_name, status, details),
        )

    def save_plan(self, plan):
        # Plan and items are written in one transaction so a plan is never saved half-way.
        connection = connect(self.database_path)
        cursor = connection.execute("INSERT INTO study_plans (student_id) VALUES (?)", (plan.student.student_id,))
        plan_id = cursor.lastrowid
        for item in plan.items:
            connection.execute(
                "INSERT INTO plan_items (plan_id, assignment_id, scheduled_slot, planned_hours) VALUES (?, ?, ?, ?)",
                (plan_id, item.assignment.assignment_id, item.scheduled_slot, item.planned_hours),
            )
        connection.commit()
        connection.close()
        return plan_id
