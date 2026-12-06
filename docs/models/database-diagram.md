# Database Diagram (final)

ER diagram generated from `db/schema.sql`. Table and column names are exactly
those created by `python run.py --reset-db`.

```mermaid
erDiagram
    STUDENTS ||--o{ ASSIGNMENTS : owns
    STUDENTS ||--o{ PLANNING_REQUESTS : makes
    STUDENTS ||--o{ STUDY_PLANS : receives
    STUDY_PLANS ||--o{ PLAN_ITEMS : contains
    ASSIGNMENTS ||--o{ PLAN_ITEMS : scheduled_as
    PLANNING_REQUESTS ||--o{ MEMORY_EVENTS : traces
    PLANNING_REQUESTS ||--o{ TOOL_CALLS : logs

    STUDENTS {
        int student_id PK
        text name
    }
    ASSIGNMENTS {
        int assignment_id PK
        int student_id FK
        text title
        text deadline
        real estimated_hours "CHECK >= 0"
        int priority
    }
    PLANNING_REQUESTS {
        int request_id PK
        int student_id FK
        text status "AgentState value"
        text created_at
        text updated_at
    }
    STUDY_PLANS {
        int plan_id PK
        int student_id FK
        text created_at
    }
    PLAN_ITEMS {
        int plan_item_id PK
        int plan_id FK
        int assignment_id FK
        text scheduled_slot
        real planned_hours "CHECK >= 0"
    }
    MEMORY_EVENTS {
        int memory_event_id PK
        int request_id FK
        text event_type
        text message
        text created_at
    }
    TOOL_CALLS {
        int tool_call_id PK
        int request_id FK
        text tool_name
        text status "SUCCESS or FAILED"
        text details
        text created_at
    }
```

Domain data (students, assignments, plans) is separated from agent data
(request state, memory events, tool-call traces). Since the final sprint, every
memory event written during a run, including the reflection verdict, carries the
`request_id` of the request it belongs to.
