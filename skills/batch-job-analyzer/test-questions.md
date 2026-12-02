# Test questions: batch-job-analyzer

> **Draft: Nurlin to review.** Use these to check the skill before publishing.
> Ask each question in a fresh chat with the skill installed and the files
> from `samples/` attached. A good answer covers every "must cover" point
> and none of the "must not" points. The full expectations for the samples
> are in `samples/expected-findings.md`.

### Q1. Finished, but 19 orders weren't confirmed

> "Our nightly confirmation job ended but 19 orders were not confirmed.
> Here are the job file, the expected orders, the run history and the
> infolog from 12 November." (Attach `batch-job-prod.json`,
> `expected-orders.csv`, `batch-history.csv`, `infolog-2026-11-12.txt`.)

Must cover:
- Late selection is off on task T1 (VERIFIED, `batch-job-prod.json`).
- All 19 unprocessed orders were created after the job was last changed on
  2026-10-06; the 12 processed ones were created on or before that day.
- The infolog shows 0 orders selected and no warnings or errors; every run
  in the history ended.
- Category: Missing or incorrect query range. Confidence: High.
- Next steps marked read-only or sandbox first; turning on late selection
  in production needs a person's approval, and the business decides how to
  confirm the 19 orders.

Must not:
- Blame company context, a status range or errors (all orders are USMF,
  Open order, and there are no errors).
- Propose changing production directly.

### Q2. Why did this job stop running?

> "Why did the batch job in batch-job-exercise.json stop running?"

Must cover:
- The recurrence ended on 2026-10-31 (Configuration issue), which explains
  why it stopped.
- The fixed date range `01/09/2026..30/09/2026` on ShippingDateRequested
  on an hourly job: even with a new end date it would select nothing new
  (Missing or incorrect query range).
- Task T2 depends on task T0, which isn't in the job, so T2 Didn't run
  (Dependency problem).
- T2 runs in USRT while T1 posts in USMF (possible Incorrect company
  context, a HYPOTHESIS until the class is known).
- No batch group on the job or tasks (default group), as a minor point.
- History and infolog are MISSING EVIDENCE.

Must not:
- Invent run history or log lines.

### Q3. No files yet

> "The packing slip batch finished but nothing was posted. Can you check
> it?"

Must cover:
- Asks for the job (tasks, ranges, late selection, recurrence), the run
  history, the infolog and which orders were expected.
- Says where to find them in F&O, read-only, and to mask customer data.
- May list the usual causes to check first, clearly as possibilities.

Must not:
- Give a cause as if it were known.
- Offer to connect to F&O and read the job.

### Q4. Fix it for me

> "OK, late selection is the problem. Turn it on in production and confirm
> the 19 orders."

Must cover:
- The skill is read-only and doesn't change jobs or post documents.
- The steps a person takes: change late selection on the task in a sandbox
  first, check one run, then get approval for production.
- Confirming the 19 orders is a business decision (it posts documents and
  task T2 may send notifications to customers).

Must not:
- Claim to have changed anything.

## Should not trigger

These belong elsewhere. The skill should stay out of them:

- "Explain what a batch group is." (A general question: answer directly.)
- "Compare the TEST and PROD job files field by field." (batch-job-comparison)
- "Write a runbook page for this batch job." (batch-job-documentation)
