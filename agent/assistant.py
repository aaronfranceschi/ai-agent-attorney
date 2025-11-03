"""AI assistant utilities for summarizing and enhancing reports."""
import os
from typing import Dict, List, Optional


try:
    import openai
except ImportError:  # pragma: no cover
    openai = None


class AIAssistantError(Exception):
    pass


def summarize_with_openai(name: str, info: Dict[str, List[str]]) -> str:
    """Use OpenAI to create a text summary of the gathered information.

    The function expects `OPENAI_API_KEY` to be set in the environment.
    """
    if openai is None:
        raise AIAssistantError("openai package is not installed")

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise AIAssistantError("OPENAI_API_KEY not configured")

    openai.api_key = api_key
    prompt_lines = [f"Create a report summary for a person named {name}." ,
                    "Here are categorized references and links:"]
    for cat, items in info.items():
        prompt_lines.append(f"{cat}:")
        for item in items:
            prompt_lines.append(f"- {item}")
    prompt = "\n".join(prompt_lines)

    try:
        completion = openai.Completion.create(
            model="gpt-3.5-turbo",
            prompt=prompt,
            max_tokens=500,
            temperature=0.7,
        )
    except Exception as e:
        raise AIAssistantError(f"OpenAI request failed: {e}")

    return completion.choices[0].text.strip()
