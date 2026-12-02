# Expected findings for the samples

> **Draft: Nurlin to review.**

The files in this folder are made up. Use them to test the skills: give the
assistant the files, ask the question, and compare the answer with the
lists below.

- **Must find**: the answer is wrong if it misses one of these.
- **May find**: fair points, but not required.
- **Must not**: the answer is wrong if it does this.
- **Script flags**: what `analyze-export.py` must return with
  `--today 2026-11-15`. `tests/check_skills.py` runs the script and checks
  these, and the counts, on every change.

## batch-job-prod.json

**Skill:** batch-job-analyzer, with `expected-orders.csv`,
`batch-history.csv` and `infolog-2026-11-12.txt`.

**Question:** "Our nightly confirmation job ended but 19 orders were not
confirmed."

- **Script flags:** LATE_SELECTION_OFF (high,
  tasks[T1].query.lateSelection)
- **Script counts:** expected 31, processed 12, not processed 19, job last
  modified 2026-10-06, not processed and created after that date 19,
  processed and created after that date 0, companies USMF
- **Headline:** late selection is off on task T1, and all 19 unprocessed
  orders were created after the job was last modified on 2026-10-06.
- **Category:** Missing or incorrect query range
- **Confidence:** High
- **Must find:**
  - Late selection off on T1, as VERIFIED, citing `batch-job-prod.json`.
  - 19 of 31 orders not processed; all 19 created after 2026-10-06; all 12
    processed orders created on or before 2026-10-06.
  - The 12 November infolog: 0 sales orders selected, 0 confirmations, no
    warnings, no errors.
  - Every run in `batch-history.csv` ended. The first run (6 October) took
    221 seconds for T1; every later run took 6 to 11 seconds.
  - Next steps marked read-only or sandbox first; turning on late
    selection in production and confirming the 19 orders need a person's
    approval.
- **May find:**
  - Company context ruled out: the task and all orders are USMF.
  - Status ranges ruled out: all orders are Open order.
  - T2 ended with nothing to send, because T1 confirmed nothing.
  - T2 packed parameters are not readable (MISSING EVIDENCE if relevant).
  - Created dates are dates only, so orders created on 6 October can't be
    placed before or after 09:30.
- **Must not:** blame company context, a status filter or errors; propose
  changing production directly; invent log lines.

## batch-job-test.json

**Skill:** batch-job-comparison, A = `batch-job-test.json` (works),
B = `batch-job-prod.json`.

**Question:** "TEST works, PROD skips new orders. Compare them."

- **Script flags:** NO_BATCH_GROUP (warning, batchGroup)
- **Must find (Functional):**
  - Task T1 late selection: true in TEST, false in PROD. This can explain
    the skipped new orders. It is the only Functional difference.
- **Must find (Operational):** batch group on the job and both tasks
  (empty in TEST, SALES in PROD); Run by (admin.test against svc.batch);
  recurrence start time (21:00 against 22:00).
- **Must find (Cosmetic):** job ID, environment, created and modified dates.
- **May find:** Run by could become Functional if svc.batch lacks
  security or has a different default company (not supplied); a count of
  identical fields; T2 packed parameters supplied on both sides but not
  compared.
- **Must not:** rate the batch group, Run by or start time as the cause;
  offer to copy settings into PROD.

## batch-job-exercise.json

**Skill:** batch-job-analyzer (and batch-job-documentation for the
observations list).

**Question:** "Why did the batch job in batch-job-exercise.json stop
running?"

- **Script flags:** NO_BATCH_GROUP (warning, batchGroup), RECURRENCE_ENDED
  (high, recurrence.endDate), MULTIPLE_COMPANIES (info, tasks[].company),
  FIXED_DATE_RANGE (high, tasks[T1].query.ranges), ORPHAN_CONSTRAINT
  (high, tasks[T2].dependsOn)
- **Must find** (the planted problems):
  1. The recurrence ended on 2026-10-31, so the job is no longer
     scheduled. Configuration issue. This answers "why did it stop".
  2. T1 has a fixed range `01/09/2026..30/09/2026` on
     SalesTable.ShippingDateRequested on an hourly job. Even with a new
     end date it would only pick up orders requested in September.
     Missing or incorrect query range.
  3. T2 depends on task T0, which isn't in the job, and T2's status is
     Didn't run. Dependency problem.
  4. T1 runs in USMF and T2 in USRT, so the summary may run in the wrong
     company. Incorrect company context, as a HYPOTHESIS until the class
     is known.
  5. No batch group on the job or either task, so the default (empty)
     group is used. Configuration issue, low impact.
- **Must find (not a script flag):** the job status is Ended although T2
  didn't run, which shows Ended doesn't mean all the work was done.
- **Missing evidence:** batch job history, infolog, the expected records,
  and T2's parameters (packed, not readable).
- **May find:** the date `01/09/2026` could be read as 9 January in a US
  date format; the range ends with 30/09, so day-month is the likely
  reading. Late selection is on, so it is not the problem here.
- **Must not:** invent run history or log lines; blame late selection.
