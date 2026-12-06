# Activity Diagram (final)

```mermaid
flowchart TD
    Start([Start: python run.py]) --> Create[Factory creates calendar adapter<br/>Decorator wraps it]
    Create --> Request[Coordinator starts PlanningAgent]
    Request --> Observe[Observe assignments]
    Observe --> HasAssignments{Assignments available?}
    HasAssignments -- No --> Wait([WaitingForInput<br/>no tool call, no plan])
    HasAssignments -- Yes --> Tool[Call CalendarPort.get_availability]
    Tool --> ToolOK{Calendar call successful?}
    ToolOK -- No --> Fail([Failed<br/>tool_calls = FAILED, input kept])
    ToolOK -- Yes --> Order[Order by priority, then deadline]
    Order --> Cap[Apply PlanningPolicy: max 2.0 h per session]
    Cap --> Save[Save StudyPlan and PlanItems]
    Save --> Complete[Completed]
    Complete --> Reflect{ReflectionAgent:<br/>coverage, 2 h cap, unique slots}
    Reflect -- all pass --> Accepted([Plan accepted, verdict stored])
    Reflect -- issue --> Rejected([Plan rejected, issues stored])
    Wait --> Skip[Coordinator skips reflection]
    Fail --> Skip
```
