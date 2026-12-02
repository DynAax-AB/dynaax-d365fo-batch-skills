# Batch job troubleshooting report

**Job:** <description> (<job ID>)
**Environment and company:** <environment> / <company>
**Run investigated:** <date and time, or "not specified">
**Based on:** <list of files or pasted text>. Supplied evidence only, no live connection to F&O.

## 1. Summary

<At most five lines: what happened, the most likely cause and its category,
confidence (High, Medium or Low), and the single most useful next step.>

## 2. Problem

- Expected: <...>
- Actual: <...>
- Gap: <for example "19 of 31 expected orders not confirmed">

## 3. Verified observations

**VERIFIED** means it can be seen in the supplied evidence.

| # | Observation | Source (file > field, or log line) |
|---|---|---|
| V1 | | |

## 4. Hypotheses

**HYPOTHESIS** means a plausible explanation that isn't proven yet.

| # | Hypothesis | Category | Supported by | Would confirm or rule it out | Confidence |
|---|---|---|---|---|---|
| H1 | | | | | |

Categories: Configuration issue, Missing or incorrect query range,
Dependency problem, Incorrect company context, Parameter serialization
problem, Functional processing problem, Performance issue.

## 5. Missing evidence

**MISSING EVIDENCE** means information that was needed but not supplied.

| # | What is missing | Why it matters | Where to get it |
|---|---|---|---|
| M1 | | | |

## 6. Next steps

Cheapest check first. Each step is marked `[Read-only]` or
`[Change, sandbox first]`. A change step is tried in a sandbox first and
needs a person's approval before production.

1. [Read-only] ...
2. [Change, sandbox first] ...

## 7. Checks performed

<Which steps of the investigation path were checked, and which were
skipped and why.>
