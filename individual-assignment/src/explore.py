import duckdb

import config

def show_table(con, table_name):
    """Print the size and first five records of one table."""
    rows = con.execute(f"SELECT count(*) FROM {table_name}").fetchall()[0][0]

    result = con.execute(f"SELECT * FROM {table_name} LIMIT 5")
    columns = [col[0] for col in result.description]
    records = result.fetchall()

    print(f"\n{table_name}: {rows} rows, {len(columns)} columns")
    print(columns)
    for record in records:
        print(record)


def show_columns(con, table_name):
    """Print each column's position, name and data type."""
    columns = con.execute(f"DESCRIBE {table_name}").fetchall()

    print(f"\n{table_name}")
    for position, column in enumerate(columns, start=1):
        print(f"  {position}. {column[0]}: {column[1]}")


def main():
    with duckdb.connect(str(config.DB_PATH), read_only=True) as con:
         for table_name in config.BRONZE_TABLES:
            show_table(con, table_name)
            show_columns(con, table_name)


if __name__ == "__main__":
    main()