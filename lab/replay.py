# -*- coding: utf-8 -*-
"""Replay a short login sequence against the local lab only."""

import argparse
import sys
import time

import paramiko

ALLOWED = {"127.0.0.1", "localhost"}


def try_login(host, port, username, password):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(
            hostname=host,
            port=port,
            username=username,
            password=password,
            allow_agent=False,
            look_for_keys=False,
            timeout=5,
            auth_timeout=5,
            banner_timeout=5,
        )
        return True
    except paramiko.AuthenticationException:
        return False
    finally:
        client.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Replay logins against the local lab.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=22022)
    parser.add_argument("--user", default="labuser")
    parser.add_argument("--password", default="LabOnly-2026")
    args = parser.parse_args(argv)

    if args.host not in ALLOWED:
        print("refused: replay only talks to 127.0.0.1", file=sys.stderr)
        return 2

    for index in range(5):
        ok = try_login(args.host, args.port, args.user, f"wrong-{index}")
        print(f"attempt {index + 1}: {'accepted' if ok else 'failed'}")
        time.sleep(0.3)
    ok = try_login(args.host, args.port, args.user, args.password)
    print(f"final: {'accepted' if ok else 'failed'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
