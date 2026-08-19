"""Shared helpers for the Day 27 network automation lab."""

from __future__ import annotations

import os
from dataclasses import dataclass
from getpass import getpass
from ipaddress import ip_address
from pathlib import Path


@dataclass(frozen=True)
class Credentials:
    username: str
    password: str
    secret: str = ""


def get_credentials(*, require_secret: bool = False) -> Credentials:
    """Read lab credentials without storing them in source or inventory."""
    username = os.getenv("NET_USERNAME") or input("Network username: ").strip()
    password = os.getenv("NET_PASSWORD") or getpass("Network password: ")
    secret = os.getenv("NET_ENABLE_SECRET", "")
    if require_secret and not secret:
        secret = getpass("Enable secret: ")

    if not username or not password:
        raise ValueError("username and password must not be empty")
    return Credentials(username=username, password=password, secret=secret)


def load_hosts(path: Path) -> list[str]:
    """Load unique IP addresses from a newline-delimited lab inventory."""
    hosts: list[str] = []
    seen: set[str] = set()

    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        value = raw_line.partition("#")[0].strip()
        if not value:
            continue
        try:
            host = str(ip_address(value))
        except ValueError as error:
            raise ValueError(f"{path}:{line_number}: invalid IP address: {value}") from error
        if host not in seen:
            seen.add(host)
            hosts.append(host)

    if not hosts:
        raise ValueError(f"inventory contains no hosts: {path}")
    return hosts


def netmiko_device(host: str, credentials: Credentials) -> dict[str, object]:
    """Build a strict-host-key Netmiko device definition for Cisco IOS."""
    return {
        "device_type": "cisco_ios",
        "host": host,
        "username": credentials.username,
        "password": credentials.password,
        "secret": credentials.secret,
        "ssh_strict": True,
        "system_host_keys": True,
        "conn_timeout": 10,
        "auth_timeout": 10,
        "banner_timeout": 15,
    }
