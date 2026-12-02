# Samples

Everything in this folder is **synthetic sample data**. No file here came
from a real environment. The JSON layout is made up for these skills: it is
not an official Microsoft export format.

| File | What it is |
|---|---|
| `batch-job-prod.json` | The "broken" job: it ends every night, but new orders aren't confirmed |
| `batch-job-test.json` | The same job in TEST, where it works |
| `expected-orders.csv` | 31 orders that should have been confirmed, with a Processed flag |
| `batch-history.csv` | Run history of the PROD job, 6 October to 12 November 2026 |
| `infolog-2026-11-12.txt` | Infolog text for the PROD run under investigation |
| `batch-job-exercise.json` | A second job with several planted problems |
| `expected-findings.md` | What a good answer must find in each sample |

## Try it

Give the assistant the files and ask, for example:

- "Our nightly confirmation job ended but 19 orders were not confirmed.
  Here are the job, the expected orders, the history and the infolog."
- "Compare batch-job-test.json and batch-job-prod.json. TEST works, PROD
  skips new orders."
- "Write a runbook page for batch-job-prod.json."

Then compare the answer with [expected-findings.md](expected-findings.md).

The analyzer's script can also be run on its own, from the repository
folder:

```bash
python3 skills/batch-job-analyzer/scripts/analyze-export.py samples/batch-job-prod.json --expected samples/expected-orders.csv --today 2026-11-15
```

## JSON fields

- `jobId`, `description`, `environment`, `status`, `batchGroup`, `runBy`
- `createdDateTime`, `modifiedDateTime`
- `recurrence`: `pattern`, `interval`, `startDateTime`, `timeZone`,
  `endDate`, `endAfterOccurrences`
- `tasks[]`: `taskId`, `description`, `className`, `company`, `batchGroup`,
  `status`
  - `dependsOn[]`: `taskId`, `expectedStatus`
  - `query`: `lateSelection`, `ranges[]` (`table`, `field`, `value`)
  - `parameters`: readable values, when someone wrote them down
  - `packedParameters`: a placeholder showing the binary container exists

The expected-records CSV needs a `Processed` column (Yes or No), a
`CreatedDate` column (YYYY-MM-DD) and, ideally, a `Company` column.

## Getting your own data into this shape

There is no built-in "export batch job as JSON" button. Gather the data by
hand, read-only:

- the Batch jobs and batch tasks grids, exported to Excel;
- screenshots or notes of each task's query ranges and late selection,
  from the task's parameters;
- the batch job history for the job, exported to Excel, and the log text
  of the run you care about;
- on a sandbox copy only, never production: SQL against `BatchJob`,
  `Batch`, `BatchConstraints` and `BatchJobHistory`.

Then type what you gathered into the layout above, using the sample files
as a pattern, and check it before you run anything. The skills can also
read the Excel exports and notes directly, without the JSON layout; only
the script needs it.

Remove customer names, account numbers and amounts before you share any
of it.
