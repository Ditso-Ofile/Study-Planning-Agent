"""Port for reading calendar availability (read-only by design, requirement AG-03)."""

from abc import ABC, abstractmethod


class CalendarUnavailableError(Exception):
    """Raised by calendar adapters when the external service cannot be reached."""


class CalendarPort(ABC):
    @abstractmethod
    def get_availability(self):
        """Return a list of free time slots."""
