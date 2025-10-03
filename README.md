# AI Agent Attorney

This repository contains a prototype AI agent designed for legal enforcement attorneys. The agent assists in gathering publicly available information about debtors and generating a consolidated report for each case.

## Features

- Search social media, government sites, court records, property ownership, employment, and family connections.
- Generate a text-based report summarizing findings.
- CLI interface to run the agent per case.

## Usage

Install the package in a virtual environment:

```sh
python -m venv venv
source venv/bin/activate
pip install -e .
```

Run the agent from the command line:

```sh
agent-attorney --name "Jane Doe" --case CASE123 --output reports
```

A text file will be generated in the `reports/` directory summarizing any findings.

### AI summarization

If you set the `OPENAI_API_KEY` environment variable, the tool will use OpenAI to generate a narrative summary of the collected URLs and information. This is optional but adds an "AI agent" flavor to the workflow.

## Architecture

The project consists of the following modules:

- **search.py**: Contains basic web search functionality (placeholder for real integrations).
- **records.py**: Defines interfaces for public records services (court, property, business records, etc.)
- **case.py**: Case management utilities for storing and tracking case information.
- **assistant.py**: Optional AI integration for generating report summaries.
- **report.py**: Report generation utilities.
- **cli.py**: Command-line interface.

## Data Sources

The codebase includes placeholder functions for the following data sources:

- **Court Records**: Use PACER API for federal courts or state court APIs.
- **Property Records**: Query county assessor APIs or MLS services.
- **Business Records**: Check Secretary of State APIs or UCC filing databases.
- **Social Media**: Use official social media APIs or people search services.

Production deployments should integrate real APIs and handle authentication, rate limiting, and compliance.

## Example Usage

Run the example script:

```sh
python example.py
```

This creates a sample case and generates a report.

### Single Case Investigation

```sh
agent-attorney --name "John Smith" --case CASE123 --output reports
```

### Batch Processing

Process multiple cases from a CSV file:

```sh
python batch_process.py --csv sample_cases.csv --output reports
```

CSV format should include columns:
- `case_id` - Unique case identifier
- `defendant_name` - Name of person to investigate
- `plaintiff_name` - Your firm or client name
- `description` - Brief case description

## Features

- **Multi-source Information Gathering**: Searches for social media, court records, property ownership, employment, and family connections
- **Automated Report Generation**: Produces formatted text reports with executive summaries
- **AI-Powered Summaries**: Optional AI summarization using OpenAI (set `OPENAI_API_KEY`)
- **Batch Processing**: Handle multiple cases efficiently
- **Case Management**: Track cases with JSON metadata
- **Scoring and Analysis**: Evaluate finding completeness and relevance

## Project Structure

```
.
├── agent/              # Main package
│   ├── analysis.py     # Finding analysis and scoring
│   ├── assistant.py    # AI integration
│   ├── case.py         # Case management
│   ├── cli.py          # Command-line interface
│   ├── config.py       # Configuration
│   ├── logging.py      # Logging utilities
│   ├── records.py      # Public records interfaces
│   ├── report.py       # Report generation
│   ├── search.py       # Web search utilities
│   └── __init__.py
├── tests/              # Unit and integration tests
├── example.py          # Example script
├── batch_process.py    # Batch processing script
├── sample_cases.csv    # Example case data
└── README.md           # This file
```

## Environment Variables

- `OPENAI_API_KEY` - Enable AI summarization feature
- `DEBUG` - Set to "true" for debug logging

## Notes

**Development Status**: This is a prototype framework. Key considerations for production:

1. **Data Source Integration**: Replace placeholder search functions with official APIs
2. **Legal Compliance**: Ensure FCRA and state-specific regulations compliance
3. **Privacy**: Handle personal data appropriately
4. **Rate Limiting**: Implement backoff strategies for API calls
5. **Authentication**: Secure API key management

> **Note:** This is a basic framework. Real-world deployments require careful handling of privacy, legal compliance, and data sources. The search functionality relies on scraping and may need replacement with official APIs and proper error handling.
