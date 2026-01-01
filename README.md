# IMDB-JustWatch-TopLists

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Utilities to build and export top lists derived from IMDb (and later JustWatch).

Table of contents
- About
- Features
- Requirements
- Installation
- Usage
  - CLI examples (macOS `uv` runner)
  - Programmatic API
- Development
- Contributing
- License

About
--------
This repository contains small utilities to download, filter and export top lists (IMDb Top 100 Series and Films). The project is intentionally lightweight and designed to be extended with other sources (e.g., JustWatch) and different merge strategies.

Features
--------
- Download and merge IMDb title and rating datasets
- Filter by minimum votes and rating threshold
- Export Top 100 Series and Films to Excel (`openpyxl` engine)
- Programmatic API and a small CLI wrapper

Requirements
------------
- Python 3.8+
- Runtime dependencies: `pandas`, `requests`, `openpyxl`
- Optional: `uv` or `poetry` for dependency management via `pyproject.toml`

Installation
------------
1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
# Or use Poetry 
poetry install
# Or use uv
uv pip install -r requirements.txt
```

Usage
-----

1. CLI

The repository exposes a small CLI via `main.py`. On macOS we commonly use `uv` to run Python; examples below use `uv run python`.

- Run IMDb-only pipeline (default min votes = 1000):

```bash
uv run python main.py --imdb-only
```

- Run combined pipeline (currently delegates to IMDb generator):

```bash
uv run python main.py --all
```

- Override minimum votes:

```bash
uv run python main.py --imdb-only --min-votes 5000
```

2. Programmatic API

You can call the generators directly from Python. Example:

```python
from build_top_imdb_only import generate_imdb_top
from build_top_lists import generate_combined_top

# write IMDb Top 100 to Excel
generate_imdb_top(min_votes=1500, out_xlsx="imdb_top.xlsx")

# run combined generator (returns list of produced file paths)
generate_combined_top(min_votes=1500)
```

Files of interest
-----------------
- `build_top_imdb_only.py`: IMDb dataset downloader and exporter; exposes `generate_imdb_top()`.
- `build_top_lists.py`: Orchestration for combined lists; exposes `generate_combined_top()`.
- `main.py`: CLI wrapper for running the pipelines.

Development
-----------
- Run a quick syntax check:

```bash
uv run python -m py_compile build_top_imdb_only.py build_top_lists.py main.py
```

- Add tests and CI in future iterations.

Contributing
------------
Contributions are welcome. Open an issue to discuss planned changes, and submit PRs for small, focused improvements. Consider adding tests for any new behavior.

License
-------
This project is released under the MIT License — see the [LICENSE](LICENSE) file for details.

Roadmap / Next steps
--------------------
- Add JustWatch integration and merging logic in `build_top_lists.py`.
- Add configuration file support and automated tests.



