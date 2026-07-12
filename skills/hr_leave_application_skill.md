# HR Leave Application Skill

## Purpose

This skill helps the HR department process monthly and annual leave records in a controlled, repeatable way. It can read leave data, check leave type and date ranges, identify exceptions, and prepare a clear leave-processing summary for HR review.

## User input

The user provides leave records from an HR system, ERP export, spreadsheet, CSV, JSON file, or read-only API connector.

Expected fields:

- employee_id
- employee_name
- department
- leave_type
- from_date
- to_date
- days
- status
- annual_leave_balance

## Output

The skill produces:

- A monthly leave summary.
- Annual leave balance warnings.
- Records ready for HR review.
- Exception list for missing data, invalid days, or balance problems.
- A final recommendation: approve for posting, review manually, or reject.

## Rules

- Annual leave should not exceed the available annual leave balance.
- Monthly leave should be grouped by employee and leave type.
- Missing employee ID, leave type, date, or day count must be flagged.
- Negative or zero days must be flagged.
- Records already marked posted should not be posted again.
- Final posting should remain approval-gated.

## Safety

- Read-only connector should never write to the source HR system.
- Use environment variables for API tokens.
- Do not commit real credentials.
- Run dry checks before any live HR posting.
- Keep audit logs of processed rows and exceptions.

## Example prompt

Use the HR Leave Application Skill on this month's leave records. Summarize annual and monthly leaves, flag employees who exceed balance, skip already posted records, and prepare a final HR review report.

