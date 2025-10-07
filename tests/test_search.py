import unittest
import os
import tempfile
from agent import search, report, cli


class SearchTests(unittest.TestCase):
    def test_gather_person_info_structure(self):
        info = search.gather_person_info("John Doe")
        self.assertIsInstance(info, dict)
        self.assertIn("social", info)
        self.assertIn("courts", info)
        self.assertIn("property", info)
        self.assertIn("employer", info)
        self.assertIn("spouse", info)


class ReportTests(unittest.TestCase):
    def test_format_report_empty(self):
        info = {"social": [], "courts": [], "property": [], "employer": [], "spouse": []}
        text = report.format_report("Jane Doe", info)
        self.assertIn("Report for Jane Doe", text)
        self.assertIn("Social:", text)
        self.assertIn("(no results)", text)


    def test_cli_runs(self):
        # ensure CLI runs without error using temporary directory
        tmp = tempfile.mkdtemp()
        import sys
        sys_argv_backup = sys.argv
        try:
            sys.argv = ["agent"] + ["--name", "Test User", "--case", "123", "--output", tmp]
            cli.main()
        finally:
            sys.argv = sys_argv_backup


if __name__ == "__main__":
    unittest.main()
