# Final Project: Study Planning Agent

The submitted system is the `main` branch. One command runs the whole agent:

```powershell
python run.py --reset-db
```

| Evidence | Where |
|---|---|
| Requirement traceability | [traceability.md](traceability.md) |
| Live-demo script with expected output | [demo-script.md](demo-script.md) |
| Lessons, limitations, next steps | [reflection.md](reflection.md) |
| Structural models (class, object, package, ER) | [../models/](../models/) |
| Behavioral models (activity, state, sequence) | [../behavior/](../behavior/) |
| Architecture and ports | [../architecture/](../architecture/), [../agent-integration/](../agent-integration/) |
| SOLID and patterns | [../design-patterns/](../design-patterns/) |
| Scrum artefacts | [../project-management/](../project-management/) |
| Tests, TDD, evaluation | [../testing/](../testing/), `tests/`, `evaluate_agent.py` |

## Final sprint changes

| Commit | Change |
|---|---|
| RED | `test_reflection_verdict_is_linked_to_its_planning_request` fails: verdict stored with `request_id = NULL` |
| GREEN | `AgentCoordinator` passes the request id to every memory event it writes |
| REFACTOR | `PlanningAgent.last_state` / `last_request_id` replace `planning_agent.orchestrator.*` access |
| Test | Acceptance test also checks NFR-04: assignments survive a calendar outage |
| Demo | `inspect_database.py` prints the memory and tool-call trace of the latest request |
| Docs | All structural and behavioral Mermaid diagrams updated to final class, table and state names |

Verification: `python -m unittest discover -s tests -v` → 14 tests, OK.
