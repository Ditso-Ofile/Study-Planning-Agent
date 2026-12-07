"""Port for persistent agent memory."""

from abc import ABC, abstractmethod


class MemoryStore(ABC):
    @abstractmethod
    def load(self):
        """Return all stored memory messages in insertion order."""

    @abstractmethod
    def append(self, event, request_id=None):
        """Store one memory event, linked to a planning request when given."""
