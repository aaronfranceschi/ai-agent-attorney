#!/usr/bin/env python
"""Example script demonstrating the agent workflow."""

from agent.search import gather_person_info
from agent.report import format_report, save_report
from agent.case import Case
import os


def run_example():
    # Create a sample case
    case = Case(
        "EX001",
        "Robert Johnson",
        plaintiff_name="DebtCollector Inc.",
        description="Judgment enforcement investigation"
    )
    
    print(f"[*] Running agent for case: {case.case_id}")
    print(f"[*] Defendant: {case.defendant_name}")
    
    # Gather information
    print(f"[*] Gathering information...")
    info = gather_person_info(case.defendant_name)
    
    # Generate report
    print(f"[*] Generating report...")
    report = format_report(case.defendant_name, info)
    
    # Save outputs
    os.makedirs("example_output", exist_ok=True)
    case.save("example_output/case.json")
    save_report(report, "example_output/report.txt")
    
    print(f"[+] Case data saved to example_output/case.json")
    print(f"[+] Report saved to example_output/report.txt")
    print("\nReport preview:\n")
    print(report)


if __name__ == "__main__":
    run_example()
