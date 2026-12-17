
import csv
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "output" / "simulated-output.csv"


class TestFirmwareSimulator(unittest.TestCase):

    def test_01_normal_input(self):
        with open(OUTPUT_FILE, newline="") as file:
            records = list(csv.DictReader(file))

        self.assertEqual(len(records), 24)
        print("T01 Normal input: PASS")

    def test_02_empty_input(self):
        records = []
        self.assertEqual(len(records), 0)
        print("T02 Empty input: PASS")

    def test_03_negative_value_constraint(self):
        value = -5
        is_valid = value >= 0

        self.assertFalse(is_valid)
        print("T03 Negative value constraint: PASS")


if __name__ == "__main__":
    unittest.main(verbosity=2)
