# Batch job: <description>

| | |
|---|---|
| Environment | |
| Job ID | |
| Purpose (one sentence) | |
| Business owner | Not supplied |
| Batch group | |
| Runs as | |
| Documented from | <file name>, <date> |

## Schedule

In plain language: <...>

| Pattern | Interval | Start | Time zone | End condition |
|---|---|---|---|---|

## Tasks

| # | Task | Class | Company | Batch group | Depends on |
|---|---|---|---|---|---|

## Task flow

```mermaid
flowchart LR
  T1["T1: <task>"] -->|Ended| T2["T2: <task>"]
```

## Record selection

| Task | Table.Field | Value | Meaning |
|---|---|---|---|

Late selection: <On, Off or Not supplied> for each task.

## Parameters

| Task | Parameter | Value |
|---|---|---|

Packed (binary) parameters present but not readable: <tasks>.

## Important observations

- <Only what the file shows, one line each. No speculation.>

## Operating notes

- Check the last run: System administration > Inquiries > Batch jobs, then the job's batch job history.
- What Ended means: every task returned without an unhandled error. It doesn't prove every expected record was processed.
- Alerts: <Not supplied, or who is alerted and when>
- Escalation contact: Not supplied.
