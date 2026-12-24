import csv
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_csv import analyze, parse_number


class AnalyzeCsvTests(unittest.TestCase):
    def write_csv(self, directory: str, rows: list[list[str]]) -> Path:
        path = Path(directory) / "fixture.csv"
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerows(rows)
        return path

    def test_numeric_profile_missing_duplicates_and_outliers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_csv(directory, [
                ["month", "revenue", "region"],
                ["Jan", "100", "north"],
                ["Feb", "110", "north"],
                ["Mar", "105", "south"],
                ["Apr", "115", "south"],
                ["May", "1000", "south"],
                ["Jun", "", "west"],
                ["Jun", "", "west"],
            ])
            report = analyze(path, "Why did revenue spike?")
            self.assertEqual(report["dataset"]["rows"], 7)
            self.assertEqual(report["dataset"]["duplicate_rows"], 1)
            revenue = next(item for item in report["column_profiles"] if item["column"] == "revenue")
            self.assertEqual(revenue["detected_type"], "numeric")
            self.assertEqual(revenue["missing"], 2)
            self.assertTrue(any(item["column"] == "revenue" for item in report["anomaly_signals"]))
            self.assertIn("does not assign a probability", report["evidence_note"])

    def test_group_analysis_aggregates_metric_by_category(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_csv(directory, [
                ["region", "revenue"],
                ["north", "100"],
                ["north", "150"],
                ["south", "80"],
                ["south", "120"],
                ["west", ""],
            ])
            report = analyze(path, "Compare revenue by region", "region", "revenue")
            groups = {item["group"]: item for item in report["group_analysis"]["groups"]}
            self.assertEqual(groups["north"]["row_count"], 2)
            self.assertEqual(groups["north"]["sum"], 250)
            self.assertEqual(groups["south"]["mean"], 100)
            self.assertEqual(groups["west"]["metric_count"], 0)

    def test_group_analysis_requires_both_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_csv(directory, [["region", "revenue"], ["north", "100"]])
            with self.assertRaisesRegex(ValueError, "must be supplied together"):
                analyze(path, group_by="region")

    def test_numeric_parser_handles_commas_currency_and_parentheses(self):
        self.assertEqual(parse_number("$1,250.50"), 1250.5)
        self.assertEqual(parse_number("(₹2,000)"), -2000)
        self.assertIsNone(parse_number("not available"))

    def test_rejects_duplicate_headers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_csv(directory, [["amount", "amount"], ["1", "2"]])
            with self.assertRaisesRegex(ValueError, "duplicate column"):
                analyze(path)

    def test_rejects_empty_dataset(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_csv(directory, [["amount"]])
            with self.assertRaisesRegex(ValueError, "no data rows"):
                analyze(path)


if __name__ == "__main__":
    unittest.main()
