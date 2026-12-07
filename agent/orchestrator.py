"""Planning workflow: observe input, call the calendar tool, plan and persist."""

from agent.states import AgentState
from domain.models import StudyPlan
from ports.calendar_port import CalendarUnavailableError


class StudyPlanningOrchestrator:
    """Runs one planning request and records every state change.

    Depends only on ports (calendar, memory, repository); concrete adapters
    are injected by run.py.
    """

    def __init__(self, planner, calendar, memory, repository):
        self.planner = planner
        self.calendar = calendar
        self.memory = memory
        self.repository = repository
        self.state = AgentState.IDLE
        self.request_id = None

    def move_to(self, new_state, request_id):
        """Change state and persist it to the request row and agent memory."""
        self.state = new_state
        print(f"STATE -> {self.state.value}")
        self.repository.update_request_state(request_id, self.state.value)
        self.memory.append(f"State: {self.state.value}", request_id=request_id)

    def generate_plan(self, student, assignments):
        self.repository.save_student(student)
        self.repository.save_assignments(student.student_id, assignments)
        request_id = self.repository.create_request(student.student_id)
        self.request_id = request_id
        print(f"REQUEST -> {request_id} created for {student.name}")
        self.move_to(AgentState.OBSERVING, request_id)

        # Never plan without input (requirement AG-01/AG-02).
        if not assignments:
            self.move_to(AgentState.WAITING_FOR_INPUT, request_id)
            print("RESULT -> Please enter at least one assignment.")
            return StudyPlan(student=student)

        self.move_to(AgentState.CALLING_TOOL, request_id)
        try:
            availability = self.calendar.get_availability()
            self.repository.log_tool_call(request_id, "CalendarTool", "SUCCESS", f"{len(availability)} slots returned")
            self.memory.append("Calendar availability received", request_id=request_id)
        except CalendarUnavailableError as error:
            # Report the failure without deleting the saved input (requirement NFR-04).
            self.repository.log_tool_call(request_id, "CalendarTool", "FAILED", str(error))
            self.move_to(AgentState.FAILED, request_id)
            print(f"RESULT -> Could not generate plan: {error}")
            return StudyPlan(student=student)

        self.move_to(AgentState.PLANNING, request_id)
        plan = self.planner.create_plan(student=student, assignments=assignments, availability=availability)
        plan_id = self.repository.save_plan(plan)
        self.memory.append(f"Study plan {plan_id} generated", request_id=request_id)
        print(f"DATABASE -> study plan {plan_id} saved")
        self.move_to(AgentState.COMPLETED, request_id)
        print("RESULT -> Study plan generated")
        return plan
