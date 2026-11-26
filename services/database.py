import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

def get_connection():
    password = os.getenv("DB_PASSWORD")

    if not password:
        raise ValueError("Define password in \'.env\'!")

    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        user=os.getenv("DB_USER", "postgres"),
        dbname=os.getenv("DB_NAME", "company"),
        password=password
    )