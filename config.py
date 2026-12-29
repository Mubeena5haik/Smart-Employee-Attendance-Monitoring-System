"""Central configuration for the Smart Employee Attendance & Monitoring System."""

from __future__ import annotations

import os
from pathlib import Path
from zoneinfo import ZoneInfo

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR = BASE_DIR / "assets" / "images"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Application metadata
APP_TITLE = os.getenv("APP_TITLE", "Smart Employee Attendance & Monitoring System")
APP_ICON = "🧑‍💼"
ORGANIZATION_NAME = os.getenv("ORGANIZATION_NAME", "SmartWork AI Technologies")

# Timezone configuration
TIMEZONE_NAME = os.getenv("APP_TIMEZONE", "Asia/Kolkata")
try:
    APP_TZ = ZoneInfo(TIMEZONE_NAME)
except Exception:
    TIMEZONE_NAME = "UTC"
    APP_TZ = ZoneInfo("UTC")

# Database configuration (defaults to local SQLite; set DATABASE_URL for MySQL)
DEFAULT_SQLITE_URL = f"sqlite:///{(DATA_DIR / 'attendance.db').as_posix()}"
DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_SQLITE_URL).strip() or DEFAULT_SQLITE_URL

# Work schedule & attendance rules
SHIFT_START_HOUR = int(os.getenv("SHIFT_START_HOUR", "9"))
SHIFT_START_MINUTE = int(os.getenv("SHIFT_START_MINUTE", "0"))
SHIFT_END_HOUR = int(os.getenv("SHIFT_END_HOUR", "18"))
SHIFT_END_MINUTE = int(os.getenv("SHIFT_END_MINUTE", "0"))
GRACE_PERIOD_MINUTES = int(os.getenv("GRACE_PERIOD_MINUTES", "15"))
EARLY_DEPARTURE_GRACE_MINUTES = int(os.getenv("EARLY_DEPARTURE_GRACE_MINUTES", "15"))
HALF_DAY_HOURS_THRESHOLD = float(os.getenv("HALF_DAY_HOURS_THRESHOLD", "4.0"))
CHECKIN_COOLDOWN_SECONDS = int(os.getenv("CHECKIN_COOLDOWN_SECONDS", "60"))

# Recognition & anti-spoofing settings
DLIB_MATCH_THRESHOLD = float(os.getenv("DLIB_MATCH_THRESHOLD", "0.52"))  # Euclidean distance <= threshold
OPENCV_MATCH_THRESHOLD = float(os.getenv("OPENCV_MATCH_THRESHOLD", "0.72"))  # Cosine similarity >= threshold
LIVENESS_MIN_SCORE = float(os.getenv("LIVENESS_MIN_SCORE", "0.50"))
REQUIRE_LIVENESS_FOR_ATTENDANCE = os.getenv("REQUIRE_LIVENESS_FOR_ATTENDANCE", "true").lower() == "true"

# Seed demo accounts (override in production via environment variables)
DEFAULT_ADMIN_USERNAME = os.getenv("DEFAULT_ADMIN_USERNAME", "admin")
DEFAULT_ADMIN_PASSWORD = os.getenv("DEFAULT_ADMIN_PASSWORD", "Admin@123")
DEFAULT_ADMIN_EMAIL = os.getenv("DEFAULT_ADMIN_EMAIL", "admin@smartwork.local")
ENABLE_DEMO_SEED = os.getenv("ENABLE_DEMO_SEED", "true").lower() == "true"

# SMTP Email notifications (optional)
SMTP_HOST = os.getenv("SMTP_HOST", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
SMTP_FROM_EMAIL = os.getenv("SMTP_FROM_EMAIL", "")
SMTP_USE_TLS = os.getenv("SMTP_USE_TLS", "true").lower() == "true"

# Default departments
DEFAULT_DEPARTMENTS = [
    "Engineering",
    "Human Resources",
    "Operations",
    "Analytics",
    "Product Design",
    "Finance",
]
