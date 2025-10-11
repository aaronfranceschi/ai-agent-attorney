"""Integration tests for the agent workflow."""
import unittest
import os
import tempfile
import json
from agent.case import Case


class CaseTests(unittest.TestCase):
    def test_case_creation_and_serialization(self):
        case = Case(
            "CASE456",
            "John Smith",
            plaintiff_name="My Client LLC",
            description="Judgment enforcement case"
        )
        
        self.assertEqual(case.case_id, "CASE456")
        self.assertEqual(case.defendant_name, "John Smith")
        
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "case.json")
            case.save(filepath)
            
            loaded = Case.load(filepath)
            self.assertEqual(loaded.case_id, case.case_id)
            self.assertEqual(loaded.defendant_name, case.defendant_name)
            self.assertEqual(loaded.plaintiff_name, case.plaintiff_name)


if __name__ == "__main__":
    unittest.main()
