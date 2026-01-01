# build_top_imdb_only.py
# Install deps:
#   uv pip install pandas requests openpyxl
#
# Run (default: min_votes = 1000):
#   uv run python -u build_top_imdb_only.py
#
# Override min votes:
#   uv run python -u build_top_imdb_only.py --min-votes 5000

import io
import gzip
import argparse
import requests
import pandas as pd

IMDB_BASICS_URL = "https://datasets.imdbws.com/title.basics.tsv.gz"
IMDB_RATINGS_URL = "https://datasets.imdbws.com/title.ratings.tsv.gz"
OUT_XLSX = "Top_100_IMDb.xlsx"


def read_imdb_tsv_gz(url: str, usecols=None) -> pd.DataFrame:
    r = requests.get(url, timeout=180)
    r.raise_for_status()
    with gzip.GzipFile(fileobj=io.BytesIO(r.content)) as gz:
        return pd.read_csv(
            gz,
            sep="\t",
            na_values="\\N",
            low_memory=False,
            usecols=usecols,
        )


def normalize_genres(genres) -> str:
    if pd.isna(genres):
        return ""
    return str(genres).replace(",", ", ")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Build Top 100 IMDb Series and Films (rating > 7, configurable vote threshold)"
    )
    parser.add_argument(
        "--min-votes",
        type=int,
        default=1000,
        help="Minimum number of IMDb votes required (default: 1000)",
    )
    return parser.parse_args()


def generate_imdb_top(min_votes: int = 1000, out_xlsx: str = OUT_XLSX) -> str:
    """Generate IMDb Top 100 Series and Films and write to an Excel file.

    Returns the path to the written Excel file.
    """
    print(f"Minimum votes filter: {min_votes}", flush=True)

    basics_cols = ["tconst", "titleType", "primaryTitle", "startYear", "genres", "isAdult"]
    ratings_cols = ["tconst", "averageRating", "numVotes"]

    print("Downloading IMDb title.basics.tsv.gz ...", flush=True)
    basics = read_imdb_tsv_gz(IMDB_BASICS_URL, usecols=basics_cols)

    print("Downloading IMDb title.ratings.tsv.gz ...", flush=True)
    ratings = read_imdb_tsv_gz(IMDB_RATINGS_URL, usecols=ratings_cols)

    print("Merging datasets ...", flush=True)
    imdb = basics.merge(ratings, on="tconst", how="inner")

    print("Filtering titles ...", flush=True)
    imdb = imdb[
        (imdb["isAdult"] == 0)
        & (imdb["averageRating"] > 7)
        & (imdb["numVotes"] >= min_votes)
    ]

    imdb["startYear"] = pd.to_numeric(imdb["startYear"], errors="coerce")
    imdb = imdb[imdb["startYear"].notna()]
    imdb["genres"] = imdb["genres"].apply(normalize_genres)

    def top100(title_type: str) -> pd.DataFrame:
        df = imdb[imdb["titleType"] == title_type].copy()
        df = df.sort_values(
            ["averageRating", "numVotes"],
            ascending=[False, False],
        ).head(100)

        df = df.rename(
            columns={
                "primaryTitle": "Title",
                "startYear": "Year",
                "genres": "Genre",
                "averageRating": "IMDb",
            }
        )

        out = df[["Title", "Year", "Genre", "IMDb"]].reset_index(drop=True)
        out["IMDb"] = out["IMDb"].round(1)
        out["Year"] = out["Year"].astype(int)
        return out

    print("Building Top 100 Series ...", flush=True)
    imdb_top_series = top100("tvSeries")

    print("Building Top 100 Films ...", flush=True)
    imdb_top_movies = top100("movie")

    print(f"Writing Excel: {out_xlsx}", flush=True)
    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as w:
        imdb_top_series.to_excel(w, sheet_name="IMDb Top 100 Series", index=False)
        imdb_top_movies.to_excel(w, sheet_name="IMDb Top 100 Films", index=False)

    print("Done.", flush=True)
    return out_xlsx


def main():
    args = parse_args()
    generate_imdb_top(min_votes=args.min_votes)


if __name__ == "__main__":
    main()
