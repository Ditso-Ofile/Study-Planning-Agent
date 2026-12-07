"""Shows the ReflectionAgent rejecting a flawed plan: python -m agent.reflection_demo"""

from datetime import date

from agent.planning_policy import PlanningPolicy
from agent.reflection_agent import ReflectionAgent
from domain.models import Assignment, PlanItem, Student, StudyPlan


def main():
    student = Student(student_id=1, name="Alex Student")
    assignments = [
        Assignment(201, "Agent Design Patterns", date(2026, 11, 17), 2.0, 1),
        Assignment(202, "Multi-Agent Coordination", date(2026, 11, 19), 2.0, 2),
    ]
    # Deliberately wrong: one assignment is missing and the session exceeds 2 h.
    flawed_plan = StudyPlan(student=student)
    flawed_plan.items.append(PlanItem(assignments[0], "Monday 14:00-16:00", 3.0))

    result = ReflectionAgent(PlanningPolicy()).review(assignments, flawed_plan)
    for check in result.checks:
        print(f"REFLECTION CHECK -> {check}")
    for issue in result.issues:
        print(f"REFLECTION ISSUE -> {issue}")
    print("REFLECTION -> ACCEPTED" if result.accepted else "REFLECTION -> REJECTED")


if __name__ == "__main__":
    main()
