from __future__ import annotations

import datetime as dt
import os
from typing import Literal, List, Dict, Optional
from wsgiref import headers

import requests
from requests import Response

Duration = Literal["day", "week", "month", "year"]

GITHUB_SEARCH_URL = "https://api.github.com/search/repositories"
USER_AGENT = "github-trending-cli (learning project)"

class GitHubAPIError(Exception):


def _duration_to_date(duration: Duration) -> str:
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
    created_after = _duration_to_date(duration)

def _build_headers() -> dict:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }

    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers

def _handle_response(response: Response) -> dict:
    try:
        data = response.json()
    except ValueError:
        data = {}

    if response.status_code == 403 and "rate limit" in str(data).lower():
        raise GitHubAPIError(
            "GitHub API rate limit exceeded. "
            "Try again later or set a GITHUB_TOKEN environment variable."
        )

    if not response.ok:
        message = data.get("message") if isinstance(data, dict) else None
        raise GitHubAPIError(
            f"GitHub API error {response.status_code}: {message or 'Unknown error'}"
        )

    return data


def fetch_trending_repos(duration: Duration, limit: int) -> List[Dict]:
    created_after = _duration_to_date(duration)
    query = f"created:>={created_after}"
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": min(limit, 100),
    }

    try:
        response = requests.get(
            GITHUB_SEARCH_URL,
            params=params,
            headers=_build_headers(),
            timeout=10,
        )
    except requests.exceptions.RequestException as exc:
        raise GitHubAPIError(f"Network error while calling GitHub API: {exc}") from exc

    data = _handle_response(response)

    items = data.get("items", [])
    return items[:limit]