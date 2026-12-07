"""Port for persisting domain data, request state and tool-call traces."""

from abc import ABC, abstractmethod


class StudyRepository(ABC):
    @abstractmethod
    def save_student(self, student): ...

    @abstractmethod
    def save_assignments(self, student_id, assignments): ...

    @abstractmethod
    def create_request(self, student_id):
        """Create a planning request in state Idle and return its id."""

    @abstractmethod
    def update_request_state(self, request_id, state): ...

    @abstractmethod
    def log_tool_call(self, request_id, tool_name, status, details): ...

    @abstractmethod
    def save_plan(self, plan):
        """Save a plan with its items and return the new plan id."""
