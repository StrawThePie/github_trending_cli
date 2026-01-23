import argparse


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

    # For now, just confirm we parsed correctly.
    print(f"Duration: {args.duration}")
    print(f"Limit: {args.limit}")
    print("GitHub Trending CLI stub – API integration coming next.")


if __name__ == "__main__":
    main()
