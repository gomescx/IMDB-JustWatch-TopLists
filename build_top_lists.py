"""Build combined top lists (aggregations across sources).

This module provides a programmatic entrypoint `generate_combined_top` that
can call other generators (IMDb, JustWatch, etc.). Currently it delegates
to the IMDb generator as a placeholder.
"""
from typing import List
from build_top_imdb_only import generate_imdb_top


def generate_combined_top(min_votes: int = 1000) -> List[str]:
    """Generate combined top lists and return list of produced artifact paths.

    For now this simply runs the IMDb-only exporter. Later this can be
    extended to merge with JustWatch or other sources.
    """
    produced = []
    path = generate_imdb_top(min_votes=min_votes)
    produced.append(path)
    return produced


def main():
    # lightweight CLI to keep parity with other scripts
    import argparse

    parser = argparse.ArgumentParser(description="Build combined top lists")
    parser.add_argument("--min-votes", type=int, default=1000, help="Minimum votes")
    args = parser.parse_args()

    results = generate_combined_top(min_votes=args.min_votes)
    for r in results:
        print("Produced:", r)


if __name__ == "__main__":
    main()
