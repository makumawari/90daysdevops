#!/usr/bin/env python3
"""Render a candidate trunk change and apply it only with --apply."""

from __future__ import annotations

import argparse
from ipaddress import ip_address

from netmiko import ConnectHandler

from _common import get_credentials, netmiko_device

COMMANDS = (
    "interface range GigabitEthernet0/1 - 2",
    "switchport mode trunk",
    "switchport trunk allowed vlan 1,2",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True, help="lab switch management IP")
    parser.add_argument("--apply", action="store_true", help="apply the candidate change")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    host = str(ip_address(args.host))

    print(f"Target: {host}")
    print("Candidate configuration:")
    for command in COMMANDS:
        print(f"  {command}")

    if not args.apply:
        print("Dry-run only. Add --apply after reviewing the target and commands.")
        return 0

    credentials = get_credentials(require_secret=True)
    with ConnectHandler(**netmiko_device(host, credentials)) as connection:
        connection.enable()
        output = connection.send_config_set(
            COMMANDS,
            error_pattern=r"% Invalid|% Incomplete|% Ambiguous",
        )
        print(output)
        print("Post-check:")
        print(connection.send_command("show interfaces trunk", read_timeout=30))

    print("Change sent. Validate service intent and save configuration per platform policy.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
