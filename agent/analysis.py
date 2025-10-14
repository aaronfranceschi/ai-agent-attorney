"""Enhancements and analysis utilities for reports."""
from typing import Dict, List, Any


def score_findings(info: Dict[str, List[str]]) -> Dict[str, Any]:
    """Score the findings by completeness and relevance.
    
    Returns a dictionary with metrics about the search results.
    """
    total_results = sum(len(v) for v in info.values())
    categories_with_results = sum(1 for v in info.values() if len(v) > 0)
    
    return {
        "total_results": total_results,
        "categories_found": categories_with_results,
        "completeness_percent": (categories_with_results / len(info)) * 100 if info else 0,
        "by_category": {k: len(v) for k, v in info.items()},
    }


def flag_high_value_info(info: Dict[str, List[str]]) -> List[str]:
    """Flag categories with substantial information."""
    flags = []
    
    if len(info.get("courts", [])) > 2:
        flags.append("Multiple court records found - suggests litigation history")
    if len(info.get("property", [])) > 0:
        flags.append("Property ownership records located")
    if len(info.get("employer", [])) > 0:
        flags.append("Employment information available")
    if len(info.get("spouse", [])) > 0:
        flags.append("Spouse/family information found - potential assets")
    
    return flags


def generate_executive_summary(name: str, info: Dict[str, List[str]]) -> str:
    """Generate a brief executive summary of findings."""
    score = score_findings(info)
    flags = flag_high_value_info(info)
    
    lines = [
        "EXECUTIVE SUMMARY",
        "=" * 50,
        f"Subject: {name}",
        f"Total Information Points: {score['total_results']}",
        f"Categories with Results: {score['categories_found']}/{len(info)}",
        f"Completeness: {score['completeness_percent']:.0f}%",
        "",
    ]
    
    if flags:
        lines.append("Key Findings:")
        for i, flag in enumerate(flags, 1):
            lines.append(f"  {i}. {flag}")
    else:
        lines.append("Limited public information available.")
    
    lines.append("")
    return "\n".join(lines)
