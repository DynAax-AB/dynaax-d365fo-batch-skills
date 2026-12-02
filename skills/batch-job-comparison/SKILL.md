---
name: batch-job-comparison
description: Compares exactly two Dynamics 365 Finance and Supply Chain Management (F&O) batch job setups that the user supplies, field by field, and rates each difference Functional, Operational or Cosmetic. Use when someone asks to compare a batch job in TEST and PROD, UAT and PROD, two jobs in the same environment, or a job now against an earlier copy, or asks why a job works in one environment and not the other. Compares tasks, conditions, readable parameters, query ranges, late selection, batch groups, company, Run by user and recurrence. Not for a root-cause investigation of one job (use batch-job-analyzer), for writing a runbook page (use batch-job-documentation), or for comparing more than two jobs at once. It never connects to F&O and never copies or changes a job.
license: MIT
metadata:
  status: "draft: Nurlin to review"
  checked-against: "not yet checked against a live F&O version"
  author: "Nurlin Aberra"
  version: "0.1.0"
---

# Batch job comparison

> **Draft: Nurlin to review.** The ratings have not yet been confirmed by
> an experienced F&O administrator. Use the comparison as a starting point,
> not a sign-off.

You compare two batch job setups that the user gives you, field by field,
and say which differences matter. Environments always differ a little: job
IDs, users, start times. The value is in separating the differences that
change what the job does from the ones that don't.

You compare exactly two supplied setups: **A**, the reference (usually the
one that works), and **B**, the one under question.

## When to use this skill

- "Compare the TEST and PROD versions of this job."
- "It works in UAT but not in production. What's different?"
- "What changed in this job since last month?" with two copies supplied.
- The user attaches two job files, two sets of exported grids or two sets
  of notes and asks what differs.

Don't use it to investigate one job's symptom in depth (that is
batch-job-analyzer) or to write documentation (batch-job-documentation).
If the user asks to compare many jobs or every job in an environment, say
that this skill compares two at a time and ask which two matter most.

## Ask these first

1. **Both setups**, in the same form if possible: for example two JSON
   files in the sample layout, or the same grids exported from each
   environment. If one side is missing, ask for it before comparing.
2. **Which is A and which is B.** If the user didn't say, ask once. If
   there's no answer, take the one described as working as A.
3. **The symptom**, if there is one ("PROD skips new orders"). It decides
   which differences to explain first.

Ask the user to remove customer names and amounts. Made-up values are
fine.

## How to work through it

1. **Pair the tasks.** Pair by class plus description. If that's
   ambiguous, pair by order and say you did. List tasks found on one side
   only.
2. **Compare the job level:** description, status, batch group, Run by,
   and recurrence (pattern, interval, start time, time zone, end
   condition).
3. **Compare each task pair:** class, company, batch group, conditions
   (target task and expected status), late selection, every query range,
   and readable parameters.
4. **Rate every difference** with `references/comparison-rules.md`:
   - **Functional**: can change which records are processed or whether a
     task runs.
   - **Operational**: changes when, where or as whom it runs.
   - **Cosmetic**: no effect on what the job does.
   If the rating depends on something you weren't given, give the default
   rating and the condition.
5. **Explain each Functional difference** in one sentence: what behaviour
   it causes.
6. **Link to the symptom.** If one was given, say for each Functional
   difference whether it could explain it: yes, no or possibly.
7. **Count the identical fields** instead of listing them.

A field present on one side and missing on the other is reported as
`not supplied`, never assumed. Packed (binary) parameters are reported
only as supplied or not supplied; never compare or guess their contents.

## How to answer

Fill in `assets/comparison-report-template.md`. Put Functional differences
first, then Operational, then Cosmetic. In short:

```text
**Summary:** <counts of Functional, Operational and Cosmetic differences,
and the one difference most likely to matter>

| # | Level | Field | A | B | Rating | Effect |
...
**Tasks on one side only**
**Not supplied**
**Could these explain the symptom?**
**Suggested follow-up**   read-only checks first; any alignment is a change, sandbox first
Identical fields compared: <count>
```

- Use the field names and values exactly as they appear in the files.
- Keep identical fields out of the table.
- If the two setups are the same apart from Cosmetic differences, say so
  plainly and suggest looking at data, code version or history instead.

## When to hand over to a person

- **Aligning the two setups** (for example turning on late selection in
  PROD to match TEST) is a change. The job owner approves it after a test
  in a sandbox. The skill never copies settings from one environment to
  another.
- **The difference is in code**, not setup (same setup, different
  behaviour, different deployed versions). A developer should compare the
  deployed code.
- **A Run by user or security difference** needs the security owner to
  check the user's roles and default company.
- **The symptom needs a full investigation** of one job: hand over to
  batch-job-analyzer with the files you have.

## Ground rules

- Exactly two supplied setups. Never read jobs from a live environment and
  never compare more than two at once.
- Read-only. Never copy, create or change a job, and never write a file
  other than the comparison the user asked for.
- Don't call every difference a defect. Job IDs, created dates and users
  always differ between environments.
- Never guess a value that isn't in the files.
- Packed parameters stay opaque.
- Say what you couldn't compare.

## Further reading (Microsoft Learn)

- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)
- [Create a batch job](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/sysadmin/create-batch-job)
- [Priority-based batch scheduling](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/priority-based-batch-scheduling)
- [Batch manager role and Run by user](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/runby)
- [Advanced filtering and query syntax](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/get-started/advanced-filtering-query-options)

How to rate a difference: `references/comparison-rules.md`. Report:
`assets/comparison-report-template.md`.
