import os
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()


def conn():
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("Database URL not found, chenck .env file")
    return psycopg.connect(url,row_factory=dict_row ) # type: ignore