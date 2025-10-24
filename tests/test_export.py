"""Test cases for export utilities."""
import unittest
import tempfile
import os
import json
import csv
from agent.export import ReportExporter


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.test_name = "John Smith"
        self.test_info = {
            "social": ["https://twitter.com/jsmith", "https://facebook.com/jsmith"],
            "courts": ["Lawsuit A", "Lawsuit B"],
            "property": ["123 Main St"],
            "employer": [],
            "spouse": ["Jane Smith"],
        }

    def test_export_json(self):
        filepath = os.path.join(self.tmpdir, "test.json")
        ReportExporter.to_json(self.test_name, self.test_info, filepath)
        self.assertTrue(os.path.exists(filepath))
        
        with open(filepath, "r") as f:
            data = json.load(f)
        self.assertEqual(data["subject"], self.test_name)
        self.assertIn("categories", data)

    def test_export_csv(self):
        filepath = os.path.join(self.tmpdir, "test.csv")
        ReportExporter.to_csv(self.test_name, self.test_info, filepath)
        self.assertTrue(os.path.exists(filepath))
        
        with open(filepath, "r") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        self.assertGreater(len(rows), 0)
        self.assertEqual(rows[0]["subject"], self.test_name)

    def test_export_html(self):
        filepath = os.path.join(self.tmpdir, "test.html")
        ReportExporter.to_html(self.test_name, self.test_info, filepath)
        self.assertTrue(os.path.exists(filepath))
        
        with open(filepath, "r") as f:
            content = f.read()
        self.assertIn(self.test_name, content)
        self.assertIn("<!DOCTYPE html>", content)


if __name__ == "__main__":
    unittest.main()
