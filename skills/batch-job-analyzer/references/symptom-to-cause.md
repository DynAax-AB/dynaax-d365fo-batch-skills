# Symptoms and likely causes

Each row gives the evidence that supports the cause. Without that evidence
the cause stays a HYPOTHESIS. Every cause uses one of the seven categories
in `SKILL.md`.

## Ended, but fewer records processed than expected

| Likely cause | Category | Evidence that supports it |
|---|---|---|
| Late selection is off, and the skipped records were created after the job was set up or last changed | Missing or incorrect query range | Late selection is off; the skipped records have a created date after the job's last change date; the infolog shows few or no records selected |
| Fixed date in a range on a recurring job | Missing or incorrect query range | A range value holds actual dates (for example `01/09/2026..30/09/2026`) and the job recurs |
| A range filters on a status the skipped records don't have | Missing or incorrect query range | The skipped records' status differs from the range value |
| The task runs in a different company from the skipped records | Incorrect company context | Task company differs from the records' legal entity |
| The class catches errors per record and carries on | Functional processing problem | Infolog warnings or errors for specific records while the job ended normally |
| Records locked or in use by another job | Functional processing problem | Infolog says a record is in use; run times overlap in history |
| Saved parameters fell back to defaults after a deployment | Parameter serialization problem | Behaviour changed right after a deployment date; a newly set up job in a sandbox behaves correctly |

## A dependent task didn't run

| Likely cause | Category | Evidence |
|---|---|---|
| The condition expects Ended but the parent task ended in Error | Dependency problem | The condition's expected status; the parent's status in the same run |
| Condition type All, and one parent hasn't finished | Dependency problem | Several conditions on the task; one parent Waiting or Error |
| The condition points to a task that no longer exists, or tasks wait on each other in a loop | Dependency problem | The condition's task ID isn't in the task list |

## The job doesn't start, starts late or stopped running

| Likely cause | Category | Evidence |
|---|---|---|
| The recurrence end date has passed, or the "end after" count is used up | Configuration issue | Recurrence end condition against today's date |
| The job is on Withhold | Configuration issue | Job status |
| An active period on the job excludes the scheduled time | Configuration issue | The active period assigned to the job |
| Batch group with a low scheduling priority, or (on versions before priority-based scheduling) a group no batch server picks up | Configuration issue | Batch group and its priority; long Waiting time before Executing |
| All batch threads busy with long-running jobs | Performance issue | History shows a long wait before Executing; overlapping heavy jobs |

<!-- REVIEW: confirm how the default (empty) batch group is prioritised under priority-based scheduling. -->

## The job is slow

| Likely cause | Category | Evidence |
|---|---|---|
| Volume grew | Performance issue | Duration rises with record counts |
| One task does all the work, no parallel tasks | Performance issue | One task, long duration, no runtime tasks in history |
| Blocking, or throttling under load | Performance issue | Telemetry showing throttling or retries; overlapping heavy jobs |
| Slow custom code in the class | Performance issue | A trace pointing at specific methods or queries |

## Works in one environment, not in another

Compare, in this order: late selection, query ranges, company, batch group,
recurrence and time zone, conditions, class, the Run by user, and the
deployed code version. For a full field-by-field comparison of two job
files, hand over to the batch-job-comparison skill.
