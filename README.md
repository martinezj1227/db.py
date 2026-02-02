# File-based unstructured DB (TinyDB) — minimal project

Quick learning project demonstrating a file-backed unstructured DB using TinyDB.

Setup

1. Activate the project virtual environment:

```powershell
Set-Location C:\Users\117660\Documents\python-db
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies (if needed):

```powershell
python -m pip install -r requirements.txt
```

Run the example

```powershell
python src\example.py
```

Run tests

```powershell
python -m pytest -v
```

Files

- `src/db.py`: `FileDB` wrapper around TinyDB with a 1 GB file-size cap.
- `src/example.py`: small script inserting/reading documents.
- `tests/test_db.py`: automated tests using pytest.
- `.github/workflows/tests.yml`: CI/CD on push using GitHub Actions.
# File-based Unstructured DB (Python)

This project is a minimal learning example of a file-based unstructured database implemented with Python and SQLite.

- Stores JSON documents in a single SQLite file (`.db`).
- Enforces a configurable max database file size (default 1 GB).
- Includes a simple CLI for inserting and querying documents.

Quickstart

1. Create a virtual environment (optional but recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install (no external packages required; uses Python standard library).

3. Run the demo CLI:

```powershell
python src\main.py init --db data/db.sqlite
python src\main.py insert --db data/db.sqlite --json "{\"name\": \"Alice\", \"age\": 30}"
python src\main.py find --db data/db.sqlite --key name --value Alice
python src\main.py stats --db data/db.sqlite
```

Tests

```powershell
python -m unittest discover -v
```

Notes

- The default max DB size is 1_000_000_000 bytes (approx 1 GB). You can change it when creating the `FileDB` instance.
- For learning and small projects this approach is convenient. For heavy production workloads, consider a dedicated document store (e.g., MongoDB, CouchDB).