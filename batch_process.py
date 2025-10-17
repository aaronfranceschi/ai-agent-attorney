#!/usr/bin/env python
"""Batch processing script for multiple cases."""
import argparse
import csv
import os
from agent.search import gather_person_info
from agent.report import format_report, save_report
from agent.case import Case
from agent.logging import log_info, log_error


def process_cases_from_csv(csv_file: str, output_dir: str = "reports") -> None:
    """Process multiple cases from a CSV file.
    
    CSV should have columns: case_id, defendant_name, plaintiff_name, description
    """
    if not os.path.exists(csv_file):
        log_error(f"CSV file not found: {csv_file}")
        return

    processed = 0
    failed = 0

    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                case = Case(
                    row.get("case_id", "UNKNOWN"),
                    row.get("defendant_name", ""),
                    plaintiff_name=row.get("plaintiff_name", ""),
                    description=row.get("description", "")
                )

                log_info(f"Processing case {case.case_id}: {case.defendant_name}")

                # Gather and report
                info = gather_person_info(case.defendant_name)
                report = format_report(case.defendant_name, info)

                # Save
                os.makedirs(output_dir, exist_ok=True)
                case_name = case.defendant_name.replace(" ", "_")
                case_file = os.path.join(output_dir, f"{case.case_id}_{case_name}.json")
                report_file = os.path.join(output_dir, f"{case.case_id}_{case_name}.txt")
                
                case.save(case_file)
                save_report(report, report_file)
                
                log_info(f"Case {case.case_id} completed successfully")
                processed += 1

            except Exception as e:
                log_error(f"Failed to process row: {e}")
                failed += 1

    print(f"\nBatch processing complete: {processed} succeeded, {failed} failed")


def main():
    parser = argparse.ArgumentParser(description="Batch process multiple cases from CSV")
    parser.add_argument("--csv", required=True, help="Path to CSV file with case data")
    parser.add_argument("--output", default="reports", help="Output directory for reports")
    args = parser.parse_args()

    process_cases_from_csv(args.csv, args.output)


if __name__ == "__main__":
    main()
