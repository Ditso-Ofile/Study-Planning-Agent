# Object Diagram (final)

Runtime snapshot after `python run.py --reset-db`. Values match the output of
`python inspect_database.py`.

```mermaid
flowchart LR
    student1["student1 : Student<br/>student_id = 1<br/>name = Alex Student"]
    a111["a111 : Assignment<br/>title = Agent Design Patterns<br/>estimated_hours = 3.0<br/>priority = 1"]
    a112["a112 : Assignment<br/>title = Multi-Agent Coordination<br/>estimated_hours = 1.5<br/>priority = 2"]
    plan1["plan1 : StudyPlan"]
    item1["item1 : PlanItem<br/>scheduled_slot = Monday 14:00-16:00<br/>planned_hours = 2.0"]
    item2["item2 : PlanItem<br/>scheduled_slot = Tuesday 10:00-12:00<br/>planned_hours = 1.5"]
    req1["request1 : planning_requests row<br/>status = Completed"]

    student1 --> a111
    student1 --> a112
    plan1 --> student1
    plan1 --> item1
    plan1 --> item2
    item1 --> a111
    item2 --> a112
    req1 --> student1
```

`item1.planned_hours` is 2.0, not 3.0: `PlanningPolicy` caps one session at two hours.
