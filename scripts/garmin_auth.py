#!/usr/bin/env python3
"""First-time Garmin Connect authentication.

Reads GARMIN_EMAIL and GARMIN_PASSWORD from .env (project root),
saves the session to .garmin-tokens/ for reuse by garmin_sync.py.

Usage: python scripts/garmin_auth.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from dotenv import load_dotenv
import os

TOKENS_DIR = Path(__file__).parent / ".garmin-tokens"
ENV_PATH = Path(__file__).parent.parent / ".env"


def main() -> None:
    load_dotenv(ENV_PATH)

    email = os.getenv("GARMIN_EMAIL")
    password = os.getenv("GARMIN_PASSWORD")

    if not email or not password:
        print("Error: GARMIN_EMAIL and GARMIN_PASSWORD must be set in .env")
        print(f"  Expected: {ENV_PATH}")
        sys.exit(1)

    print("=== Garmin Connect Auth ===\n")
    print(f"  Email: {email}")
    print("  Logging in...")

    try:
        from garminconnect import Garmin
        TOKENS_DIR.mkdir(parents=True, exist_ok=True)
        client = Garmin(email=email, password=password)
        # login(path) saves tokens automatically on first auth, reloads on next runs
        client.login(str(TOKENS_DIR))
        print(f"  Session saved → {TOKENS_DIR}/")
        print("\n  Auth OK. Run garmin_sync.py to pull your data.")
    except Exception as e:
        print(f"\nError: Authentication failed — {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
