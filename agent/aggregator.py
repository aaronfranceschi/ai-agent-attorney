"""Detailed findings aggregation utilities."""
from typing import Dict, List, Any
from datetime import datetime


class FindingsAggregator:
    """Aggregate and organize findings from investigations."""

    @staticmethod
    def create_investigation_package(name: str, info: Dict[str, List[str]]) -> Dict[str, Any]:
        """Create a comprehensive investigation package with metadata."""
        return {
            "metadata": {
                "subject_name": name,
                "investigation_date": datetime.now().isoformat(),
                "version": "1.0",
            },
            "findings": info,
            "summary": FindingsAggregator.create_summary(name, info),
        }

    @staticmethod
    def create_summary(name: str, info: Dict[str, List[str]]) -> Dict[str, Any]:
        """Create a summary of findings."""
        summary = {}
        for category, items in info.items():
            summary[category] = {
                "count": len(items),
                "has_results": len(items) > 0,
            }
        return summary

    @staticmethod
    def highlight_key_findings(info: Dict[str, List[str]]) -> List[Dict[str, str]]:
        """Extract key findings for quick reference."""
        highlights = []
        
        priority_order = ["courts", "property", "employer", "spouse", "social"]
        for category in priority_order:
            if category in info and info[category]:
                for item in info[category][:2]:  # Top 2 per category
                    highlights.append({
                        "category": category,
                        "finding": item,
                    })
        
        return highlights
