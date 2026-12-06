# Behavioral Models (final)

Three views of the same final workflow (`AgentCoordinator.run()` →
`StudyPlanningOrchestrator.generate_plan()`), updated for the submitted code.
The Week 4 versions are in Git history (`week4-behavior-models`).

- `activity-diagram.md`: actions, decisions, success, waiting and failure paths, plus reflection
- `state-machine-diagram.md`: the `AgentState` values persisted in `planning_requests.status`
- `sequence-diagram.md`: messages between run.py, the coordinator, both agents, the orchestrator and the three ports
