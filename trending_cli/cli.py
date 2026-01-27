import argparse
from typing import Literal

from .api import fetch_trending_repos, GitHubAPIError
from .utils import format_repo_line, format_description

Duration = Literal["day", "week", "month", "year"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Show trending GitHub repositories for a given time range."
    )

    parser.add_argument(
        "--duration",
        choices=["day", "week", "month", "year"],
        default="week",
        help="Time range to consider for trending repositories (default: week).",
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="Number of repositories to display (default: 10).",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()
    duration: Duration = args.duration
    limit: int = args.limit

    try:
        repos = fetch_trending_repos(duration=duration, limit=limit)
    except GitHubAPIError as exc:
        print(f"Error: {exc}")
        return

    if not repos:
        print("No repositories found for the selected duration.")
        return

    print(f"Trending GitHub repositories (duration = {duration}, limit = {limit})")
    print("-" * 80)

    for idx, repo in enumerate(repos, start=1):
        full_name = repo.get("full_name", "unknown")
        stars = repo.get("stargazers_count", 0)
        language = repo.get("language", "Unknown")
        description = repo.get("description") or ""

        print(f"{idx}. {full_name} ({stars}★) [{language}]")
        if description:
            print(f"   {description}")
        print()
