"""Planning role: delegates the planning goal to the tested orchestrator."""


class PlanningAgent:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    def execute(self, student, assignments):
        print(f"PLANNING AGENT -> goal received for {student.name}")
        plan = self.orchestrator.generate_plan(student, assignments)
        print(f"PLANNING AGENT -> returned {len(plan.items)} plan items")
        return plan

    @property
    def last_state(self):
        """State reached by the most recent execute() call."""
        return self.orchestrator.state

    @property
    def last_request_id(self):
        """Planning request created by the most recent execute() call."""
        return self.orchestrator.request_id
