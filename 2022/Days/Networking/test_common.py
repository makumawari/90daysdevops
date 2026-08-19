from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from _common import Credentials, load_hosts, netmiko_device


class LoadHostsTests(unittest.TestCase):
    def test_loads_unique_addresses_and_comments(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "inventory.txt"
            inventory.write_text(
                "192.0.2.1\n192.0.2.1 # duplicate\n2001:db8::1\n",
                encoding="utf-8",
            )

            self.assertEqual(load_hosts(inventory), ["192.0.2.1", "2001:db8::1"])

    def test_rejects_invalid_address(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "inventory.txt"
            inventory.write_text("not-an-address\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "invalid IP address"):
                load_hosts(inventory)


class DeviceDefinitionTests(unittest.TestCase):
    def test_enables_strict_host_key_checking(self) -> None:
        device = netmiko_device("192.0.2.1", Credentials("automation", "test-only"))

        self.assertIs(device["ssh_strict"], True)
        self.assertIs(device["system_host_keys"], True)


if __name__ == "__main__":
    unittest.main()
