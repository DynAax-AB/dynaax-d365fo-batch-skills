# D365 F&O batch job skills

[![Check skills](https://github.com/DynAax-AB/dynaax-d365fo-batch-skills/actions/workflows/check.yml/badge.svg)](https://github.com/DynAax-AB/dynaax-d365fo-batch-skills/actions/workflows/check.yml)
![Status: draft for review](https://img.shields.io/badge/status-draft%20for%20review-orange)
![No live connection needed](https://img.shields.io/badge/live%20connection-not%20needed-0d9488)
[![Works with Claude and Copilot Studio](https://img.shields.io/badge/works%20with-Claude%20%C2%B7%20Copilot%20Studio-8A2BE2)](docs/install.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

**The batch job said Finished. 19 orders weren't confirmed.**

Free AI skills for Dynamics 365 Finance and Supply Chain Management (F&O)
batch jobs. Give the assistant the job's setup, its history and the log,
and it tells you what it can prove, what it suspects and what it still
needs to see. It can also compare two job setups field by field and write
a runbook page for a job.

> **Status: draft.** The skills are waiting for review by an experienced F&O
> administrator before the first release. Use the answers as a second
> opinion, not a sign-off.

## What problem this solves

A batch job ends without an error, and the business finds out days later
that orders weren't confirmed or packing slips weren't posted. "Ended"
only means no task crashed. The real reason hides in a setting: late
selection switched off, a fixed date in a query range, a task in the wrong
company, a condition on a task that no longer exists, a recurrence that
quietly ran out.

Finding it means going through the job, its tasks, the history and the
infolog in the right order, and keeping what you know apart from what you
guess. These skills teach an AI assistant to do that:

- every point is labelled **VERIFIED**, **HYPOTHESIS** or **MISSING
  EVIDENCE**, with the file and field it came from
- the cause goes in one of seven categories, with a confidence
- next steps start with the cheapest read-only check; any change is for a
  person to make in a sandbox first

The skills work from files you export or write down. They **never connect
to F&O** and never change, copy or create a job.

## How it works

```mermaid
flowchart LR
    admin["🧑‍💻 <b>F&O administrator</b><br/>a job ended, but<br/>the work wasn't done"]
    files["📄 <b>Files you supply</b><br/>job setup, history,<br/>infolog, expected records"]
    ai["🤖 <b>AI assistant</b><br/>Claude, Claude Code<br/>or Copilot Studio"]
    skills["🧩 <b>These skills</b><br/>🔎 batch-job-analyzer<br/>⚖️ batch-job-comparison<br/>📘 batch-job-documentation"]
    report["📝 <b>Report</b><br/>verified facts, hypotheses,<br/>missing evidence, next steps"]
    owner["🧑‍💼 <b>Job owner</b><br/>approves any change,<br/>sandbox first"]

    admin --> files --> ai
    skills -- "loaded when the<br/>question fits" --> ai
    ai --> report
    report -.-> owner

    classDef people fill:#fce7f3,stroke:#db2777,stroke-width:2px,color:#0f172a
    classDef input fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#0f172a
    classDef ai fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#0f172a
    classDef skill fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#0f172a
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#0f172a
    class admin,owner people
    class files input
    class ai ai
    class skills skill
    class report output
```

The skills are instructions, reference notes and one small Python script
for the AI assistant. The script only reads the file you point it at; it
uses the Python standard library and never connects to anything.

## What's inside

| Skill | You say | You get back |
|---|---|---|
| [batch-job-analyzer](skills/batch-job-analyzer/SKILL.md) | "The job ended but 19 orders weren't confirmed" | A report: verified observations, hypotheses with a category and confidence, missing evidence, read-only next steps |
| [batch-job-comparison](skills/batch-job-comparison/SKILL.md) | "It works in TEST, not in PROD. Compare these two." | Every difference between the two setups, rated Functional, Operational or Cosmetic, and which ones could explain the symptom |
| [batch-job-documentation](skills/batch-job-documentation/SKILL.md) | "Write a runbook page for this job" | A page with the schedule in plain language, the tasks, a Mermaid task flow, what each range selects, and observations |

The analyzer sorts every cause into one of seven categories: configuration
issue, missing or incorrect query range, dependency problem, incorrect
company context, parameter serialization problem, functional processing
problem, or performance issue. Its script flags late selection off, fixed
dates in ranges on recurring jobs, recurrences that have ended, conditions
on missing tasks, tasks in different companies and missing batch groups,
and counts how many skipped records were created after the job was last
changed.

Each skill folder has a `SKILL.md`, the detail in `references/` and
`assets/`, and `test-questions.md` with sample questions and what a good
answer must cover.

## Example

A real answer from Claude following the draft batch-job-analyzer skill, given the files in [samples/](samples/):

![Claude explaining why a nightly batch job ended but 19 sales orders weren't confirmed](docs/images/example-batch-analysis.png)

## Try it on the samples

[samples/](samples/) has a made-up nightly job that ends every night while
new orders pile up unconfirmed, the same job from a TEST environment where
it works, the run history, the infolog, the list of expected orders, and a
second job with several planted problems.
[expected-findings.md](samples/expected-findings.md) lists what a good
answer must find in each. [samples/README.md](samples/README.md) explains
the file layout and how to gather the same data from your own environment
by hand.

## Install

**Claude (web or desktop app):** download the skill zips from Releases,
then Customize > Skills > + > Create skill > Upload a skill.

**Claude Code:**

```text
/plugin marketplace add DynAax-AB/dynaax-d365fo-batch-skills
/plugin install d365fo-batch-skills@d365fo-batch-skills
```

Then, in a folder with your files: *"Why did this batch job skip these
orders?"*

**Copilot Studio:** upload each skill to your agent under Build > Skills >
Add skill > Upload a skill. The install guide shows how to package it.

Full steps: [docs/install.md](docs/install.md).

## Accuracy

- The checks and causes are written from scratch and link to
  [Microsoft Learn](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)
  for the official documentation. Points still to be confirmed are marked
  `REVIEW` in the files.
- The skills tell the assistant to work only from what you supply, to say
  what it couldn't check, and never to invent log lines, values or counts.
- A report doesn't replace testing a change in a sandbox or the job
  owner's approval.
- This is a community project. It isn't affiliated with or endorsed by
  Microsoft.

Missed a cause, or blamed the wrong thing? Please
[open an issue](CONTRIBUTING.md#ways-to-help).

## Contributing

New causes, checks, samples and fixes are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the format and the checks to run.

## Licence

[MIT](LICENSE). Free to use, change and share.
