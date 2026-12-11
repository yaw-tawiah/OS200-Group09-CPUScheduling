# Shared module: input loading
import csv
import json


def load_processes(path):
    """Read a CSV or JSON file into a list of process dicts."""
    if path.endswith(".json"):
        with open(path) as f:
            rows = json.load(f)
    else:
        with open(path, newline="") as f:
            rows = list(csv.DictReader(f))
    return [
        {
            "pid": r["pid"],
            "arrival": int(r["arrival"]),
            "burst": int(r["burst"]),
            "priority": int(r.get("priority", 0)),
        }
        for r in rows
    ]