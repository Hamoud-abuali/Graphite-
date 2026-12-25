#!/usr/bin/env python3

import json
import sys
from pathlib import Path

if len(sys.argv) != 2:
    print("Usage: python3 fix_graphite_json.py <json-file>")
    sys.exit(1)

path = Path(sys.argv[1])

try:
    data = json.loads(path.read_text())
    links = data["links"]

    if not isinstance(links, list):
        raise ValueError("links must be a list")

    changes = 0

    for link in links:
        if "endpoints" in link:
            endpoints = link["endpoints"]

            if not isinstance(endpoints, dict):
                raise ValueError("Invalid endpoints structure")

            if "a" not in endpoints or "z" not in endpoints:
                raise ValueError("Missing link endpoints")

            if "a" in link or "z" in link:
                raise ValueError("Conflicting endpoint fields")

            link["a"] = endpoints["a"]
            link["z"] = endpoints["z"]
            del link["endpoints"]
            changes += 1

    if changes:
        path.write_text(json.dumps(data, indent=2) + "\n")

    print(f"SUCCESS: {changes} link(s) normalized")
    print(f"File: {path}")

except (OSError, ValueError, KeyError, TypeError) as error:
    print(f"ERROR: {error}")
    sys.exit(1)
