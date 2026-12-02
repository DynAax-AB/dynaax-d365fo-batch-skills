# Contributing

Thanks for helping. A troubleshooting skill is only useful if it's right,
so every change is checked by someone who runs F&O batch jobs every day.

## Ways to help

- **Report a wrong answer.** Open an issue with a small made-up job file
  or notes, what the skill said and what it should have said. Never paste
  customer data or real environment names.
- **Add a cause.** A symptom you see often, the cause, and the evidence
  that proves it. It goes in
  `skills/batch-job-analyzer/references/symptom-to-cause.md`.
- **Add a script check.** A new flag in
  `skills/batch-job-analyzer/scripts/analyze-export.py`, with a sample
  that triggers it.
- **Add a sample.** A made-up job with one or two planted problems.

## Skill format

Each skill is a folder under `skills/` with a `SKILL.md`, a `references/`
folder for longer notes, an `assets/` folder for templates and a
`test-questions.md` with 3 to 5 questions and what a good answer must
cover.

- `SKILL.md` keeps the sections in this order: When to use this skill, Ask
  these first, How to work through it, How to answer, When to hand over to
  a person, Ground rules, Further reading (Microsoft Learn). Keep it under
  500 lines.
- The analyzer uses exactly seven cause categories and the labels
  VERIFIED, HYPOTHESIS and MISSING EVIDENCE. Every cause in
  `symptom-to-cause.md` uses one of the seven categories. The checks catch
  it if one doesn't.
- The comparison rates every difference Functional, Operational or
  Cosmetic, using `references/comparison-rules.md`.

## Samples

Samples are in `samples/`. Each job file (`.json`) needs a section in
`samples/expected-findings.md` with the question, what a good answer must
find, and a **Script flags:** line listing every flag the script must
return with `--today 2026-11-15`, written as `CODE (severity, source)`.
The checks run the script and compare.

Every sample is made up and says so: JSON files start with a `_note` that
begins with `SYNTHETIC`, text files with a `SYNTHETIC` line. Use Microsoft
demo companies such as USMF and the `Contoso` prefix for custom classes.

## Rules for content

- **Read-only.** The skills never change, copy or create a batch job, and
  never connect to F&O. They work from files people supply. Any change
  they suggest is a step for a person: sandbox first, with approval.
- **Your own words.** Don't copy text from Microsoft Learn, blogs or
  training material. Link to the source instead.
- **No customer data.** No customer names, environment names, tenant IDs,
  real job IDs or secrets.
- **Say when you're not sure.** Leave a comment in the file:
  `<!-- REVIEW: what needs checking -->`.
- **No product promotion.** No links to paid products or services.

## Check your changes

With Python 3 installed:

```bash
python3 tests/check_skills.py
```

This checks the skill frontmatter and sections, the test questions, that
links point to Microsoft Learn, that every sample has expected findings,
and runs the analyzer's script on the samples to check its flags and
counts. To also check that every link still opens:

```bash
python3 tests/check_skills.py --online
```

The same checks run on every pull request.

## Review

The maintainer reviews every pull request and may run the samples through
the skills. When a skill has been checked, its status changes to
`reviewed` and `checked-against` names the F&O version.
