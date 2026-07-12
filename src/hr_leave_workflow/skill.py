from __future__ import annotations

from collections import defaultdict
from typing import Any

from .guardrails import validate_record


class HRLeaveApplicationSkill:
    """Process monthly and annual leave records into an HR review report."""

    def run(self, records: list[dict[str, Any]]) -> str:
        totals: dict[str, float] = defaultdict(float)
        annual_usage: dict[str, float] = defaultdict(float)
        exceptions: list[str] = []
        processable = 0

        for index, record in enumerate(records, start=1):
            issues = validate_record(record)
            employee = record.get("employee_name") or f"row {index}"
            leave_type = str(record.get("leave_type", "")).strip().lower()
            status = str(record.get("status", "")).strip().lower()

            if status == "posted":
                exceptions.append(f"Row {index} - {employee}: already posted, skip duplicate posting.")
                continue

            if issues:
                exceptions.extend(f"Row {index} - {employee}: {issue}" for issue in issues)
                continue

            days = float(record["days"])
            processable += 1
            totals[f"{record['department']} / {record['leave_type']}"] += days
            if "annual" in leave_type:
                annual_usage[str(record["employee_id"])] += days
                balance = float(record["annual_leave_balance"])
                if annual_usage[str(record["employee_id"])] > balance:
                    exceptions.append(
                        f"Row {index} - {employee}: annual leave usage exceeds available balance."
                    )

        lines = [
            "# HR Leave Application Skill Report",
            "",
            "## Summary",
            "",
            f"- Total records received: {len(records)}",
            f"- Processable records: {processable}",
            f"- Exceptions requiring HR review: {len(exceptions)}",
            "",
            "## Leave totals by department/type",
            "",
        ]

        if totals:
            for key, value in sorted(totals.items()):
                lines.append(f"- {key}: {value:g} day(s)")
        else:
            lines.append("- No processable leave totals.")

        lines.extend(["", "## Exceptions", ""])
        if exceptions:
            lines.extend(f"- {item}" for item in exceptions)
        else:
            lines.append("- No exceptions found.")

        recommendation = "Approve for posting after HR review." if processable and not exceptions else "Review exceptions before posting."
        lines.extend(["", "## Recommendation", "", f"- {recommendation}"])
        return "\n".join(lines) + "\n"

