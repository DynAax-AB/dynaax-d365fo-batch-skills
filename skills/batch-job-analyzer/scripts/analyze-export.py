#!/usr/bin/env python3
"""Summarise a batch job file and raise the same flags every time.

The script only READS the local files you name. It never connects to
Dynamics 365, never writes a file and needs only the Python standard library.

Usage:
    python3 analyze-export.py job.json
    python3 analyze-export.py job.json --expected expected-orders.csv
    python3 analyze-export.py job.json --today 2026-11-15

job.json uses the layout described in the repository's samples/README.md.
That layout is made up for these skills: it is not an official Microsoft
export format, and this script doesn't convert other formats into it.

--expected takes a CSV with one row per record the job should have
processed. The columns it uses are Processed (Yes/No), CreatedDate and
Company. --today fixes "today" so test runs give the same result.

The output is JSON: a summary of the job and its tasks, a list of flags
(severity, code, message, source field), and the expected-records counts.
"""

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime

DATE_LITERAL = re.compile(r"\b\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b")
DYNAMIC_VALUE = re.compile(r"^\(.*\)$")
YES_VALUES = ("yes", "true", "1")
JOB_FIELDS = ("jobId", "description", "environment", "status", "batchGroup",
              "createdDateTime", "modifiedDateTime", "runBy")


def parse_day(value):
    """Returns the date part of an ISO date or date-time string, or None."""
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "")).date()
    except ValueError:
        return None


def is_yes(value):
    return str(value or "").strip().lower() in YES_VALUES


def load_json(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        sys.exit(f"ERROR: file not found: {path}")
    except json.JSONDecodeError as err:
        sys.exit(f"ERROR: {path} is not valid JSON ({err})")


def add_flag(flags, severity, code, message, source):
    flags.append({"severity": severity, "code": code, "message": message, "source": source})


def analyze(job, today):
    """Returns the list of flags for one job. Pure checks on the file's values."""
    flags = []
    tasks = job.get("tasks") or []
    task_ids = {t.get("taskId") for t in tasks}
    recurrence = job.get("recurrence") or {}
    recurring = bool(recurrence.get("pattern"))

    if not job.get("batchGroup") and not any(t.get("batchGroup") for t in tasks):
        add_flag(flags, "warning", "NO_BATCH_GROUP",
                 "No batch group on the job or its tasks, so the default (empty) batch group is used.",
                 "batchGroup")

    end = parse_day(recurrence.get("endDate"))
    if end and end < today:
        add_flag(flags, "high", "RECURRENCE_ENDED",
                 f"Recurrence end date {end} is before {today}; the job will not be scheduled again.",
                 "recurrence.endDate")

    companies = sorted({t.get("company") for t in tasks if t.get("company")})
    if len(companies) > 1:
        add_flag(flags, "info", "MULTIPLE_COMPANIES",
                 f"Tasks run in different companies: {', '.join(companies)}.",
                 "tasks[].company")

    for task in tasks:
        where = f"tasks[{task.get('taskId', '?')}]"
        if not task.get("className"):
            add_flag(flags, "high", "EMPTY_CLASS", "Task has no class name.", where + ".className")

        for dep in task.get("dependsOn") or []:
            if dep.get("taskId") not in task_ids:
                add_flag(flags, "high", "ORPHAN_CONSTRAINT",
                         f"Task depends on task '{dep.get('taskId')}' which is not in this job.",
                         where + ".dependsOn")

        query = task.get("query")
        if not query:
            continue
        late = query.get("lateSelection")
        if late is False:
            add_flag(flags, "high" if recurring else "warning", "LATE_SELECTION_OFF",
                     "Late selection is off: the record selection may have been fixed when the job was set up.",
                     where + ".query.lateSelection")
        elif late is None:
            add_flag(flags, "info", "LATE_SELECTION_UNKNOWN",
                     "Late selection value was not supplied.", where + ".query.lateSelection")

        for rng in query.get("ranges") or []:
            value = str(rng.get("value", "")).strip()
            if DYNAMIC_VALUE.match(value) or not DATE_LITERAL.search(value):
                continue
            name = f"{rng.get('table', '?')}.{rng.get('field', '?')}"
            add_flag(flags, "high" if recurring else "warning", "FIXED_DATE_RANGE",
                     f"Range on {name} uses fixed date value '{value}'"
                     + (" on a recurring job." if recurring else "."),
                     where + ".query.ranges")

    return flags


def compare_expected(job, path):
    """Counts expected records against the job's last change date. Arithmetic only."""
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
    except FileNotFoundError:
        return {"error": f"file not found: {path}"}
    if not rows:
        return {"error": "expected-records file is empty"}

    columns = set(rows[0].keys())
    result = {"expectedCount": len(rows), "columns": sorted(columns)}

    if "Processed" in columns:
        done = [r for r in rows if is_yes(r["Processed"])]
        result["processedCount"] = len(done)
        result["notProcessedCount"] = len(rows) - len(done)

    setup_day = parse_day(job.get("modifiedDateTime") or job.get("createdDateTime"))
    if setup_day and {"CreatedDate", "Processed"} <= columns:
        def created_after(row):
            return (parse_day(row["CreatedDate"]) or date.min) > setup_day

        result["jobLastModified"] = str(setup_day)
        result["notProcessedCreatedAfterJobModified"] = sum(
            1 for r in rows if not is_yes(r["Processed"]) and created_after(r))
        result["processedCreatedAfterJobModified"] = sum(
            1 for r in rows if is_yes(r["Processed"]) and created_after(r))

    if "Company" in columns:
        result["companiesInExpected"] = sorted({r["Company"] for r in rows})
    return result


def summarise_task(task):
    query = task.get("query") or {}
    return {
        "taskId": task.get("taskId"),
        "description": task.get("description"),
        "className": task.get("className"),
        "company": task.get("company"),
        "status": task.get("status"),
        "dependsOn": task.get("dependsOn") or [],
        "lateSelection": query.get("lateSelection"),
        "ranges": query.get("ranges") or [],
        "readableParameters": task.get("parameters"),
        "packedParametersSupplied": bool(task.get("packedParameters")),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("job", help="path to the batch job file (JSON)")
    parser.add_argument("--expected", help="optional CSV of expected records")
    parser.add_argument("--today", help="use this date as today (YYYY-MM-DD), for repeatable tests")
    args = parser.parse_args()

    today = parse_day(args.today) if args.today else date.today()
    if today is None:
        sys.exit("ERROR: --today must be YYYY-MM-DD")

    job = load_json(args.job)
    tasks = job.get("tasks") or []
    summary = {
        "source": args.job,
        "job": {k: job.get(k) for k in JOB_FIELDS},
        "recurrence": job.get("recurrence"),
        "taskCount": len(tasks),
        "tasks": [summarise_task(t) for t in tasks],
        "flags": analyze(job, today),
    }
    if args.expected:
        summary["expectedRecords"] = compare_expected(job, args.expected)

    json.dump(summary, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
