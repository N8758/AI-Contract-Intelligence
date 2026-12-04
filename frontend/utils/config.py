import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def setting(name, default=None):
    value = os.getenv(name)
    if value:
        return value
    try:
        import streamlit as st

        return st.secrets.get(name, default)
    except (ImportError, FileNotFoundError):
        return default

API_BASE_URL = setting(
    "API_BASE_URL",
    "http://127.0.0.1:8000"
)

APP_NAME = setting(
    "APP_NAME",
    "AI Enterprise Contract Intelligence"
)

APP_VERSION = setting(
    "APP_VERSION",
    "1.0.0"
)

DEFAULT_TIMEOUT = int(
    setting(
        "DEFAULT_TIMEOUT",
        "60"
    )
)

LOGO_PATH = setting(
    "LOGO_PATH",
    "assets/logo.png"
)