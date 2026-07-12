from __future__ import annotations

import argparse
import sys

from .connector import ConnectorError
from .guardrails import ValidationError
from .workflow import run_from_api, run_from_csv


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run HR leave application skill workflow.")
    parser.add_argument("--csv", help="Read leave records from a CSV export.")
    parser.add_argument("--api", action="store_true", help="Read leave records from HR_LEAVE_API_URL.")
    args = parser.parse_args(argv)

    try:
        if args.csv:
            print(run_from_csv(args.csv))
            return 0
        if args.api:
            print(run_from_api())
            return 0
        parser.error("Use --csv path or --api.")
    except (ConnectorError, ValidationError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

