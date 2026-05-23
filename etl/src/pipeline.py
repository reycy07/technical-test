import pandas as pd

from config import load_config
from database import create_db_engine, truncate_table


def extract_tables(source_engine, tables: list[str]) -> dict[str, pd.DataFrame]:
    extracted_data = {}

    for table_name in tables:
        extracted_data[table_name] = pd.read_sql(f"SELECT * FROM {table_name}", source_engine)

    return extracted_data


def load_tables(target_engine, tables_data: dict[str, pd.DataFrame]) -> None:
    for table_name, dataframe in tables_data.items():
        truncate_table(target_engine, table_name)
        dataframe.to_sql(table_name, target_engine, if_exists="append", index=False)


def run_etl() -> None:
    config = load_config()
    source_engine = create_db_engine(config["source"])
    target_engine = create_db_engine(config["target"])
    tables = config["tables"]

    extracted_data = extract_tables(source_engine, tables)
    load_tables(target_engine, extracted_data)


if __name__ == "__main__":
    run_etl()
