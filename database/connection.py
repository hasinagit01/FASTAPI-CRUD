import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Generator

DB_FILE = Path(__file__).parent.parent / "database.db"
MIGRATIONS_DIR = Path(__file__).parent / "migrations"

@contextmanager
def get_connection() -> Generator[sqlite3.Connection, None, None]:
    """Gestionnaire de contexte pour les connexions SQLite."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def setup_database() -> None:
    """Initialise la base de données."""
    schema_file = MIGRATIONS_DIR / "001_initial_schema.sql"
    if not schema_file.exists():
        raise FileNotFoundError(f"Fichier de migration introuvable : {schema_file}")

    schema_sql = schema_file.read_text(encoding="utf-8")

    with get_connection() as conn:
        conn.executescript(schema_sql)