from sqlalchemy import create_engine, text


def build_connection_url(settings: dict) -> str:
    return (
        f"{settings['driver']}://{settings['username']}:{settings['password']}"
        f"@{settings['host']}:{settings['port']}/{settings['database']}"
    )


def create_db_engine(settings: dict):
    return create_engine(build_connection_url(settings))


def truncate_table(engine, table_name: str) -> None:
    with engine.begin() as connection:
        connection.execute(text(f"TRUNCATE TABLE {table_name}"))
