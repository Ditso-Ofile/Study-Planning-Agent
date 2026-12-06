# Package Diagram (final)

Final package structure. Each box is a real folder or module in the repository;
arrows show import direction.

```mermaid
flowchart TB
    run["run.py<br/>composition root + CLI"]
    eval["evaluate_agent.py"]
    tests["tests/<br/>unit, integration, system, acceptance"]
    subgraph agent["agent/"]
        coord["coordinator.py · planning_agent.py · reflection_agent.py"]
        orch["orchestrator.py · planner.py · planning_policy.py · states.py"]
    end
    subgraph ports["ports/ (interfaces)"]
        p["CalendarPort · StudyRepository · MemoryStore"]
    end
    subgraph adapters["adapters/"]
        a["fake_calendar.py · logging_calendar.py<br/>sqlite_repository.py · sqlite_memory.py · sqlite_database.py"]
    end
    factories["factories/<br/>calendar_factory.py"]
    domain["domain/<br/>models.py"]
    db[("db/schema.sql<br/>SQLite")]

    run --> coord
    run --> factories
    run --> adapters
    eval --> orch
    tests --> agent
    tests --> adapters
    coord --> orch
    coord --> ports
    orch --> ports
    orch --> domain
    adapters --> ports
    adapters --> db
    factories --> adapters
```

The agent packages never import `adapters/` or `factories/`; only `run.py`,
`evaluate_agent.py` and the tests wire concrete classes together.
