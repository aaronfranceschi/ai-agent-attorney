"""Command-line interface for the agent."""
import argparse
import os
from .search import gather_person_info
from .report import format_report, save_report


def main():
    parser = argparse.ArgumentParser(description="Run AI Agent Attorney for a given person.")
    parser.add_argument("--name", required=True, help="Full name of the person to search")
    parser.add_argument("--case", required=True, help="Case identifier")
    parser.add_argument(
        "--output",
        default="reports",
        help="Directory where the report will be saved"
    )
    parser.add_argument("--ai", action="store_true", help="Enable AI summarization (requires OPENAI_API_KEY)")
    args = parser.parse_args()

    info = gather_person_info(args.name)
    text = format_report(args.name, info)

    # optionally augment with AI-generated summary
    if args.ai:
        try:
            from .assistant import summarize_with_openai
            summary = summarize_with_openai(args.name, info)
            text += "\n\nAI Summary:\n" + summary
        except Exception as e:
            print(f"Warning: failed to generate AI summary: {e}")

    os.makedirs(args.output, exist_ok=True)
    filename = os.path.join(args.output, f"{args.case}_{args.name.replace(' ', '_')}.txt")
    save_report(text, filename)
    print(f"Report saved to {filename}")


if __name__ == "__main__":
    main()
