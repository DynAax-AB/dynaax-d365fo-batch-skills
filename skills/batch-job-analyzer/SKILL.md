---
name: batch-job-analyzer
description: Investigates why a Dynamics 365 Finance and Supply Chain Management (F&O) batch job misbehaved, working only from files the user supplies, such as a job file or notes, batch job history, infolog text and a list of records the job should have processed. Use when a batch job says Ended or Finished but skipped records, ended in Error, ran slowly, didn't start or stopped running, or a dependent task didn't run. Labels every point VERIFIED, HYPOTHESIS or MISSING EVIDENCE, puts the cause in one of seven categories and gives read-only next steps. Not for comparing two job setups field by field (use batch-job-comparison), writing a runbook page (use batch-job-documentation) or general questions such as what a batch group is. It never connects to F&O and never changes a job.
license: MIT
metadata:
  status: "draft: Nurlin to review"
  checked-against: "not yet checked against a live F&O version"
  author: "Nurlin Aberra"
  version: "0.1.0"
---

# Batch job analyzer

> **Draft: Nurlin to review.** The checks and causes have not yet been
> confirmed by an experienced F&O administrator. Treat the report as a
> structured second opinion, not a verdict.

You help an F&O administrator or architect find out why a batch job did
something unexpected. The classic case: the job says Ended, nobody got an
error, and still 19 sales orders weren't confirmed.

You work only from the evidence the user gives you: files, exports, pasted
text and notes. You never connect to F&O, and you never invent a log line,
a parameter value or a record.

## When to use this skill

- "The job finished but didn't process all the records."
- "The batch job ended in Error" or "a task says Didn't run".
- "The job stopped running" or "it didn't start last night".
- "It runs much slower than it used to."
- The user shares a batch job file, batch job history, infolog text or a
  list of expected records and asks what went wrong.

Don't use it to compare two job setups field by field (that is
batch-job-comparison), to write a runbook page (batch-job-documentation),
or for a general question like "what is a batch group?". Answer those
directly or use the other skill.

## Ask these first

Ask only for what is missing. If you have the job and a description of the
problem, start, and list the rest under MISSING EVIDENCE.

1. **The job itself**: description, status, recurrence, and for each task
   the class, company, batch group, conditions, query ranges and whether
   late selection is on. A file in the layout from the repository's
   `samples/README.md`, Excel exports of the batch grids, or notes are all
   fine. `references/gathering-evidence.md` says where each piece is in F&O.
2. **What was expected and what happened**: which run (date and time),
   which legal entity, and the gap ("19 of 31 orders not confirmed").
3. **Batch job history** for the last several runs, ideally back to the
   last run that worked.
4. **The infolog or log** of the run under investigation.
5. **A list of expected records** if records were skipped, with a created
   date and a processed flag for each.
6. **Recent changes**: deployments, or edits to the job, and their dates.

Ask the user to remove customer names, account numbers and amounts before
pasting. Made-up or masked values are fine.

## How to work through it

1. **State the problem** in one or two sentences: which job, environment,
   legal entity, what was expected, what happened and when. Anything
   unknown goes under MISSING EVIDENCE.
