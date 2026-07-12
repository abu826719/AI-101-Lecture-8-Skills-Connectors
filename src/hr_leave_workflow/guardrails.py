from __future__ import annotations

from datetime import datetime
from typing import Any


class ValidationError(ValueError):
    pass


REQUIRED_FIELDS = {
    "employee_id",
    "employee_name",
    "department",
    "leave_type",
    "from_date",
    "to_date",
    "days",
    "status",
    "annual_leave_balance",
}


def parse_date(value: str) -> datetime:
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValidationError(f"Invalid date: {value}")


def validate_record(record: dict[str, Any]) -> list[str]:
    issues: list[str] = []
    missing = sorted(field for field in REQUIRED_FIELDS if field not in record or str(record.get(field, "")).strip() == "")
    if missing:
        issues.append(f"Missing fields: {', '.join(missing)}")

    try:
        days = float(record.get("days", 0))
        if days <= 0:
            issues.append("Leave days must be greater than zero.")
    except (TypeError, ValueError):
        issues.append("Leave days must be numeric.")

    try:
        balance = float(record.get("annual_leave_balance", 0))
        if balance < 0:
            issues.append("Annual leave balance cannot be negative.")
    except (TypeError, ValueError):
        issues.append("Annual leave balance must be numeric.")

    if record.get("from_date") and record.get("to_date"):
        try:
            if parse_date(str(record["from_date"])) > parse_date(str(record["to_date"])):
                issues.append("From date cannot be after to date.")
        except ValidationError as exc:
            issues.append(str(exc))

    return issues

