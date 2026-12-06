# State Machine Diagram (final)

States are the values of `agent/states.py::AgentState`. Every transition is
written to `planning_requests.status` and appended to `memory_events` by
`StudyPlanningOrchestrator.move_to()`.

```mermaid
stateDiagram-v2
    [*] --> Idle: create_request()
    Idle --> Observing: generate_plan()
    Observing --> WaitingForInput: no assignments
    Observing --> CallingCalendarTool: assignments available
    CallingCalendarTool --> Failed: CalendarUnavailableError
    CallingCalendarTool --> Planning: availability received
    Planning --> Completed: plan saved
    WaitingForInput --> [*]: reflection skipped
    Failed --> [*]: reflection skipped
    Completed --> [*]: ReflectionAgent reviews plan
```

Reflection is not a request state: `AgentCoordinator` runs `ReflectionAgent`
only after `Completed` and stores the verdict as a memory event linked to the
same request.
