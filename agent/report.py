"""Report generation utilities."""
from typing import Dict, List


def generate_executive_summary(name: str, info: Dict[str, List[str]]) -> str:
    """Generate a brief executive summary of findings."""
    from .analysis import generate_executive_summary as gen_summary
    return gen_summary(name, info)


def format_report(name: str, info: Dict[str, List[str]]) -> str:
    """Create a plain-text report for a person based on gathered info."""
    lines = [generate_executive_summary(name, info)]
    lines.append("\nDETAILED FINDINGS")
    lines.append("=" * 50)
    lines.append("")
    
    for category, items in info.items():
        lines.append(category.capitalize() + ":")
        if items:
            for i, item in enumerate(items, start=1):
                lines.append(f"  {i}. {item}")
        else:
            lines.append("  (no results)")
        lines.append("")
    return "\n".join(lines)


def save_report(text: str, filepath: str) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)
