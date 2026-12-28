import csv
import unittest
from pathlib import Path
from analyse import summarise


class BenchLogTests(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name("synthetic.csv").open(newline="") as src:
            self.rows = list(csv.DictReader(src))
        self.key = ("R0", "dry-100g-spread")

    def test_medians_exclude_jam_and_unbalanced_row(self):
        result = summarise(self.rows, 1)[self.key]
        self.assertEqual(result, dict(attempts=4, jams=1, aborts=0, review=["DEMO-4"],
                                      eligible=2, collection=70, seconds=14))

    def test_downstream_is_not_collected(self):
        row = dict(self.rows[0], collected_g=0, remaining_g=0, escaped_g=100)
        self.assertEqual(summarise([row], 0)[self.key]["collection"], 0)

    def test_no_eligible_pass(self):
        result = summarise(self.rows[2:], 1)[self.key]
        self.assertIsNone(result["collection"])
        self.assertIsNone(result["seconds"])

    def test_reject_bad_values_and_repeated_id(self):
        for field, value in [("input_g", 0), ("elapsed_s", "nan"), ("escaped_g", -1)]:
            with self.assertRaises(ValueError):
                summarise([dict(self.rows[0], **{field: value})], 1)
        with self.assertRaises(ValueError):
            summarise(self.rows * 2, 1)

    def test_separate_revisions_and_tolerance_boundary(self):
        self.rows[-1]["revision"] = "R1"
        report = summarise(self.rows, 5)
        self.assertEqual(report["R1", self.key[1]]["collection"], 85)
        self.assertEqual(report[self.key]["attempts"], 3)
