"""Validation and verification utilities."""
from typing import Dict, List, Optional


class ReportValidator:
    """Validate quality and completeness of reports."""

    @staticmethod
    def validate_info_structure(info: Dict[str, List[str]]) -> bool:
        """Check if info has expected structure."""
        expected_keys = {"social", "courts", "property", "employer", "spouse"}
        return set(info.keys()) == expected_keys

    @staticmethod
    def get_validation_errors(info: Dict[str, List[str]]) -> List[str]:
        """Return list of validation issues."""
        errors = []
        
        if not ReportValidator.validate_info_structure(info):
            errors.append("Missing required data categories")
        
        total_results = sum(len(v) for v in info.values())
        if total_results == 0:
            errors.append("No results found in any category")
        
        return errors

    @staticmethod
    def is_valid_report(info: Dict[str, List[str]]) -> bool:
        """Quick validation check."""
        return len(ReportValidator.get_validation_errors(info)) == 0
