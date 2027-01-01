"""Keys live in the operating system's password store (Windows Credential Manager).

There is no command that prints a key. Other scripts import get().
"""
import argparse
import getpass
import json
import pathlib
import sys

import keyring

SERVICE = "hive-agents"
KEYS = json.loads(pathlib.Path(__file__).with_name("keys.json").read_text(encoding="utf-8"))
# Created by scripts, not typed by the user.
INTERNAL = {"LANGFLOW_SECRET_KEY", "LANGFLOW_SUPERUSER_PASSWORD"}


def _check(name):
    if name not in KEYS and name not in INTERNAL:
        raise ValueError(f"Unknown key name: {name}")


def get(name):
    _check(name)
    return keyring.get_password(SERVICE, name)


def put(name, value):
    _check(name)
    value = (value or "").strip()
    if not value:
        raise ValueError(f"{name} is empty")
    if len(value) > 1000 or any(c.isspace() for c in value):
        raise ValueError(f"{name} does not look like a key")
    keyring.set_password(SERVICE, name, value)


def remove(name):
    _check(name)
    try:
        keyring.delete_password(SERVICE, name)
        return True
    except keyring.errors.PasswordDeleteError:
        return False


def status():
    return {name: bool(get(name)) for name in KEYS}


def main(argv=None):
    p = argparse.ArgumentParser(description="Hive key store. Values are never shown.")
    p.add_argument("command", choices=["status", "set", "remove"])
    p.add_argument("name", nargs="?")
    a = p.parse_args(argv)
    if a.command == "status":
        for name, ok in status().items():
            print(f"{'saved  ' if ok else 'missing'}  {name:20} {KEYS[name]}")
        return 0
    if not a.name:
        p.error("give a key name")
    try:
        if a.command == "set":
            put(a.name, getpass.getpass(f"{a.name} (hidden): "))
            print("Saved.")
        else:
            print("Removed." if remove(a.name) else "It was not saved.")
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
