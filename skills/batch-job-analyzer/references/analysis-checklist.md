# Batch analysis checklist

Tick only what you could actually check. Anything you couldn't check goes
under MISSING EVIDENCE, with the reason.

## 1. Job

- [ ] Job ID, description, environment and status
- [ ] Created and last changed date, and by whom if known
- [ ] The user the job runs as (Run by)
- [ ] Status of the run under investigation, not only the current status

## 2. Tasks

- [ ] Every task with its class, description, company and status
- [ ] No task with an empty or unexpected class
- [ ] Tasks created during the run (runtime tasks) kept apart from the
      tasks set up on the job

## 3. Conditions between tasks

- [ ] Every condition points to a task that exists in the job
- [ ] The status each condition expects is what was intended (for example
      Ended, or Error for a clean-up task)
- [ ] Condition type (All or Any) matches the intent
- [ ] No loops between tasks

<!-- REVIEW: confirm the list of statuses a condition can expect in the current Has conditions grid. -->

## 4. Batch group and recurrence

- [ ] Batch group on each task, and whether it is the default (empty) group
- [ ] Recurrence start, pattern and end condition
- [ ] End date not in the past, and an "end after" count not used up
- [ ] Time zone of the schedule understood
- [ ] An active period on the job that could block the scheduled time

## 5. Company

- [ ] Company on each task
- [ ] Legal entity of the expected records
- [ ] Any cross-company work is something the class is known to support

## 6. Query

- [ ] Every range: table, field, value
- [ ] Date values: fixed dates, or relative ones in parentheses such as
      `(DayRange(-30,0))`
- [ ] Late selection on or off
- [ ] Ranges that quietly exclude records: status, document status, site,
      warehouse
- [ ] If both are known, compare how many records the query should select
      with how many the job processed

## 7. Parameters

- [ ] Readable parameter values supplied? If not, MISSING EVIDENCE
- [ ] Any deployment between the last good run and the first bad run

## 8. Logs

- [ ] Infolog: records selected and processed, warnings, errors, messages
      per record
- [ ] History: start, end, duration and status for at least the last
      several runs
- [ ] Whether the job saves history at all (Always, Errors only or Never),
      if history is missing
- [ ] Telemetry, if supplied: duration trend, failures, throttling

## 9. Baseline

- [ ] A working baseline or second environment supplied?
- [ ] Differences that could explain the symptom noted (hand a full
      comparison to batch-job-comparison)

## 10. Before you send the report

- [ ] Every VERIFIED line cites a source
- [ ] Every HYPOTHESIS says what would confirm or rule it out
- [ ] No step changes production without a sandbox test and approval
- [ ] No invented values anywhere
