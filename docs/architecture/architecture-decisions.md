# Architecture Decisions (final)

## ADR-01: Layered architecture with ports/adapters at external boundaries
**Status:** Accepted (Week 5), still in force.
Domain concepts stay independent; the orchestrator coordinates the use case;
external capabilities are reached through abstract ports.

## ADR-02: SQLite instead of JSON memory
**Status:** Accepted (Week 6). Replaced the Week 5 JSON memory adapter with `SQLiteMemoryStore`
and added `StudyRepository`, so request state, memory and tool-call traces can be
queried and joined. The orchestrator was unchanged except for the new port.

## ADR-03: Factory and Decorator for the calendar boundary
**Status:** Accepted (Week 9). `CalendarAdapterFactory` hides provider construction;
`LoggingCalendarDecorator` adds logging and re-raises failures unchanged.

## ADR-04: Extract PlanningPolicy (test-first)
**Status:** Accepted (Week 10). The 2-hour rule moved out of `Planner` into an
injected, unit-tested policy shared by `Planner` and `ReflectionAgent`.

## ADR-05: Separate agent roles around the tested core
**Status:** Accepted (Week 11, refined in the final sprint). `PlanningAgent`
delegates to the orchestrator; `ReflectionAgent` only reviews; `AgentCoordinator`
decides whether reflection runs and links every event it writes to the request.

## Coupling and cohesion review

| Component | Cohesion | Coupling observation |
|---|---|---|
| `domain/models.py` | Domain data only | No dependency on calendar, database or agents |
| `agent/planning_policy.py` | One business rule | Used by Planner and ReflectionAgent |
| `agent/planner.py` | Scheduling only | Depends on domain objects and the injected policy |
| `agent/orchestrator.py` | Workflow and state | Uses three ports, never concrete adapters |
| `agent/coordinator.py` | Role sequencing | Uses PlanningAgent's public properties, not its internals |
| `adapters/*` | One technology each | Replaceable behind their port |
| `factories/calendar_factory.py` | Calendar construction | Only place that names a concrete calendar class |

## Dependency direction

```text
run.py -> AgentCoordinator -> PlanningAgent / ReflectionAgent
                          -> StudyPlanningOrchestrator -> Planner -> PlanningPolicy
                                                    -> Ports <- Adapters (SQLite, calendar)
```
