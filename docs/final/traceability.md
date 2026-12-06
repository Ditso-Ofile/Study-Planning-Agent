# Requirement Traceability (final)

## Main trace: safe failure of the calendar tool

| Step | Evidence |
|---|---|
| Stakeholder need | Preserve data during service failure (`docs/requirements.md`, traceability table) |
| Requirement | **NFR-04**: failed external-service calls shall be reported without silently deleting task data |
| User story / acceptance | US-01, US-03; acceptance test *Given a calendar outage, when a plan is requested, then the failure is controlled* |
| Behavioral model | State machine: `CallingCalendarTool → Failed`; sequence diagram `calendar failure` branch |
| Structural model | `CalendarPort`, `CalendarUnavailableError`, `LoggingCalendarDecorator` (re-raises), `StudyRepository.log_tool_call` |
| Code | `agent/orchestrator.py`: `except CalendarUnavailableError` → `log_tool_call(..., "FAILED", ...)` → `move_to(FAILED)`; `agent/coordinator.py` skips reflection |
| Tests | `tests/test_acceptance_workflows.py::test_given_calendar_outage_...` (state Failed, 1 FAILED tool call, assignment still stored); `tests/test_calendar_integration.py::test_decorator_preserves_calendar_failure` |
| Evaluation | `evaluate_agent.py` scenario `calendar_failure`: `behavior_correct=True`, `error=tool_failure` |
| Runtime | `python run.py --reset-db --calendar-fail` then `python inspect_database.py` → `state=Failed`, `TOOL CALL -> CalendarTool FAILED`, `assignments: 2` |

## Second trace: bounded study sessions

| Step | Evidence |
|---|---|
| Need / story | US-01: generate a realistic weekly plan |
| Rule | One study session is at most 2.0 h; negative estimates are rejected |
| Model | `PlanningPolicy.session_hours()` in the class diagram; activity step "Apply PlanningPolicy" |
| Code | `agent/planning_policy.py`, used by `Planner` and `ReflectionAgent` |
| TDD | Commits `RED` cec5583 → `GREEN` 9c62419 → `REFACTOR` 2f0198f |
| Tests | `tests/test_planning_policy.py` (3 unit tests), `tests/test_reflection_agent.py::test_rejects_session_over_two_hours` |
| Runtime | `PLAN -> Monday 14:00-16:00: Agent Design Patterns (2.0 h)` for a 3.0 h assignment |

## Requirement coverage

| Requirement | Status | Evidence / note |
|---|---|---|
| FR-01 enter assignments | Partial | Assignments are domain objects passed by `run.py`; no interactive input form |
| FR-02 generate plan | Implemented | `Planner`, system + acceptance tests |
| FR-03 regenerate after change | Partial | Re-running creates a new request and plan; no edit command |
| FR-04 show reason for ordering | Partial | Ordering rule (priority, then deadline) is documented and tested; not printed per item |
| FR-05 / FR-06 completed tasks | Not implemented | Out of scope for this semester |
| NFR-01 plan within 10 s | Implemented | Full run and 14 tests finish in well under 1 s |
| NFR-02 / AG-03 no calendar writes | Implemented by design | `CalendarPort` has read-only `get_availability()` |
| NFR-04 keep data on failure | Implemented | Main trace above |
| AG-01 / AG-02 no invented data | Partial | Missing assignments → `WaitingForInput`; a missing *deadline* is not modelled separately (backlog PB-02) |
| AG-04 expose influencing data | Partial | Memory events and tool-call traces in SQLite |
