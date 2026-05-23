import pandas as pd

from config import load_config
from database import clear_tables, create_db_engine, ensure_tables_exist


def extract_tables(source_engine, tables: list[str]) -> dict[str, pd.DataFrame]:
    extracted_data = {}

    for table_name in tables:
        extracted_data[table_name] = pd.read_sql(f"SELECT * FROM {table_name}", source_engine)

    return extracted_data


def load_tables(target_engine, tables: list[str], tables_data: dict[str, pd.DataFrame]) -> None:
    clear_tables(target_engine, tables)

    for table_name, dataframe in tables_data.items():
        dataframe.to_sql(table_name, target_engine, if_exists="append", index=False)


def run_etl() -> None:
    config = load_config()
    source_engine = create_db_engine(config["source"])
    target_engine = create_db_engine(config["target"])
    tables = config["tables"]
    schema_file = config["schema_file"]

    ensure_tables_exist(target_engine, schema_file)
    extracted_data = extract_tables(source_engine, tables)
    load_tables(target_engine, tables, extracted_data)


if __name__ == "__main__":
    run_etl()
