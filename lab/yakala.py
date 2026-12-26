# -*- coding: utf-8 -*-
"""Capture packets from the local SSH lab only."""

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE = "colonial-lab-pcap"
CONTAINER = "colonial-lab-pcap"


def run(command):
    return subprocess.run(command, cwd=ROOT, capture_output=True, text=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Capture local lab packets.")
    parser.add_argument("--output", required=True)
    parser.add_argument("--islem", choices=("baseline", "replay"), required=True)
    args = parser.parse_args(argv)

    output = Path(args.output)
    if not output.is_absolute():
        output = ROOT / output
    output.parent.mkdir(parents=True, exist_ok=True)

    build = run(["docker", "build", "-t", IMAGE, str(ROOT / "lab" / "pcap")])
    if build.returncode != 0:
        print(build.stderr, file=sys.stderr)
        return 1

    run(["docker", "rm", "-f", CONTAINER])
    start = run([
        "docker", "run", "-d", "--name", CONTAINER,
        "--network", "container:colonial-lab-ssh",
        "--cap-add", "NET_RAW",
        "--cap-add", "NET_ADMIN",
        "-v", f"{output.parent}:/out",
        IMAGE,
        "tcpdump", "-i", "eth0", "-w", f"/out/{output.name}", "port", "22",
    ])
    if start.returncode != 0:
        print(start.stderr, file=sys.stderr)
        return 1

    time.sleep(1)
    if args.islem == "baseline":
        step = run([sys.executable, str(ROOT / "lab" / "giris.py")])
    else:
        step = run([sys.executable, str(ROOT / "lab" / "replay.py")])
    print(step.stdout, end="")
    if step.returncode != 0:
        print(step.stderr, file=sys.stderr)
        run(["docker", "stop", CONTAINER])
        run(["docker", "rm", "-f", CONTAINER])
        return step.returncode

    time.sleep(1)
    run(["docker", "stop", CONTAINER])
    run(["docker", "rm", "-f", CONTAINER])
    if not output.exists() or output.stat().st_size == 0:
        print("pcap empty", file=sys.stderr)
        return 1
    print(f"wrote {output} ({output.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
