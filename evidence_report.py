"""Offline summary of operator-exported HTTP status telemetry (JSON Lines).
No network access, target probing, response bodies, or credentials.
"""
import argparse
from collections import Counter
import json
import sys

MAX_LINE = 65536

def summarize(stream):
    counts = Counter()
    invalid = 0
    while True:
        line = stream.readline(MAX_LINE + 1)
        if not line:
            break
        if len(line) > MAX_LINE:
            while line and not line.endswith(b"\n"):
                line = stream.readline(MAX_LINE + 1)
            invalid += 1
            continue
        try:
            obj = json.loads(line)
            status = obj.get("status") if isinstance(obj, dict) else None
            if type(status) is not int or not 100 <= status <= 599:
                raise ValueError("invalid status")
            counts[status] += 1
        except (ValueError, UnicodeError, RecursionError):
            invalid += 1
    return {
        "source": "operator_imported_unverified",
        "valid_records": sum(counts.values()),
        "invalid_records": invalid,
        "http_status_counts": dict(sorted(counts.items())),
        "server_error_count": sum(n for s, n in counts.items() if s >= 500),
        "limitations": "Status codes alone cannot establish a vulnerability or identify a security product."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Local JSONL export; each record contains integer status")
    args = parser.parse_args()
    try:
        with open(args.input, "rb") as stream:
            report = summarize(stream)
    except OSError as exc:
        parser.exit(2, f"Cannot read input: {exc}\n")
    print(json.dumps(report, indent=2))
    return int(report["invalid_records"] > 0)

if __name__ == "__main__":
    sys.exit(main())
