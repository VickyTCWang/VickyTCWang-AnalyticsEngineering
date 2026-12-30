from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
DB_PATH = BASE_DIR / "data" / "library.duckdb"

# bronze table name -> raw file name
BRONZE_TABLES = {
    "bronze_branches": "branches.csv",
    "bronze_members": "members.csv",
    "bronze_items": "items.csv",
    "bronze_loans_2025_h1": "loans_2025_H1.csv",
    "bronze_loans_2025_h2": "loans_2025_H2.csv",
}