from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in the .env file.")

engine_kwargs = {
    "pool_pre_ping": True,
    "echo": False,
    "future": True,
}
if DATABASE_URL.startswith(("postgresql://", "postgres://", "postgresql+")):
    engine_kwargs.update(
        {
            "pool_size": int(os.getenv("DB_POOL_SIZE", "10")),
            "max_overflow": int(os.getenv("DB_MAX_OVERFLOW", "20")),
            "pool_timeout": int(os.getenv("DB_POOL_TIMEOUT", "30")),
        }
    )
engine = create_engine(DATABASE_URL, **engine_kwargs)

Base = declarative_base()


def get_engine():
    return engine