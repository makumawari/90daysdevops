#!/usr/bin/env python3
"""Display trunk state on every switch in the lab inventory."""

from __future__ import annotations

import argparse
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

from _common import get_credentials, load_hosts, netmiko_device


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", type=Path, required=True)
    args = parser.parse_args()

    credentials = get_credentials()
    failures = 0
    for host in load_hosts(args.inventory):
        try:
            with ConnectHandler(**netmiko_device(host, credentials)) as connection:
                print(f"\n## {host}")
                print(connection.send_command("show interfaces trunk", read_timeout=30))
        except (NetmikoAuthenticationException, NetmikoTimeoutException, OSError) as error:
            failures += 1
            print(f"ERROR {host}: {error}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
