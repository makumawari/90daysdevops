#!/usr/bin/env python3
"""Back up running configurations from a newline-delimited lab inventory."""

from __future__ import annotations

import argparse
import os
from datetime import UTC, datetime
from pathlib import Path

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

from _common import get_credentials, load_hosts, netmiko_device


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser.parse_args()


def atomic_private_write(target: Path, content: str) -> None:
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.chmod(0o600)
    os.replace(temporary, target)


def main() -> int:
    args = parse_args()
    credentials = get_credentials(require_secret=True)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.output_dir.chmod(0o700)
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    failures = 0

    for host in load_hosts(args.inventory):
        try:
            with ConnectHandler(**netmiko_device(host, credentials)) as connection:
                connection.enable()
                configuration = connection.send_command("show running-config", read_timeout=60)
            target = args.output_dir / f"{host}_{timestamp}.cfg"
            atomic_private_write(target, configuration + "\n")
            print(f"Backed up {host} to {target}")
        except (NetmikoAuthenticationException, NetmikoTimeoutException, OSError) as error:
            failures += 1
            print(f"ERROR {host}: {error}")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
