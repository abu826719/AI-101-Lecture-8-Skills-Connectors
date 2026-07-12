from __future__ import annotations

import csv
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


class ConnectorError(RuntimeError):
    pass


class LeaveDataConnector:
    """Read-only connector for HR leave records."""

    def __init__(self, api_url: str | None = None, token: str | None = None, timeout_seconds: int = 15):
        self.api_url = api_url or os.getenv("HR_LEAVE_API_URL") or None
        self.token = token or os.getenv("HR_LEAVE_API_TOKEN") or None
        self.timeout_seconds = timeout_seconds

    def fetch_from_api(self) -> list[dict[str, Any]]:
        if not self.api_url:
            raise ConnectorError("HR_LEAVE_API_URL is not configured.")

        request = urllib.request.Request(self.api_url, method="GET")
        request.add_header("Accept", "application/json")
        request.add_header("User-Agent", "panaversity-hr-leave-workflow")
        if self.token:
            request.add_header("Authorization", f"Bearer {self.token}")

        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                payload = response.read().decode("utf-8")
        except urllib.error.URLError as exc:
            raise ConnectorError(f"Could not read HR leave API: {exc.reason}") from exc

        data = json.loads(payload)
        if isinstance(data, dict) and "records" in data:
            data = data["records"]
        if not isinstance(data, list):
            raise ConnectorError("HR leave API must return a list or {'records': [...]} JSON object.")
        return [dict(item) for item in data]

    def fetch_from_csv(self, path: str | Path) -> list[dict[str, Any]]:
        with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
            return [dict(row) for row in csv.DictReader(f)]

