import os

from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000"
)

APP_NAME = os.getenv(
    "APP_NAME",
    "AI Enterprise Contract Intelligence"
)

APP_VERSION = os.getenv(
    "APP_VERSION",
    "1.0.0"
)

DEFAULT_TIMEOUT = int(
    os.getenv(
        "DEFAULT_TIMEOUT",
        "60"
    )
)

LOGO_PATH = os.getenv(
    "LOGO_PATH",
    "assets/logo.png"
)