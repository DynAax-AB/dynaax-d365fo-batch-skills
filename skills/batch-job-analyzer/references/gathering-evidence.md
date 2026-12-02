# Where to find the evidence

Everything here is read-only. Collect it by hand from the F&O pages, and
remove customer names and amounts before sharing it.

| What | Where to find it |
|---|---|
| Job header: description, status, Run by, recurrence | System administration > Inquiries > Batch jobs. Export the grid to Excel, or note the values. |
| Tasks: class, company, batch group, status | Batch jobs > View tasks. Export the grid to Excel. |
| Conditions between tasks | Batch tasks > Has conditions, for each task with conditions |
| Query ranges and late selection | The task's parameters: open the records-to-include or Select dialog and note each table, field and value, and whether late selection is on |
| Readable parameters | The same dialog. Write down the values that matter, for example Quantity = All |
| Run history | Batch job history for the job. Export the grid to Excel. |
| Infolog of a run | The log for that run in Batch job history. Copy the text. |
| Expected records | A list from the relevant page (for example all sales orders) exported to Excel, with a created date and whether each was processed |
| Data from tables | Only on a sandbox copy, never production: SQL against `BatchJob`, `Batch`, `BatchConstraints`, `BatchJobHistory` and `BatchHistory` |

<!-- REVIEW: confirm the button names for the task's query (Select or Records to include) and for the run log in Batch job history. -->

## Using the script

`scripts/analyze-export.py` reads one job in the JSON layout described in
the repository's `samples/README.md`. To use it, type what you gathered
into that layout by hand, using the sample files as a pattern, and check
it before running the script. The script doesn't read Excel files and
doesn't convert them.

Without the script, the skill can read the Excel exports, pasted grids and
notes directly and do the same checks.
