#!/usr/bin/env bash
set -Eeuo pipefail

usage() {
  printf 'Usage: %s <username>\n' "$0" >&2
}

if (( $# != 1 )); then
  usage
  exit 2
fi

readonly username=$1

if [[ ! "$username" =~ ^[a-z_][a-z0-9_-]*$ ]]; then
  printf 'Invalid username: %s\n' "$username" >&2
  exit 2
fi

if getent passwd "$username" >/dev/null; then
  printf 'User already exists: %s\n' "$username" >&2
  exit 1
fi

# adduser asks for the password interactively, so it is not exposed in shell
# history or the process list. Account deletion is intentionally a separate,
# explicit administrative operation.
sudo adduser "$username"
printf 'User created successfully: %s\n' "$username"
