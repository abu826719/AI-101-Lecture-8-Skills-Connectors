# Lecture 8 - Skills & Connectors: HR Leave Skill Workflow

## Project summary

This project demonstrates a reusable HR leave skill, a read-only leave-data connector, and a workflow that combines both.

It is based on my HR department leave automation work for monthly and annual leaves.

## Task 1 - Build a Skill

Skill file:

`skills/hr_leave_application_skill.md`

Python implementation:

`src/hr_leave_workflow/skill.py`

The skill accepts leave records and produces an HR review report with:

- Monthly/annual leave totals.
- Already-posted duplicate warnings.
- Missing field warnings.
- Annual leave balance warnings.
- Final recommendation for HR review.

## Task 2 - Build a Read-Only Connector

Connector file:

`src/hr_leave_workflow/connector.py`

The connector can read leave records from:

- A CSV export.
- A read-only HR leave API using `HR_LEAVE_API_URL`.

It performs no writes. API tokens are read from environment variables only.

## Task 3 - Combine Skill + Connector

Workflow file:

`src/hr_leave_workflow/workflow.py`

The workflow:

1. Reads leave records using the connector.
2. Validates records with guardrails.
3. Processes them with the HR leave skill.
4. Produces a Markdown HR report.

## Task 4 - Reusability / Packaging

The project is modular:

- `skills/` contains the reusable skill instruction file.
- `connector.py` handles read-only data fetching.
- `skill.py` handles HR leave processing.
- `guardrails.py` handles validation.
- `workflow.py` combines the connector and skill.
- `cli.py` makes it runnable.
- `examples/` contains sample input/output.
- `tests/` contains unit tests.

## Task 5 - Safety / Guardrails

Safety controls:

- `.env` is ignored by Git.
- `.env.example` documents variables without secrets.
- Read-only connector only fetches/reads data.
- Already-posted records are skipped.
- Missing fields are flagged.
- Invalid leave days are flagged.
- Annual balance overuse is flagged.
- Final posting remains HR approval-gated.

## How to run

From this folder:

```powershell
$env:PYTHONPATH="src"
python -m hr_leave_workflow.cli --csv examples/sample_leave_records.csv
```

## How to test

```powershell
$env:PYTHONPATH="src"
python -m unittest discover -s tests
```

## Final result

This project is ready to upload as a single GitHub repository for Lecture 8. It demonstrates a practical HR skill, read-only connector, combined workflow, reusable structure, and safety notes.