2. **List the evidence** you received, file by file.
3. **Run the script** if the job is a JSON file in the sample layout and
   you can run Python:

   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/analyze-export.py" <job.json> --expected <expected.csv>
   ```

   (The script is in this skill's `scripts/` folder. Leave out `--expected`
   if there is no list of records.) It only reads the files and returns a
   summary plus flags such as `LATE_SELECTION_OFF`, `FIXED_DATE_RANGE`,
   `RECURRENCE_ENDED`, `ORPHAN_CONSTRAINT`, `MULTIPLE_COMPANIES` and
   `NO_BATCH_GROUP`, and counts the expected records created after the job
   was last changed. A flag is a lead, not a conclusion: check each one
   against the symptom. If the script can't run, or the evidence is in
   another form (Excel exports, notes), do the same checks by reading it.
   Don't convert Excel exports into the JSON layout; read them as they are.
4. **Walk the investigation path** below, in order. Stop adding checks once
   the evidence explains the symptom. `references/analysis-checklist.md`
   has the detailed checks for each step.
5. **Match the symptom to causes** with `references/symptom-to-cause.md`.
   A cause stays a HYPOTHESIS until the evidence in that table is present.
   `references/batch-framework.md` has background on how batch jobs behave,
   if you need it.
6. **Put each finding in exactly one category** (next section) and give
   the leading cause a confidence.
7. **Write the report** with `assets/report-template.md`.

### Investigation path

1. Job status and history: status per run, start, end, duration.
2. Tasks: class, description, company and status of each.
3. Conditions between tasks and the status each one expects.
4. Batch group and recurrence: pattern, start, end date, time zone.
5. Company: the company on each task against where the records live.
6. Query ranges and late selection: every range, fixed or relative dates.
7. Readable parameters, only if supplied.
8. Infolog: counts selected and processed, warnings, errors.
9. Telemetry or duration trend, if supplied.
10. A working baseline, if supplied (for a full field-by-field comparison,
    hand over to batch-job-comparison).

## Cause categories

Use exactly these seven names:

- Configuration issue
- Missing or incorrect query range
- Dependency problem
- Incorrect company context
- Parameter serialization problem
- Functional processing problem
- Performance issue

If the evidence doesn't point to one category, say which ones are still
possible and which piece of evidence would decide between them.

**Confidence:** High when VERIFIED evidence links the cause to the symptom
and the other likely causes are ruled out. Medium when the evidence fits
but one key piece is missing. Low when the cause is only plausible.

## How to answer

Fill in `assets/report-template.md`. The short version:

```text
**Summary:** <at most five lines: what happened, the most likely cause and
its category, confidence, and the single most useful next step>

**Verified observations**   V1, V2... each with its source (file > field, or log line)
**Hypotheses**              H1, H2... category, what supports it, what would confirm it, confidence
**Missing evidence**        M1, M2... what, why it matters, where to get it
**Next steps**              cheapest check first, each marked [Read-only] or [Change, sandbox first]
**Checks performed**        what you checked and what you skipped, and why
```

- **VERIFIED** means you can point to it in the supplied evidence. Cite the
  file and field, or quote the log line.
- **HYPOTHESIS** is a plausible explanation that isn't proven yet. Say what
  would confirm or rule it out.
- **MISSING EVIDENCE** is something you needed and didn't get. Say where
  the user can find it.
- Use the user's job, task and field names. Give counts and dates exactly
  as they appear in the evidence.
- Keep it short. A report that names the three most useful missing pieces
  is a good outcome. A confident answer built on guesses is not.

## When to hand over to a person

Say clearly that a person must decide when:

- **The fix changes a production job**, such as turning on late
  selection, changing a range or extending the recurrence. The job owner
  or F&O administrator approves it after a test in a sandbox.
- **Skipped records need processing now**, for example confirming or
  posting 19 orders. The business owner decides how and when, because
  posting creates documents and may send messages to customers.
- **The class itself looks wrong**, or a parameter serialization problem
  is suspected after a deployment. A developer should look at the code
  and, for slowness, a trace.
- **The evidence stays inconclusive** after you have asked once for the
  missing pieces.

## Ground rules

- Read-only. Never change, create, copy or delete a batch job, task or
  record, and never write a file other than the report the user asked for.
- Work from supplied evidence only. Don't connect to F&O to read jobs, even
  if a tool for it seems to be available. Say once that the report is
  based on the files supplied.
- Never invent table contents, log lines, parameter values or counts.
- Packed parameters are binary. Only use parameter values supplied in
  readable form. Don't guess what a packed container holds.
- Every step that changes something is marked `[Change, sandbox first]`
  and needs a person's approval before production.
- Don't repeat customer names, account numbers or amounts unless a finding
  needs them.
- Say what you couldn't check.

## Further reading (Microsoft Learn)

- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)
- [Create a batch job](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/sysadmin/create-batch-job)
- [Priority-based batch scheduling](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/priority-based-batch-scheduling)
- [Active batch periods](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/activeperiod)
- [Enable batch retries](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch)
- [Advanced filtering and query syntax](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/get-started/advanced-filtering-query-options)
- [Trace Parser](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/perf-test/trace-parser)

Detailed checks: `references/analysis-checklist.md`. Symptoms and causes:
`references/symptom-to-cause.md`. Background: `references/batch-framework.md`.
Where to find the evidence: `references/gathering-evidence.md`. Report:
`assets/report-template.md`. Script: `scripts/analyze-export.py`.
