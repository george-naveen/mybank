from pathlib import Path
from database.connection import DB_PATH, get_connection

SCHEMA_PATH = Path(__file__).resolve().parent / "schema.sql"


def init_db(db_path: Path = DB_PATH, schema_path: Path = SCHEMA_PATH) -> None:
    schema_sql = schema_path.read_text(encoding="utf-8")
    with get_connection(db_path) as conn:
        conn.executescript(schema_sql)


if __name__ == "__main__":
    init_db()
    print(f"Initialized database at {DB_PATH}")