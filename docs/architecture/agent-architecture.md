# Agent Architecture (final)

```mermaid
flowchart TD
    GOAL["Goal: generate a weekly study plan"] --> COORD["AgentCoordinator"]
    COORD --> PA["PlanningAgent.execute()"]
    PA --> OBSERVE["Orchestrator: observe assignments"]
    OBSERVE --> INPUT{"Assignments available?"}
    INPUT -- No --> WAIT["WaitingForInput"]
    INPUT -- Yes --> TOOL["Tool use: CalendarPort via Decorator"]
    TOOL --> TOOLRESULT{"Tool succeeded?"}
    TOOLRESULT -- No --> FAIL["Failed + tool_calls FAILED"]
    TOOLRESULT -- Yes --> PLAN["Planning: Planner + PlanningPolicy"]
    PLAN --> SAVE["Persist plan, state and memory"]
    SAVE --> DONE["Completed"]
    DONE --> REFLECT["Reflection: ReflectionAgent.review()"]
    REFLECT --> VERDICT["Memory: verdict linked to request_id"]
    WAIT --> SKIP["Coordinator skips reflection, records why"]
    FAIL --> SKIP
```

## Agent responsibilities

| Capability | Component | Evidence at runtime |
|---|---|---|
| Planning | `PlanningAgent` → `StudyPlanningOrchestrator` → `Planner` | `STATE -> Planning`, `PLAN ->` lines |
| Tool use | `CalendarPort` (Factory + Decorator + Adapter) | `DECORATOR -> calendar call ...`, `tool_calls` row |
| Memory | `MemoryStore` → `SQLiteMemoryStore` | `memory_events` rows linked to `request_id` |
| Reflection | `ReflectionAgent` + shared `PlanningPolicy` | `REFLECTION CHECK -> ...`, `ACCEPTED` / `REJECTED` |
| Coordination | `AgentCoordinator` | reflection only after `Completed`; skip reason stored otherwise |
