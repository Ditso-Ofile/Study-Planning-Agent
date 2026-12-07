"""SQLite implementation of agent memory (table memory_events)."""

from adapters.sqlite_database import connect
from ports.memory_store import MemoryStore


class SQLiteMemoryStore(MemoryStore):
    def __init__(self, database_path):
        self.database_path = database_path

    def load(self):
        connection = connect(self.database_path)
        rows = connection.execute("SELECT message FROM memory_events ORDER BY memory_event_id").fetchall()
        connection.close()
        return [row[0] for row in rows]

    def append(self, event, request_id=None):
        connection = connect(self.database_path)
        connection.execute(
            "INSERT INTO memory_events (request_id, event_type, message) VALUES (?, ?, ?)",
            (request_id, "agent_event", event),
        )
        connection.commit()
        connection.close()
