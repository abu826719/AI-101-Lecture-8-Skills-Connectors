from __future__ import annotations

from pathlib import Path

from .connector import LeaveDataConnector
from .skill import HRLeaveApplicationSkill


def run_from_csv(path: str | Path) -> str:
    records = LeaveDataConnector().fetch_from_csv(path)
    return HRLeaveApplicationSkill().run(records)


def run_from_api() -> str:
    records = LeaveDataConnector().fetch_from_api()
    return HRLeaveApplicationSkill().run(records)

