import os
from dotenv import load_dotenv

load_dotenv()
MODEL_NAME = os.getenv("MATRA_MODEL", "gpt-4o-mini")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
POLL_SECONDS = max(30, int(os.getenv("MATRA_POLL_SECONDS", "300")))
DB_PATH = os.getenv("MATRA_DB_PATH", "data/matra.sqlite3")
