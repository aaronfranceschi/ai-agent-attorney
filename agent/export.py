"""Export utilities for reports in multiple formats."""
import json
import csv
from typing import Dict, List, Any


class ReportExporter:
    """Export report data in various formats."""

    @staticmethod
    def to_json(name: str, info: Dict[str, List[str]], filepath: str) -> None:
        """Export report data as JSON."""
        data = {
            "subject": name,
            "categories": info,
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def to_csv(name: str, info: Dict[str, List[str]], filepath: str) -> None:
        """Export report data as CSV with one entry per row."""
        rows = []
        for category, items in info.items():
            for i, item in enumerate(items, 1):
                rows.append({
                    "subject": name,
                    "category": category,
                    "index": i,
                    "value": item,
                })

        if rows:
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["subject", "category", "index", "value"])
                writer.writeheader()
                writer.writerows(rows)

    @staticmethod
    def to_html(name: str, info: Dict[str, List[str]], filepath: str) -> None:
        """Export report data as HTML."""
        html_lines = [
            "<!DOCTYPE html>",
            "<html>",
            "<head>",
            f"<title>Report for {name}</title>",
            "<style>",
            "body { font-family: Arial, sans-serif; margin: 20px; }",
            "h1 { color: #333; }",
            "h2 { color: #666; margin-top: 20px; }",
            "ul { list-style-type: circle; }",
            "li { margin: 5px 0; }",
            ".empty { color: #999; font-style: italic; }",
            "</style>",
            "</head>",
            "<body>",
            f"<h1>Report for {name}</h1>",
        ]

        for category, items in info.items():
            html_lines.append(f"<h2>{category.capitalize()}</h2>")
            if items:
                html_lines.append("<ul>")
                for item in items:
                    html_lines.append(f"<li>{item}</li>")
                html_lines.append("</ul>")
            else:
                html_lines.append("<p class=\"empty\">(no results)</p>")

        html_lines.extend([
            "</body>",
            "</html>",
        ])

        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(html_lines))
