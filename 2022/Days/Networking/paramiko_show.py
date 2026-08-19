#!/usr/bin/env python3
"""Minimal Paramiko example with strict SSH host-key verification."""

from __future__ import annotations

import argparse
import os
from getpass import getpass
from ipaddress import ip_address

import paramiko


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--command", default="show ip interface brief")
    args = parser.parse_args()

    username = os.getenv("NET_USERNAME") or input("Network username: ").strip()
    password = os.getenv("NET_PASSWORD") or getpass("Network password: ")

    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.RejectPolicy())
    try:
        client.connect(
            hostname=str(ip_address(args.host)),
            username=username,
            password=password,
            look_for_keys=True,
            allow_agent=True,
            timeout=10,
            auth_timeout=10,
            banner_timeout=15,
        )
        _, stdout, stderr = client.exec_command(args.command, timeout=30)
        output = stdout.read().decode("utf-8", errors="replace")
        error_output = stderr.read().decode("utf-8", errors="replace")
        if error_output:
            print(error_output)
            return 1
        print(output)
        return 0
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
