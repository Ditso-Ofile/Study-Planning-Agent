"""Creates a study plan from assignments and calendar availability."""

from agent.planning_policy import PlanningPolicy
from domain.models import PlanItem, StudyPlan


class Planner:
    def __init__(self, policy=None):
        self.policy = policy if policy is not None else PlanningPolicy()

    def create_plan(self, student, assignments, availability):
        """Schedule assignments by priority, then deadline, into the available slots."""
        ordered = sorted(assignments, key=lambda item: (item.priority, item.deadline))
        plan = StudyPlan(student=student)
        for index, assignment in enumerate(ordered):
            slot = availability[index % len(availability)]
            hours = self.policy.session_hours(assignment.estimated_hours)
            plan.items.append(PlanItem(assignment=assignment, scheduled_slot=slot, planned_hours=hours))
        return plan
