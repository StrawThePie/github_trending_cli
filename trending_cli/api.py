from __future__ import annotations

import datetime as dt
from typing import Literal, List, Dict

import requests

Duration = Literal["day", "week", "month", "year"]

GITHUB_SEARCH_URL = "https://api.github.com/search/repositories"


def _duration_to_date(duration: Duration) -> str:
    """Return an ISO date string for 'created after this date'."""
    today = dt.date.today()

    if duration == "day":
        delta = dt.timedelta(days=1)
    elif duration == "week":
        delta = dt.timedelta(days=7)
    elif duration == "month":
        delta = dt.timedelta(days=30)
    else: # "year"
        delta = dt.timedelta(days=365)

    created_after = today - delta
    return created_after.isoformat() # YYYY-MM-DD


def fetch_trending_repos(duration: Duration, limit: int) -> List[Dict]:
    """
    Fetch repositories created in the last <duration>, sorted by the stars desc.

    Return a list of repo dicts from the GitHub Search API 'items' array.
    """
    created_after = _duration_to_date(duration)

    query = f"created:>={created_after}"
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": min(limit, 100), # Github caps per_page at 100
    }

    response = requests.get(GITHUB_SEARCH_URL, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    items = data.get("items", [])

    return items[:limit]