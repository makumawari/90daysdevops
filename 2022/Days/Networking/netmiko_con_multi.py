#!/usr/bin/env python3
"""Run a read-only command against every lab device."""

from __future__ import annotations

import argparse
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

from _common import get_credentials, load_hosts, netmiko_device


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--command", default="show ip interface brief")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    credentials = get_credentials()
    failures = 0

    for host in load_hosts(args.inventory):
        try:
            with ConnectHandler(**netmiko_device(host, credentials)) as connection:
                print(f"\n## {host} ({connection.find_prompt()})")
                print(connection.send_command(args.command, read_timeout=30))
        except (NetmikoAuthenticationException, NetmikoTimeoutException, OSError) as error:
            failures += 1
            print(f"ERROR {host}: {error}")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
