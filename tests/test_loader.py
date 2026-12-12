import json
import tempfile
import unittest

from pathlib import Path

from src.loader import load_processes


class TestLoader(unittest.TestCase):

    def test_load_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.csv"

            path.write_text(
                "pid,arrival,burst,priority\n"
                "P1,0,5,2\n"
                "P2,1,3,1\n"
            )

            result = load_processes(path)

            self.assertEqual(len(result), 2)
            self.assertEqual(result[0]["pid"], "P1")
            self.assertEqual(result[1]["burst"], 3)

    def test_load_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.json"

            data = [
                {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2}
            ]

            path.write_text(json.dumps(data))

            result = load_processes(path)

            self.assertEqual(result[0]["pid"], "P1")
            self.assertEqual(result[0]["priority"], 2)

    def test_default_priority(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.csv"

            path.write_text(
                "pid,arrival,burst\n"
                "P1,0,5\n"
            )

            result = load_processes(path)

            self.assertEqual(result[0]["priority"], 0)

    def test_missing_csv_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.csv"

            path.write_text("pid,arrival\nP1,0\n")

            with self.assertRaises(ValueError):
                load_processes(path)

    def test_invalid_numeric_value(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.csv"

            path.write_text(
                "pid,arrival,burst\n"
                "P1,zero,5\n"
            )

            with self.assertRaises(ValueError):
                load_processes(path)

    def test_invalid_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.json"

            path.write_text("{invalid json}")

            with self.assertRaises(ValueError):
                load_processes(path)

    def test_unsupported_file_format(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.txt"

            path.write_text("Some data")

            with self.assertRaises(ValueError):
                load_processes(path)

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "processes.csv"

            path.write_text("pid,arrival,burst\n")

            with self.assertRaises(ValueError):
                load_processes(path)


if __name__ == "__main__":
    unittest.main()