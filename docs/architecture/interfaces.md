# Interfaces (final)

```mermaid
classDiagram
    class CalendarPort {
        <<interface>>
        +get_availability() list~str~
    }
    class StudyRepository {
        <<interface>>
        +save_student(student)
        +save_assignments(student_id, assignments)
        +create_request(student_id) int
        +update_request_state(request_id, state)
        +log_tool_call(request_id, tool_name, status, details)
        +save_plan(plan) int
    }
    class MemoryStore {
        <<interface>>
        +load() list~str~
        +append(event, request_id)
    }
    class FakeCalendarAdapter {
        -bool should_fail
        +get_availability()
    }
    class LoggingCalendarDecorator {
        -CalendarPort wrapped_calendar
        +get_availability()
    }
    class SQLiteStudyRepository {
        -Path database_path
    }
    class SQLiteMemoryStore {
        -Path database_path
    }
    class StudyPlanningOrchestrator {
        +generate_plan(student, assignments)
    }
    class AgentCoordinator {
        +run(student, assignments)
    }

    FakeCalendarAdapter ..|> CalendarPort : implements
    LoggingCalendarDecorator ..|> CalendarPort : implements
    LoggingCalendarDecorator o-- CalendarPort : wraps
    SQLiteStudyRepository ..|> StudyRepository : implements
    SQLiteMemoryStore ..|> MemoryStore : implements
    StudyPlanningOrchestrator --> CalendarPort : uses
    StudyPlanningOrchestrator --> StudyRepository : uses
    StudyPlanningOrchestrator --> MemoryStore : uses
    AgentCoordinator --> MemoryStore : uses
```

## Why these interfaces matter

`CalendarPort` lets the Decorator and any future real calendar replace the fake
one without editing the orchestrator. `StudyRepository` and `MemoryStore`
replaced the Week 5 JSON memory with SQLite in Week 6 without changing the
workflow logic. In tests the same ports receive temporary SQLite databases.
