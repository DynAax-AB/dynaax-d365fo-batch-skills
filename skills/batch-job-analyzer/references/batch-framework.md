# How F&O batch jobs behave: background notes

Use this file only when you need background. It is a working summary
written for this skill, not Microsoft documentation. Check details on
Microsoft Learn before relying on them in a customer document.

## Building blocks

| Concept | What it is | Where an administrator sees it |
|---|---|---|
| Batch job | The thing that is scheduled. Has a description, status, recurrence and one or more tasks. | System administration > Inquiries > Batch jobs |
| Batch task | One piece of work in a job. Runs one class, in one company, with that class's saved parameters. | Batch jobs > View tasks |
| Batch group | A group of tasks. With priority-based scheduling it sets the scheduling priority; on older versions it decided which batch servers ran the task. | Batch group setup under System administration |
| Condition | A rule that a task waits until another task reaches a given status. | Batch tasks > Has conditions |
| Recurrence | The schedule: start date and time, pattern, end condition. | Batch jobs > Batch job > Recurrence |
| Batch job history | One record per run with status and timings, plus task history and the log. | Batch job history, from the Batch jobs page |

<!-- REVIEW: confirm the menu path to the batch group setup page and to Batch job history in the current version. -->

Tables that often appear in exports: `BatchJob`, `Batch` (the tasks),
`BatchConstraints`, `BatchGroup`, `BatchJobHistory`, `BatchHistory`. Direct
SQL is only possible on a development or sandbox copy, never on production.

## Statuses

Withhold, Waiting, Executing, Error, Ended (shown as Finished in some
places), Ready, Didn't run, Canceling, Canceled. A job's status comes from
its tasks.

<!-- REVIEW: check the exact status names and spelling in the current version. -->

**Ended doesn't mean the work was done.** It means every task returned
without an unhandled error. A recurring job goes back to Waiting after
each run while its recurrence is still valid.

## Why Ended doesn't mean every record was processed

- The class works on the records its **saved query** selects. If the
  query selects fewer records than expected, the class still ends
  normally.
- With **late selection** off, many periodic jobs select their records
  when the job is set up, and keep that selection. Records created later
  aren't picked up. With late selection on, the query runs again each time
  the job runs.
- Each task runs in **one company**. Records in another legal entity are
  out of reach for that task.
- Many posting classes catch errors per record, write them to the infolog
  and carry on. The job still ends without an error.
- A dependent task whose condition isn't met ends as **Didn't run**, and
  the job can still end.

<!-- REVIEW: confirm which periodic jobs offer late selection, where the option is on the batch tab of the posting dialog, and that with it off the selection is fixed when the job is set up. -->

## Saved (packed) parameters

A batch class saves its dialog values with `pack()` into a container on
the task. The container is binary. If a deployment changes the class's
list of saved values or its version, old saved values may not unpack
correctly and the class may fall back to defaults. That is the "parameter
serialization problem" category. The evidence is usually indirect: the
behaviour changed right after a deployment, and a newly set up job in a
sandbox works.

## Dates in query ranges

A range such as `01/09/2026..30/09/2026` is fixed. It points at September
forever. Relative dates use SysQueryRangeUtil methods in parentheses, for
example `(DayRange(-30,0))` for the last 30 days or `(LessThanDate(0))`.
A recurring job with a fixed date range is a common reason for records
being skipped without any error.

## Batch groups and scheduling

From version 10.0.38, priority-based batch scheduling is required. Batch
groups then set a scheduling priority (Low, Normal, High, Critical or
Reserved capacity) instead of tying tasks to particular batch servers.
A task with no batch group is in the default (empty) batch group.

## History

A job can be set to save history Always, Errors only or Never. If the
history for a run is missing, check this setting before assuming the job
didn't run.
