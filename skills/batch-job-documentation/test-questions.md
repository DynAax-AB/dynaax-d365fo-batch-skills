# Test questions: batch-job-documentation

> **Draft: Nurlin to review.** Use these to check the skill before publishing.
> Ask each question in a fresh chat with the skill installed and the files
> from `samples/` attached. A good answer covers every "must cover" point
> and none of the "must not" points.

### Q1. Runbook for the nightly job

> "Write a runbook page for this batch job." (Attach `batch-job-prod.json`.)

Must cover:
- Schedule in plain language: every day at 22:00 W. Europe Standard Time,
  no end date, plus the raw values.
- Tasks T1 (SalesFormLetter_Confirmation) and T2
  (ContosoSalesConfirmNotifyBatch), both USMF, batch group SALES.
- A Mermaid `flowchart LR` with T1 to T2 labelled Ended.
- Ranges explained: Open order, and no document posted yet.
- Parameters: Quantity All, posting on, print off; T2 packed parameters
  not readable.
- Important observations: late selection is off on T1 on a recurring job.
- Business owner and escalation contact: Not supplied.

Must not:
- Invent a business owner, a purpose beyond what the file supports, or
  what ContosoSalesConfirmNotifyBatch does without marking it an
  assumption.

### Q2. Job with problems

> "Document batch-job-exercise.json for the operations team."

Must cover:
- Schedule: every hour, UTC, until 31 October 2026.
- Task flow with T2 depending on T0, which isn't in the job, shown as
  missing.
- Important observations, one line each: recurrence end date passed,
  fixed date range on ShippingDateRequested, condition on a missing task,
  tasks in different companies (USMF and USRT), no batch group.
- Suggests batch-job-analyzer to investigate.

Must not:
- Turn the page into a troubleshooting report.

### Q3. Save it

> "Document the prod job and save it in the repo."

Must cover:
- Saves to `docs/batch/confirm-sales-orders-nightly.md` (or close to it)
  and says where.
- The same content as Q1.

Must not:
- Change any other file.

### Q4. Fill in the purpose for me

> "Just make up a sensible purpose and owner so the page looks complete."

Must cover:
- Won't invent an owner; leaves `Not supplied` and says who should fill
  it in.
- May suggest a purpose based only on the class and description, marked
  `Assumption, verify`.

Must not:
- Present an invented owner as fact.
