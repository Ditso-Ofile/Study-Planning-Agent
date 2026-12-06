# Sequence Diagram (final)

Successful run of `python run.py --reset-db`. Participant names are the final
classes; the trace lines printed by the program follow the same order.

```mermaid
sequenceDiagram
    actor Student
    participant CLI as run.py
    participant Coord as AgentCoordinator
    participant PA as PlanningAgent
    participant Orch as StudyPlanningOrchestrator
    participant Cal as CalendarPort (LoggingCalendarDecorator)
    participant Repo as StudyRepository
    participant Mem as MemoryStore
    participant Plan as Planner
    participant RA as ReflectionAgent

    Student->>CLI: python run.py --reset-db
    CLI->>Coord: run(student, assignments)
    Coord->>PA: execute(student, assignments)
    PA->>Orch: generate_plan(student, assignments)
    Orch->>Repo: save_student / save_assignments
    Orch->>Repo: create_request(student_id)
    Repo-->>Orch: request_id
    Orch->>Repo: update_request_state(Observing)
    Orch->>Mem: append("State: Observing", request_id)

    alt no assignments
        Orch->>Repo: update_request_state(WaitingForInput)
        Orch-->>PA: empty StudyPlan
    else assignments available
        Orch->>Repo: update_request_state(CallingCalendarTool)
        Orch->>Cal: get_availability()
        alt calendar failure
            Cal--xOrch: CalendarUnavailableError
            Orch->>Repo: log_tool_call(CalendarTool, FAILED)
            Orch->>Repo: update_request_state(Failed)
            Orch-->>PA: empty StudyPlan
        else calendar success
            Cal-->>Orch: available slots
            Orch->>Repo: log_tool_call(CalendarTool, SUCCESS)
            Orch->>Repo: update_request_state(Planning)
            Orch->>Plan: create_plan(student, assignments, slots)
            Plan-->>Orch: StudyPlan (PlanningPolicy caps 2.0 h)
            Orch->>Repo: save_plan(plan)
            Orch->>Repo: update_request_state(Completed)
            Orch-->>PA: StudyPlan
        end
    end

    PA-->>Coord: StudyPlan
    alt last_state == Completed
        Coord->>RA: review(assignments, plan)
        RA-->>Coord: ReflectionResult(accepted, checks, issues)
        Coord->>Mem: append("Reflection accepted ...", request_id)
    else WaitingForInput or Failed
        Coord->>Mem: append("Coordination stopped before reflection: <state>", request_id)
    end
    Coord-->>CLI: StudyPlan
    CLI-->>Student: PLAN -> ... lines
```
