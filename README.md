# Study Planning Agent

A study-planning agent that turns a student's assignments and calendar
availability into a reviewed weekly plan. Every decision is recorded in SQLite,
and the agent is verified by automated tests and a scenario-based evaluation.

**Course:** Software Engineering and AI Agent Fundamentals (GAINBAN-SZOFMEIN-1)
**Team:** Mogajane Ditso Ofile, Salokhov Jahongir, Issaka Mohammed Abass

## Quick start

Requires Python 3.10+; no third-party packages. Run every command from the project root.

```powershell
python run.py --reset-db                      # successful run: planning, tool use, memory, reflection
python inspect_database.py                    # request state, plan rows, memory and tool-call trace
python -m unittest discover -s tests -v       # 14 tests: unit, integration, system, acceptance
python evaluate_agent.py                      # 4 scenarios with metrics and error analysis
python run.py --reset-db --calendar-fail      # calendar outage: Failed, reflection skipped, input kept
python run.py --reset-db --no-assignments     # missing input: WaitingForInput, no tool call
python -m agent.reflection_demo               # reflection rejects a flawed plan
```

`--reset-db` deletes `study_planning_agent.db` before the run. Without it, a new
request is added to the existing database.

## How it works

```text
run.py ─> AgentCoordinator ─> PlanningAgent ─> StudyPlanningOrchestrator ─> Planner ─> PlanningPolicy (max 2.0 h)
                          │                                             ├─> CalendarPort  (Factory + Decorator + FakeCalendarAdapter)
                          │                                             ├─> StudyRepository ─┐
                          │                                             └─> MemoryStore ─────┴─> SQLite
                          └─> ReflectionAgent (only after Completed)
```

Request states: `Idle → Observing → CallingCalendarTool → Planning → Completed`,
or `WaitingForInput` (no assignments) and `Failed` (calendar unavailable).

## Repository structure

```text
├── adapters/      SQLite repository and memory, fake calendar, logging decorator
├── agent/         coordinator, planning and reflection agents, orchestrator, planner, policy, states
├── db/            schema.sql
├── docs/          requirements, models, architecture, data model, Scrum, patterns, testing, final evidence
├── domain/        Student, Assignment, StudyPlan, PlanItem
├── factories/     CalendarAdapterFactory
├── ports/         CalendarPort, StudyRepository, MemoryStore (interfaces)
├── tests/         unit, integration, system and acceptance tests
├── evaluate_agent.py
├── inspect_database.py
└── run.py
```

## Documentation

Start with [`docs/final/README.md`](docs/final/README.md): it links the
requirement traceability, the demo script, and the lessons and limitations.

| Topic | Folder |
|---|---|
| Stakeholders, requirements, use cases, user stories | `docs/` |
| Class, object, package and ER models | `docs/models/` |
| Activity, state and sequence models | `docs/behavior/` |
| Architecture, interfaces, decisions | `docs/architecture/`, `docs/agent-integration/` |
| Relational design and normalization | `docs/data-model/` |
| Scrum artefacts | `docs/project-management/` |
| SOLID and design patterns | `docs/design-patterns/` |
| Test strategy, TDD, evaluation, recorded outputs | `docs/testing/` |

## Project history

Each week was developed on its own branch and merged into `main`.

| Week | Result |
|---|---|
| 1 | Git workflow and an introductory agent simulator (branch `feature/mini-agent`) |
| 2 | Requirements engineering and use-case model |
| 3 | Structural models and Python domain model |
| 4 | Behavioral models and executable agent workflow |
| 5 | Layered architecture with ports and adapters |
| 6 | Relational data model, normalization, SQLite persistence |
| 7 | Coding standards, code review, branching (Presentation 1) |
| 8 | Scrum sprint planning and governance |
| 9 | SOLID refactoring, Factory and Decorator |
| 10 | Testing, TDD and agent evaluation |
| 11 | Planning, reflection and coordinator agents |
| Final | Linked reflection trace (TDD), final models, traceability, code clean-up |
