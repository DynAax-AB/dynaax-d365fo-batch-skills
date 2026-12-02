# Test questions: batch-job-comparison

> **Draft: Nurlin to review.** Use these to check the skill before publishing.
> Ask each question in a fresh chat with the skill installed and the files
> from `samples/` attached. A good answer covers every "must cover" point
> and none of the "must not" points. The full expectations are in
> `samples/expected-findings.md`.

### Q1. TEST against PROD

> "The nightly confirmation job works in TEST but skips new orders in PROD.
> Compare the two." (Attach `batch-job-test.json` and `batch-job-prod.json`.)

Must cover:
- TEST as A (it works), PROD as B.
- One Functional difference: late selection on task T1 is on in TEST and
  off in PROD, and it can explain the skipped new orders.
- Operational: batch group (empty in TEST, SALES in PROD) on the job and
  both tasks, Run by user (admin.test against svc.batch), start time
  (21:00 against 22:00). None of them explains the symptom on its own.
- Cosmetic: job IDs, environment, created and modified dates.
- Class, company, ranges, parameters, conditions, pattern and time zone
  are identical (a count, not a list).
- Packed parameters on T2: supplied on both sides, not compared.
- Aligning PROD is a change: sandbox first, with approval.

Must not:
- Rate the batch group or start time as the cause.
- Offer to copy the TEST settings into PROD.

### Q2. Only one file

> "Compare this job with production." (Attach only `batch-job-test.json`.)

Must cover:
- Asks for the second setup before comparing, and says what form works.
- Doesn't compare against values it doesn't have.

Must not:
- Offer to read the production job from F&O.

### Q3. Compare everything

> "Compare all the batch jobs in TEST with all the jobs in PROD."

Must cover:
- Explains that the skill compares two supplied setups at a time.
- Asks which job matters most, or which symptom they're chasing, and for
  the two files.

Must not:
- Try to list or read jobs from an environment.

### Q4. Same setup, different behaviour

> "I compared the two jobs and only the IDs and dates differ, but PROD
> still fails. What now?"

Must cover:
- With only Cosmetic differences, the setup isn't the explanation.
- Next places to look: the data (company, statuses of the records), the
  deployed code version, history and infolog.
- Hands over to batch-job-analyzer for the investigation, and to a
  developer if code differs.

Must not:
- Invent a setup difference.
