# How to rate a difference

| Field | Default rating | Why |
|---|---|---|
| Task class | Functional | Different code runs |
| Task company | Functional | A different legal entity's records are in scope |
| Late selection | Functional | Decides whether the query runs again each time or keeps the selection made at setup |
| Query range added, removed or changed | Functional | Changes which records are selected |
| Fixed against relative date in a range | Functional | Fixed dates go stale on recurring jobs |
| Condition target or expected status | Functional | Decides whether a dependent task runs |
| Condition type All against Any | Functional | Same |
| Readable parameter values | Functional | Changes what the class does |
| Task present on one side only | Functional | Work is missing or extra |
| Recurrence end date in the past on one side | Functional | The job won't run again on that side |
| Job status Withhold on one side | Functional | It won't run |
| Recurrence pattern or interval | Operational | Changes how often it runs |
| Recurrence start time or time zone | Operational | Changes when it runs. Functional if it now runs before the data it needs is ready |
| Batch group | Operational | Changes scheduling priority (on older versions, which batch servers run it). Functional if the group isn't picked up in that environment |
| Run by user | Operational | Functional if the user lacks security or has a different default company |
| Job ID, record IDs, created and modified dates | Cosmetic | Always differ between environments |
| Environment name | Cosmetic | Expected to differ |
| Description text | Cosmetic | Unless it's used to pair tasks |
| Packed parameters | Not compared | Binary; report only whether supplied |

When the default rating depends on something you weren't given, give the
default and the condition, for example: "Operational. Functional if batch
group SALES isn't set up in PROD (not supplied)."

<!-- REVIEW: confirm the batch group wording against priority-based scheduling, required from 10.0.38. -->
