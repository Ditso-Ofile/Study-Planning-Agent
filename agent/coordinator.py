"""Coordination role: runs planning, then reflection only after a completed plan."""

from agent.states import AgentState


class AgentCoordinator:
    def __init__(self, planning_agent, reflection_agent, memory):
        self.planning_agent = planning_agent
        self.reflection_agent = reflection_agent
        self.memory = memory

    def run(self, student, assignments):
        print("COORDINATOR -> planning phase started")
        plan = self.planning_agent.execute(student, assignments)
        state = self.planning_agent.last_state
        request_id = self.planning_agent.last_request_id

        # A failed or waiting request has no plan to review; record why reflection was skipped.
        if state != AgentState.COMPLETED:
            print(f"COORDINATOR -> reflection skipped because planning state is {state.value}")
            self.memory.append(f"Coordination stopped before reflection: {state.value}", request_id=request_id)
            return plan

        print("COORDINATOR -> reflection phase started")
        reflection = self.reflection_agent.review(assignments, plan)
        for check in reflection.checks:
            print(f"REFLECTION CHECK -> {check}")
        for issue in reflection.issues:
            print(f"REFLECTION ISSUE -> {issue}")

        if reflection.accepted:
            print("REFLECTION -> ACCEPTED")
            self.memory.append("Reflection accepted the generated study plan", request_id=request_id)
        else:
            print("REFLECTION -> REJECTED")
            self.memory.append(
                "Reflection rejected the generated study plan: " + "; ".join(reflection.issues),
                request_id=request_id,
            )
        print("COORDINATOR -> completed")
        return plan
