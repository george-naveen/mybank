import os
from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv
from supabase import Client, create_client

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH, override=False)


@lru_cache(maxsize=1)
def get_client() -> Client:
    url = (os.getenv("SUPABASE_URL") or "").strip()
    key = (os.getenv("SUPABASE_KEY") or "").strip()

    if not url or not key:
        raise ValueError(f"Missing SUPABASE_URL or SUPABASE_KEY in {ENV_PATH}")

    return create_client(url, key)


def check_connection() -> None:
    client = get_client()
    url = (os.getenv("SUPABASE_URL") or "").strip().rstrip("/")
    key = (os.getenv("SUPABASE_KEY") or "").strip()

    response = client.postgrest.session.get(
        f"{url}/rest/v1/",
        headers={"apikey": key, "Authorization": f"Bearer {key}"},
        timeout=10,
    )
    response.raise_for_status()
    print("Connection OK")


if __name__ == "__main__":
    check_connection()