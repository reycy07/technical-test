from pathlib import Path

from sqlalchemy import create_engine, text


def build_connection_url(settings: dict) -> str:
    return (
        f"{settings['driver']}://{settings['username']}:{settings['password']}"
        f"@{settings['host']}:{settings['port']}/{settings['database']}?charset=utf8mb4"
    )


def create_db_engine(settings: dict):
    return create_engine(build_connection_url(settings))


def execute_schema_file(engine, schema_file: str) -> None:
    script = Path(schema_file).read_text(encoding="utf-8")
    statements = [statement.strip() for statement in script.split(";") if statement.strip()]

    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))


def ensure_tables_exist(engine, schema_file: str) -> None:
    execute_schema_file(engine, schema_file)


def clear_tables(engine, tables: list[str]) -> None:
    with engine.begin() as connection:
        for table_name in reversed(tables):
            connection.execute(text(f"DELETE FROM {table_name}"))
