"""Business rule for the length of one study session."""


class PlanningPolicy:
    MAX_SESSION_HOURS = 2.0

    def session_hours(self, estimated_hours: float) -> float:
        """Return the hours to plan for one session, capped at MAX_SESSION_HOURS."""
        if estimated_hours < 0:
            raise ValueError("Estimated hours must not be negative")
        return min(estimated_hours, self.MAX_SESSION_HOURS)
