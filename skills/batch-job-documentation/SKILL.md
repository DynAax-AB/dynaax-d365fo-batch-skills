---
name: batch-job-documentation
description: Writes a runbook page for one Dynamics 365 Finance and Supply Chain Management (F&O) batch job from a setup file or notes the user supplies, with the schedule in plain language, a table of tasks, a Mermaid diagram of the task flow, what each query range selects, readable parameters and anything that looks risky. Use when someone asks to document a batch job, write a runbook or operations page, describe a job's tasks and conditions for a handover or an audit, or explain a job to an operator. Not for finding out why a job failed (use batch-job-analyzer) or comparing two jobs (use batch-job-comparison). It never connects to F&O and never changes a job.
license: MIT
metadata:
  status: "draft: Nurlin to review"
  checked-against: "not yet checked against a live F&O version"
  author: "Nurlin Aberra"
  version: "0.1.0"
---

# Batch job documentation

> **Draft: Nurlin to review.** The template and wording have not yet been
> checked by an experienced F&O administrator. Check the page before you
> publish it to your team.

You turn the setup of one batch job into a page an operations team can use
without opening F&O: what the job does, when it runs, what each task does
and in what order, which records it picks, and what to check when it
misbehaves.

You document what the file says. You don't troubleshoot and you don't
guess what a class does.

## When to use this skill

- "Document this batch job." / "Write a runbook page for it."
- "We're handing this job over to the operations team. Describe it."
- "The auditors want a description of our nightly jobs" with one job's
  setup supplied.
- The user supplies a job file in the sample layout, exported batch grids
  or notes, and wants a readable page.

Don't use it to work out why a job failed (batch-job-analyzer) or to
compare two setups (batch-job-comparison). One page covers one job; for
several jobs, do them one at a time.

## Ask these first

1. **The job's setup**: a file in the layout from the repository's
   `samples/README.md`, exported grids of the job and its tasks, or notes.
2. **Who reads the page**: operators, key users or auditors. Default to
   operators.
3. **Owner and escalation contact**, if they should be on the page.
   Otherwise write `Not supplied`.
4. **Where it goes**: in the chat, or saved as a file. Only write a file
   if the user asks.

Don't hold up the page for missing details. Write `Not supplied` and move
on.

## How to work through it

1. **Read the setup.** If the job is a JSON file in the sample layout and
   the batch-job-analyzer skill is also installed, you may run its script
   for a tidy summary. Otherwise read the file directly.
2. **Fill in `assets/batch-doc-template.md`** section by section. A
   section with no data says `Not supplied`; never drop a section.
3. **Write the schedule in plain language** as well as the raw values,
   for example "Every day at 22:00 W. Europe Standard Time, no end date".
   `references/plain-language.md` has wording for schedules and ranges.
4. **Draw the task flow** as a Mermaid `flowchart LR`: one node per task,
   one arrow per condition, labelled with the status the condition
   expects. A task with no conditions has no incoming arrow. A condition
   pointing at a task that isn't in the job gets a dashed arrow from a
   node marked "missing".
5. **Explain each query range** in plain language ("Only sales orders
   with status Open order").
6. **List important observations** that are visible in the file: late
   selection off, fixed dates on a recurring job, a recurrence end date in
   the past, a condition on a missing task, tasks in different companies,
   no batch group. One line each, no speculation, and suggest the
   batch-job-analyzer skill if one of them needs investigating.
7. **Mark assumptions.** If you add anything the file doesn't say, such as
   what a standard class usually does, mark it `Assumption, verify`.

## How to answer

Return the filled-in template from `assets/batch-doc-template.md`, in
Markdown, ready to paste into a wiki or repository:

```text
# Batch job: <description>
<key facts table>
## Schedule           plain language + raw values
## Tasks              table: task, class, company, batch group, depends on
## Task flow          Mermaid flowchart LR
## Record selection   table of ranges with their meaning, late selection per task
## Parameters         readable values; packed ones listed as not readable
## Important observations
## Operating notes
```

- Write for an operator: short sentences, no X++ unless asked.
- Use the job's own names and values exactly.
- If the user asked for a file, save it as
  `docs/batch/<job-description-in-kebab-case>.md` and say where it is.

## When to hand over to a person

- **Purpose and business owner** aren't in the setup. The job owner fills
  them in; don't invent them.
- **An observation looks like a real problem** (for example late selection
  off on a job that should pick up new records). The job owner decides;
  suggest batch-job-analyzer for the investigation.
- **The page is for an audit.** Someone responsible for the job should
  check it against the live setup before it is handed in.

## Ground rules

- Document only what the supplied setup says. Never read a job from a
  live environment.
- Read-only. Never change, copy or create a job. Write a file only when
  the user asks for one.
- Never invent values, owners or contacts. Write `Not supplied`.
- Packed parameters are binary. Say they exist; don't guess their
  contents.
- Don't troubleshoot on the page. Observations are one line each.
- Leave out customer names and amounts.

## Further reading (Microsoft Learn)

- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)
- [Create a batch job](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/sysadmin/create-batch-job)
- [Set up batch alerts](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/alerts)
- [Active batch periods](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/activeperiod)
- [Advanced filtering and query syntax](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/get-started/advanced-filtering-query-options)

Page template: `assets/batch-doc-template.md`. Plain-language wording:
`references/plain-language.md`.
