"""Search utilities for gathering publicly available information about individuals."""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict


class SearchError(Exception):
    pass


def google_search(query: str, num_results: int = 5) -> List[str]:
    """Perform a simple Google search and return a list of result URLs.

    NOTE: This is a very basic scraper and may break due to Google defenses.
    For production use, use a proper search API or service.
    """
    headers = {"User-Agent": "Mozilla/5.0"}
    params = {"q": query, "num": num_results}
    resp = requests.get("https://www.google.com/search", headers=headers, params=params, timeout=10)
    if resp.status_code != 200:
        raise SearchError(f"Search request failed: {resp.status_code}")

    soup = BeautifulSoup(resp.text, "html.parser")
    links = []
    for g in soup.find_all('div', class_='g'):
        a = g.find('a')
        if a and a['href'].startswith('http'):
            links.append(a['href'])
    return links


def scrape_page(url: str) -> str:
    """Fetch a page and return its text content."""
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
    except Exception as e:
        raise SearchError(f"Unable to fetch {url}: {e}")
    return resp.text


def gather_person_info(name: str) -> Dict[str, List[str]]:
    """High-level search for a person.

    Returns a dictionary with categories mapping to lists of URLs or snippets.
    """
    results: Dict[str, List[str]] = {"social": [], "courts": [], "property": [], "employer": [], "spouse": []}

    # example search patterns
    queries = {
        "social": f"{name} site:facebook.com OR site:twitter.com OR site:linkedin.com",
        "courts": f"{name} public records lawsuits",
        "property": f"{name} property records land owner",
        "employer": f"{name} employer company",
        "spouse": f"{name} spouse" 
    }

    for category, q in queries.items():
        try:
            urls = google_search(q, num_results=3)
        except SearchError:
            urls = []
        results[category] = urls
    return results
