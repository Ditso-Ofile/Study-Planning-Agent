# Live Demo Script (rehearsed, run from clean `main`)

```powershell
git switch main
git pull
git status                                  # must be clean
```

| # | Command | Point out |
|---|---|---|
| 1 | `python run.py --reset-db` | `FACTORY`/`DECORATOR` = tool use; `STATE ->` lines = planning workflow; `DATABASE -> study plan 1 saved` = persistence; `REFLECTION CHECK` + `ACCEPTED` = reflection and coordination; `PLAN ->` = result (3.0 h capped to 2.0 h) |
| 2 | `python inspect_database.py` | `state=Completed`, two `PLAN ROW` lines, seven `MEMORY ->` lines ending with the reflection verdict, `TOOL CALL -> CalendarTool SUCCESS` |
| 3 | `python -m unittest discover -s tests -v` | `Ran 14 tests ... OK`; names show unit, integration, system and acceptance levels |
| 4 | `python evaluate_agent.py` | Four scenarios; 50% task success, 100% controlled behavior, 100% goal-completion reliability; error analysis |
| 5 (if time) | `python run.py --reset-db --calendar-fail` then `python inspect_database.py` | `state=Failed`, `TOOL CALL -> CalendarTool FAILED`, `Coordination stopped before reflection: Failed`, assignments still stored |

Always run command 1 again before command 2 if command 5 was run earlier.
