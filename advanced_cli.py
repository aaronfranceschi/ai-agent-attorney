#!/usr/bin/env python
"""Advanced CLI with format support."""
import argparse
import os
import sys
from agent.search import gather_person_info
from agent.report import format_report, save_report
from agent.export import ReportExporter
from agent.logging import log_info, log_error


def main():
    parser = argparse.ArgumentParser(
        description="AI Agent Attorney - Comprehensive information gathering for legal enforcement"
    )
    parser.add_argument("--name", required=True, help="Full name of the person to search")
    parser.add_argument("--case", required=True, help="Case identifier")
    parser.add_argument("--output", default="reports", help="Output directory")
    parser.add_argument(
        "--format",
        choices=["txt", "json", "csv", "html", "all"],
        default="txt",
        help="Report format"
    )
    parser.add_argument("--ai", action="store_true", help="Enable AI summarization")

    args = parser.parse_args()

    try:
        log_info(f"Starting investigation for {args.name} (Case: {args.case})")
        
        # Gather information
        info = gather_person_info(args.name)
        text_report = format_report(args.name, info)

        # Optionally augment with AI
        if args.ai:
            try:
                from agent.assistant import summarize_with_openai
                summary = summarize_with_openai(args.name, info)
                text_report += "\n\nAI Summary:\n" + summary
            except Exception as e:
                log_error(f"Failed to generate AI summary: {e}")

        # Create output directory
        os.makedirs(args.output, exist_ok=True)
        base_name = f"{args.case}_{args.name.replace(' ', '_')}"

        # Export in requested format(s)
        if args.format in ["txt", "all"]:
            txt_path = os.path.join(args.output, f"{base_name}.txt")
            save_report(text_report, txt_path)
            log_info(f"Text report saved: {txt_path}")

        if args.format in ["json", "all"]:
            json_path = os.path.join(args.output, f"{base_name}.json")
            ReportExporter.to_json(args.name, info, json_path)
            log_info(f"JSON report saved: {json_path}")

        if args.format in ["csv", "all"]:
            csv_path = os.path.join(args.output, f"{base_name}.csv")
            ReportExporter.to_csv(args.name, info, csv_path)
            log_info(f"CSV report saved: {csv_path}")

        if args.format in ["html", "all"]:
            html_path = os.path.join(args.output, f"{base_name}.html")
            ReportExporter.to_html(args.name, info, html_path)
            log_info(f"HTML report saved: {html_path}")

        log_info("Investigation complete")

    except Exception as e:
        log_error(f"Investigation failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
