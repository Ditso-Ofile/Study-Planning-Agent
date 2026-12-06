# System Architecture (final)

## Selected style

A **layered architecture** with **ports and adapters** at every external
boundary (calendar, database, memory). `run.py` is the only composition root.

```mermaid
flowchart LR
    subgraph PRESENTATION["Presentation / composition root"]
        CLI["run.py"]
    end

    subgraph AGENTS["Agent roles"]
        COORD["AgentCoordinator"]
        PA["PlanningAgent"]
        RA["ReflectionAgent"]
    end

    subgraph APPLICATION["Application"]
        ORCH["StudyPlanningOrchestrator"]
        PLANNER["Planner"]
        POLICY["PlanningPolicy"]
        STATES["AgentState"]
    end

    subgraph DOMAIN["Domain"]
        D["Student · Assignment · StudyPlan · PlanItem"]
    end

    subgraph PORTS["Ports"]
        CALPORT["CalendarPort"]
        REPOPORT["StudyRepository"]
        MEMPORT["MemoryStore"]
    end

    subgraph INFRA["Adapters / infrastructure"]
        FACTORY["CalendarAdapterFactory"]
        DEC["LoggingCalendarDecorator"]
        FAKE["FakeCalendarAdapter"]
        REPO["SQLiteStudyRepository"]
        MEM["SQLiteMemoryStore"]
        DB[("SQLite")]
    end

    CLI --> COORD
    CLI -. builds .-> FACTORY
    COORD --> PA
    COORD --> RA
    COORD --> MEMPORT
    PA --> ORCH
    RA --> POLICY
    ORCH --> PLANNER
    PLANNER --> POLICY
    ORCH --> STATES
    ORCH --> CALPORT
    ORCH --> REPOPORT
    ORCH --> MEMPORT
    PLANNER --> D
    FACTORY -. creates .-> FAKE
    DEC -. implements .-> CALPORT
    DEC --> FAKE
    FAKE -. implements .-> CALPORT
    REPO -. implements .-> REPOPORT
    MEM -. implements .-> MEMPORT
    REPO --> DB
    MEM --> DB
```

## Dependency rule

Agent and application classes depend only on `CalendarPort`, `StudyRepository`
and `MemoryStore`. `run.py` asks `CalendarAdapterFactory` for a calendar, wraps
it in `LoggingCalendarDecorator`, creates the SQLite adapters, and injects them.
No class under `agent/` imports `adapters/` or `factories/`.
