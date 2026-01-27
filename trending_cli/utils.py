from __future__ import annotations

import textwrap


def format_repo_line(index: int, full_name: str, stars: int, language: str | None) -> str:
    language_display = language or "Unknown"
    # Example: " 1. owner/repo                     1234★  Python"
    return f"{index:>2}. {full_name:<35} {stars:>6}★  {language_display}"


def format_description(description: str | None, width: int = 80, indent: int = 4) -> str:
    if not description:
        return ""
    wrapper = textwrap.TextWrapper(width=width, subsequent_indent=" " * indent)
    return wrapper.fill(description)
