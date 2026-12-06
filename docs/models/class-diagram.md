# Class Diagram (final)

Final structural model of the Study Planning Agent. Every class, attribute and
operation below exists with the same name in the submitted code (`domain/`,
`agent/`, `ports/`, `adapters/`, `factories/`). Ports are abstract base classes
(`ABC`); adapters implement them.

```mermaid
classDiagram
    direction LR

    class Student {
        +int student_id
        +str name
    }
    class Assignment {
        +int assignment_id
        +str title
        +date deadline
        +float estimated_hours
        +int priority
    }
    class StudyPlan {
        +Student student
        +list~PlanItem~ items
    }
    class PlanItem {
        +Assignment assignment
        +str scheduled_slot
        +float planned_hours
    }

    class AgentCoordinator {
        +run(student, assignments) StudyPlan
    }
    class PlanningAgent {
        +execute(student, assignments) StudyPlan
        +last_state AgentState
        +last_request_id int
    }
    class ReflectionAgent {
        +review(assignments, plan) ReflectionResult
    }
    class ReflectionResult {
        +bool accepted
        +list~str~ checks
        +list~str~ issues
    }
    class StudyPlanningOrchestrator {
        +AgentState state
        +int request_id
        +generate_plan(student, assignments) StudyPlan
        -move_to(new_state, request_id)
    }
    class Planner {
        +create_plan(student, assignments, availability) StudyPlan
    }
    class PlanningPolicy {
        +MAX_SESSION_HOURS = 2.0
        +session_hours(estimated_hours) float
    }
    class AgentState {
        <<enumeration>>
        IDLE
        OBSERVING
        WAITING_FOR_INPUT
        CALLING_TOOL
        PLANNING
        COMPLETED
        FAILED
    }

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
    class CalendarAdapterFactory {
        +create(provider_name, should_fail)$ CalendarPort
    }
    class LoggingCalendarDecorator
    class FakeCalendarAdapter
    class SQLiteStudyRepository
    class SQLiteMemoryStore

    Student "1" --> "0..*" Assignment : owns
    StudyPlan "0..*" --> "1" Student : for
    StudyPlan "1" *-- "0..*" PlanItem : contains
    PlanItem "0..*" --> "1" Assignment : schedules

    AgentCoordinator --> PlanningAgent
    AgentCoordinator --> ReflectionAgent
    AgentCoordinator --> MemoryStore
    PlanningAgent --> StudyPlanningOrchestrator
    ReflectionAgent --> PlanningPolicy
    ReflectionAgent ..> ReflectionResult : creates
    StudyPlanningOrchestrator --> Planner
    StudyPlanningOrchestrator --> CalendarPort
    StudyPlanningOrchestrator --> StudyRepository
    StudyPlanningOrchestrator --> MemoryStore
    StudyPlanningOrchestrator --> AgentState
    Planner --> PlanningPolicy
    Planner ..> StudyPlan : creates

    CalendarPort <|.. FakeCalendarAdapter
    CalendarPort <|.. LoggingCalendarDecorator
    LoggingCalendarDecorator o-- CalendarPort : wraps
    CalendarAdapterFactory ..> FakeCalendarAdapter : creates
    StudyRepository <|.. SQLiteStudyRepository
    MemoryStore <|.. SQLiteMemoryStore
```

Dependency direction: agent classes depend only on the three ports. Concrete
adapters are chosen in `run.py` (composition root), via `CalendarAdapterFactory`
for the calendar.
