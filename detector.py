# -*- coding: utf-8 -*-
"""Read an SSH login log and write JSON alerts."""

import argparse
import json
import re
import sys
from pathlib import Path

from rules import run_rules

LINE = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?)"
    r".*?(?P<result>Failed|Accepted) password for (?:invalid user )?(?P<user>\S+)"
    r" from (?P<source>\d{1,3}(?:\.\d{1,3}){3})"
)


def load_events(path):
    events = []
    skipped = 0
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    for raw in text.splitlines():
        match = LINE.search(raw)
        if not match:
            if raw.strip():
                skipped += 1
            continue
        stamp = match.group("timestamp")
        if not stamp.endswith("Z"):
            stamp += "Z"
        # Drop fractional seconds so the rest of the tool sees one format.
        stamp = stamp.split(".")[0]
        if not stamp.endswith("Z"):
            stamp += "Z"
        events.append(
            {
                "timestamp": stamp,
                "result": match.group("result").lower(),
                "user": match.group("user"),
                "source": match.group("source"),
                "line": raw.strip(),
            }
        )
    return events, skipped


def main(argv=None):
    parser = argparse.ArgumentParser(description="Detect suspicious remote logins in an SSH log.")
    parser.add_argument("--input", required=True, help="Log file to inspect.")
    parser.add_argument("--baseline", required=True, help="Earlier log used as the normal pattern.")
    parser.add_argument("--output", required=True, help="JSON file for the alerts.")
    parser.add_argument("--profile", choices=("v1", "v2"), default="v2")
    args = parser.parse_args(argv)

    try:
        events, skipped = load_events(args.input)
        baseline, _ = load_events(args.baseline)
    except OSError as exc:
        print(f"cannot read log: {exc}", file=sys.stderr)
        return 1

    alerts = run_rules(events, baseline, args.profile)
    payload = {
        "input": str(args.input),
        "profile": args.profile,
        "events": len(events),
        "skipped_lines": skipped,
        "alert_count": len(alerts),
        "alerts": alerts,
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"events {len(events)}  alerts {len(alerts)}  wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
