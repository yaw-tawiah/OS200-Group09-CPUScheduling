import csv
import json
from pathlib import Path


def load_processes(path):
    """
    Load process data from a CSV or JSON file.

    Required fields:
        pid, arrival, burst

    Optional field:
        priority (defaults to 0)
    """

    path = Path(path)
    extension = path.suffix.lower()

    if extension not in (".csv", ".json"):
        raise ValueError("Only CSV and JSON files are supported.")

    try:
        with path.open("r", encoding="utf-8-sig", newline="") as file:

            if extension == ".json":
                rows = json.load(file)

                if not isinstance(rows, list):
                    raise ValueError("JSON data must contain a list of processes.")

            else:
                reader = csv.DictReader(file)

                required = {"pid", "arrival", "burst"}

                if not reader.fieldnames or not required.issubset(reader.fieldnames):
                    raise ValueError(
                        "CSV must contain pid, arrival, and burst columns."
                    )

                rows = list(reader)

    except json.JSONDecodeError as error:
        raise ValueError("Invalid JSON file.") from error

    if not rows:
        raise ValueError("The input file contains no processes.")

    processes = []

    for index, row in enumerate(rows, start=1):

        if not isinstance(row, dict):
            raise ValueError(f"Process at row {index} must be an object.")

        if not all(key in row for key in ("pid", "arrival", "burst")):
            raise ValueError(f"Process at row {index} is missing required fields.")

        pid = row["pid"]

        if not isinstance(pid, str) or not pid.strip():
            raise ValueError(f"Invalid process ID at row {index}.")

        try:
            arrival = int(row["arrival"])
            burst = int(row["burst"])
            priority = int(row.get("priority") or 0)
        except (ValueError, TypeError):
            raise ValueError(
                f"Invalid numeric value at row {index}."
            )

        if arrival < 0 or burst <= 0:
            raise ValueError(
                f"Invalid arrival or burst value at row {index}."
            )

        processes.append({
            "pid": pid.strip(),
            "arrival": arrival,
            "burst": burst,
            "priority": priority
        })

    return processes