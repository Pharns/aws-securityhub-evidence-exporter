#!/usr/bin/env python3
"""Read-only Security Hub exporter (synthetic sample for portfolio)."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--region", default="us-east-1")
    parser.add_argument("--out", default="examples/findings.csv")
    args = parser.parse_args()

    rows = [
        ["FINDING_ID", "SEVERITY", "TITLE"],
        ["SH-001", "LOW", "Public S3 bucket detected"],
        ["SH-002", "MEDIUM", "IAM user without MFA"],
    ]

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
