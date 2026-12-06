# Lessons, Limitations and Next Steps

## Strongest improvement
The agent became **verifiable**: every run leaves a request state, linked memory
events and tool-call traces in SQLite; 14 automated tests cover four levels; and
`evaluate_agent.py` measures four scenarios including deliberate failures.

## Lesson learned
Writing traces is not enough; they must be linked. Until the final sprint the
reflection verdict was stored without a `request_id`, so it could not be tied to
the request it reviewed. A failing test exposed this, and the fix took three lines.

## Limitations / trade-offs
- The "agents" are deterministic Python components, not an LLM. This keeps tests
  and evaluation reproducible but limits flexibility of planning.
- The calendar is a fake adapter; real availability and authentication are not tested.
- A missing assignment *deadline* is not handled separately (AG-01 is only partly met).
- Reflection rejects a bad plan but does not trigger re-planning.

## Realistic next steps
1. PB-02 with TDD: detect a missing deadline and enter `WaitingForInput` (closes AG-01).
2. Add a real read-only calendar adapter behind `CalendarAdapterFactory`; no orchestrator change needed.
3. Let the coordinator re-plan once when reflection rejects a plan, and add an evaluation scenario for it.
