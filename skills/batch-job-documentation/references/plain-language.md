# Plain-language wording

Use these patterns to turn raw setup values into sentences an operator
understands. Keep the raw value next to the sentence.

## Schedules

| Raw values | Say |
|---|---|
| Daily, interval 1, start 22:00, no end date | Every day at 22:00 (time zone), no end date |
| Hourly, interval 1, end date 2026-10-31 | Every hour until 31 October 2026, then it stops |
| Weekly, interval 2 | Every second week, on the start day |
| End after 10 occurrences | Runs 10 times, then stops |
| No recurrence | Runs once, at the scheduled start |

Always give the time zone. If an active period is set, add "only within
the active period <name>".

## Query ranges

| Range value | Say |
|---|---|
| `Open order` on SalesStatus | Only sales orders with status Open order |
| `None` on DocumentStatus | Only orders with no document posted yet |
| `!Invoiced` | Everything except Invoiced |
| `1` on InventSiteId | Only site 1 |
| `A*` | Values starting with A |
| `01/09/2026..30/09/2026` | Only dates from 1 to 30 September 2026 (fixed dates: flag it on a recurring job) |
| `(DayRange(-30,0))` | The last 30 days, counted from each run |
| `(LessThanDate(0))` | Dates before today, counted from each run |
| empty | No filter on this field |

Dates like `01/09/2026` can be read two ways. Say which reading you used
and that it depends on the user's date format.

## Late selection

- On: "The job looks for matching records each time it runs."
- Off: "The job uses the selection made when it was set up. Records
  created later may not be included." Add this to Important observations
  on a recurring job.

<!-- REVIEW: confirm the late selection wording against how F&O periodic posting jobs behave. -->

## Conditions

- "T2 starts after T1 has Ended."
- "T3 starts after T1 or T2 has Ended" for condition type Any.
- "T2 waits for T0, which isn't in this job, so T2 can't start" for a
  condition on a missing task.
