# -*- coding: utf-8 -*-
"""One correct login against the local lab. Used for the baseline."""

import sys

import paramiko

HOST = "127.0.0.1"
PORT = 22022
USER = "labuser"
PASSWORD = "LabOnly-2026"


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(
            hostname=HOST,
            port=PORT,
            username=USER,
            password=PASSWORD,
            allow_agent=False,
            look_for_keys=False,
            timeout=5,
            auth_timeout=5,
            banner_timeout=5,
        )
        print("baseline login ok")
        return 0
    except Exception as exc:
        print(f"baseline login failed: {exc}", file=sys.stderr)
        return 1
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
