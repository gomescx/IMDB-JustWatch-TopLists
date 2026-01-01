import argparse
from typing import Optional

from build_top_imdb_only import generate_imdb_top
from build_top_lists import generate_combined_top


def main():
    parser = argparse.ArgumentParser(description="IMDB-JustWatch-TopLists CLI")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--imdb-only", action="store_true", help="Run IMDb-only pipeline")
    group.add_argument("--all", action="store_true", help="Run combined pipeline (default)")
    parser.add_argument("--min-votes", type=int, default=1000, help="Minimum IMDb votes filter")
    args = parser.parse_args()

    min_votes: Optional[int] = args.min_votes

    if args.imdb_only:
        out = generate_imdb_top(min_votes=min_votes)
        print(f"IMDb-only output: {out}")
    else:
        results = generate_combined_top(min_votes=min_votes)
        print("Produced files:")
        for r in results:
            print(" -", r)


if __name__ == "__main__":
    main()
