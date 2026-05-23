import os

from sqlalchemy import create_engine


def get_database_url() -> str:
    driver = os.getenv("API_DB_DRIVER", "mysql+pymysql")
    username = os.getenv("API_DB_USERNAME", "app_user")
    password = os.getenv("API_DB_PASSWORD", "app_password")
    host = os.getenv("API_DB_HOST", "mysql_target")
    port = os.getenv("API_DB_PORT", "3306")
    database = os.getenv("API_DB_NAME", "target_db")

    return f"{driver}://{username}:{password}@{host}:{port}/{database}?charset=utf8mb4"


engine = create_engine(get_database_url())
