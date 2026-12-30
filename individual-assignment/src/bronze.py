import duckdb

import config


def load_bronze(con, table_name, csv_path):
    """Copy one raw CSV into a bronze table and return its row count."""
    con.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT
            *,
            '{csv_path.name}' AS _source_file,
            now()::TIMESTAMP AS _loaded_at
        FROM read_csv('{csv_path}', header = true, delim = ',', all_varchar = true)
    """)
    return con.execute(f"SELECT count(*) FROM {table_name}").fetchone()[0]


def main():
    with duckdb.connect(str(config.DB_PATH)) as con:
        for table_name, file_name in config.BRONZE_TABLES.items():
            rows = load_bronze(con, table_name, config.RAW_DIR / file_name)
            print(f"{table_name}: {rows} rows")


if __name__ == "__main__":
    main()