"""Reflection role: reviews a generated plan before it is accepted."""

from dataclasses import dataclass, field


@dataclass
class ReflectionResult:
    accepted: bool
    checks: list[str] = field(default_factory=list)
    issues: list[str] = field(default_factory=list)


class ReflectionAgent:
    """Checks assignment coverage, the session-length policy and slot uniqueness."""

    def __init__(self, planning_policy):
        self.planning_policy = planning_policy

    def review(self, assignments, plan):
        checks = []
        issues = []

        expected_ids = {a.assignment_id for a in assignments}
        planned_ids = {item.assignment.assignment_id for item in plan.items}
        if planned_ids == expected_ids:
            checks.append(f"assignment coverage {len(planned_ids)}/{len(expected_ids)}")
        else:
            missing_ids = sorted(expected_ids - planned_ids)
            unexpected_ids = sorted(planned_ids - expected_ids)
            if missing_ids:
                issues.append(f"missing assignments {missing_ids}")
            if unexpected_ids:
                issues.append(f"unexpected assignments {unexpected_ids}")

        max_hours = self.planning_policy.MAX_SESSION_HOURS
        if all(0 <= item.planned_hours <= max_hours for item in plan.items):
            checks.append(f"session limit <= {max_hours} h")
        else:
            issues.append("one or more sessions violate the planning policy")

        slots = [item.scheduled_slot for item in plan.items]
        if len(slots) == len(set(slots)):
            checks.append("calendar slots are unique")
        else:
            issues.append("duplicate calendar slot detected")

        return ReflectionResult(accepted=not issues, checks=checks, issues=issues)
