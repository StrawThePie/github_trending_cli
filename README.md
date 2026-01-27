# GitHub Trending CLI

A simple command-line tool that shows trending GitHub repositories for a recent time range, directly in your terminal.

Created for https://roadmap.sh/projects/github-trending-cli

## Features

- Fetches repositories created in the last day, week, month, or year.
- Sorts results by star count in descending order using the GitHub Search API.
- Shows repository name, description, star count, and main language in a readable format.
- Handles common API and network errors with friendly messages.

## Prerequisites

- Python 3.10+ installed and available on your PATH.
- `pip` for installing Python packages.
- Git (if you want to clone the repository).

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/<your-username>/github-trending-cli.git
cd github-trending-cli
pip install -r requirements.txt
```

## Usage

Run the CLI from the project root:

```bash
python -m trending_cli.cli
```

By default, it shows the top 10 repositories created in the last week.

You can change the duration and limit:

```bash
# Last day, top 5 repos
python -m trending_cli.cli --duration day --limit 5

# Last month, top 20 repos
python -m trending_cli.cli --duration month --limit 20

# Last year, default limit (10)
python -m trending_cli.cli --duration year
```

Supported values for ```--duration``` are ```day```, ```week```, ```month```, and ```year```.

## How “trending” works

GitHub does not provide an official “trending” API endpoint.

This CLI approximates trending by:

- Using the GitHub Search API for repositories.
- Filtering by ```created``` date (e.g., created within the last 7 days for week).
- Sorting results by ```stargazers_count``` in descending order.

This gives a good approximation of which new repositories are gaining stars in the chosen time range.

## Configuration (optional GitHub token)

Unauthenticated API requests are limited (about 60 requests per hour), and you may hit rate limits if you use the tool frequently.

To increase your limit:
1. Create a personal access token in your GitHub account settings (fine-grained or classic).
2. Set the ```GITHUB_TOKEN``` environment variable before running the CLI, for example on Windows PowerShell:

```powershell
$env:GITHUB_TOKEN = "your_token_here"
python -m trending_cli.cli --duration week --limit 10
```

The CLI will automatically include this token in API requests to get higher rate limits.