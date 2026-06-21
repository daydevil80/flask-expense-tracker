import os

import psycopg
from dotenv import load_dotenv


load_dotenv()


def get_connection():
    return psycopg.connect(
        dbname=os.getenv("POSTGRES_DB", "expense_tracker"),
        user=os.getenv("POSTGRES_USER", "expense_user"),
        password=os.getenv("POSTGRES_PASSWORD", "expense_password"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=os.getenv("POSTGRES_PORT", "5432"),
    )


def setup_database():
    query = """
    CREATE TABLE IF NOT EXISTS transactions (
        id SERIAL PRIMARY KEY,
        title VARCHAR(100) NOT NULL,
        amount NUMERIC(10, 2) NOT NULL,
        category VARCHAR(50) NOT NULL,
        transaction_type VARCHAR(10) NOT NULL
            CHECK (transaction_type IN ('income', 'expense')),
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
