#!/usr/bin/env python3
"""One-time Strava OAuth setup. Creates .strava-tokens.json."""

import json
import sys
import threading
import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from stravalib.client import Client

TOKENS_PATH = Path(__file__).parent / ".strava-tokens.json"
REDIRECT_PORT = 8089
REDIRECT_URI = f"http://localhost:{REDIRECT_PORT}/callback"

# Will be set by the callback handler
_auth_code = None
_server = None


class CallbackHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global _auth_code
        parsed = urlparse(self.path)
        if parsed.path == "/callback":
            params = parse_qs(parsed.query)
            _auth_code = params.get("code", [None])[0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(
                b"<h1>OK</h1><p>Token received. You can close this tab.</p>"
            )
            # Shut down the server after responding
            threading.Thread(target=_server.shutdown).start()
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass  # Silence request logs


def main():
    global _server

    print("=== Strava OAuth Setup ===\n")

    if TOKENS_PATH.exists():
        print(f"Tokens already exist at {TOKENS_PATH}")
        resp = input("Overwrite? (y/N): ").strip().lower()
        if resp != "y":
            print("Aborted.")
            return

    # Step 1: Get client credentials
    print("1. Go to https://www.strava.com/settings/api")
    print("   Create an app (or use an existing one).")
    print(f"   Set 'Authorization Callback Domain' to: localhost")
    print()

    client_id = input("Client ID: ").strip()
    client_secret = input("Client Secret: ").strip()

    if not client_id or not client_secret:
        print("Error: Client ID and Secret are required.")
        sys.exit(1)

    # Step 2: Generate authorization URL
    client = Client()
    auth_url = client.authorization_url(
        client_id=int(client_id),
        redirect_uri=REDIRECT_URI,
        scope=["read", "activity:read_all"],
    )

    print(f"\n2. Opening browser for authorization...")
    print(f"   If it doesn't open, visit:\n   {auth_url}\n")
    webbrowser.open(auth_url)

    # Step 3: Start local server to catch the callback
    _server = HTTPServer(("localhost", REDIRECT_PORT), CallbackHandler)
    print(f"   Waiting for callback on port {REDIRECT_PORT}...")
    _server.serve_forever()

    if not _auth_code:
        print("Error: No authorization code received.")
        sys.exit(1)

    # Step 4: Exchange code for tokens
    print("\n3. Exchanging code for tokens...")
    token_response = client.exchange_code_for_token(
        client_id=int(client_id),
        client_secret=client_secret,
        code=_auth_code,
    )

    tokens = {
        "client_id": int(client_id),
        "client_secret": client_secret,
        "access_token": token_response["access_token"],
        "refresh_token": token_response["refresh_token"],
        "expires_at": token_response["expires_at"],
    }

    TOKENS_PATH.write_text(json.dumps(tokens, indent=2))
    print(f"\n   Tokens saved to {TOKENS_PATH}")
    print("   Done! You can now run: python scripts/strava_sync.py")


if __name__ == "__main__":
    main()
