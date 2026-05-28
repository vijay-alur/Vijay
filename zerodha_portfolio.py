"""Fetch Zerodha portfolio holdings using Kite Connect.

Usage:
  1. Install dependencies: pip install -r requirements.txt
  2. Set environment variables:
       ZERODHA_API_KEY
       ZERODHA_API_SECRET
       ZERODHA_ACCESS_TOKEN (optional; if missing, use a request token login flow)
  3. Run:
       python zerodha_portfolio.py
"""

import json
import os
import sys
from typing import Any, Dict, List

try:
    from kiteconnect import KiteConnect
except ImportError as exc:
    raise ImportError(
        "kiteconnect is required. Install with 'pip install kiteconnect' or use requirements.txt"
    ) from exc


def get_env(name: str, required: bool = True) -> str:
    value = os.environ.get(name, "")
    if required and not value:
        raise EnvironmentError(f"Environment variable {name} is required")
    return value


def create_client(api_key: str, api_secret: str, access_token: str | None = None) -> KiteConnect:
    kite = KiteConnect(api_key=api_key)
    if access_token:
        kite.set_access_token(access_token)
    return kite


def print_login_instructions(kite: KiteConnect) -> None:
    print("No access token found. Use the following login URL to generate a request token:")
    print(kite.login_url())
    print()
    print("1) Open the URL in a browser and complete login.")
    print("2) Copy the request_token from the redirect URL.")
    print("3) Exchange request_token for an access token with KiteConnect.generate_session().")


def fetch_holdings(kite: KiteConnect) -> List[Dict[str, Any]]:
    holdings = kite.holdings()
    return holdings


def save_portfolio(holdings: List[Dict[str, Any]], filename: str = "zerodha_portfolio.json") -> None:
    with open(filename, "w", encoding="utf-8") as fp:
        json.dump(holdings, fp, indent=2)
    print(f"Saved portfolio holdings to {filename}")


def main() -> int:
    try:
        api_key = get_env("ZERODHA_API_KEY")
        api_secret = get_env("ZERODHA_API_SECRET")
    except EnvironmentError as exc:
        print(exc, file=sys.stderr)
        return 1

    access_token = os.environ.get("ZERODHA_ACCESS_TOKEN")
    kite = create_client(api_key, api_secret, access_token)

    if not access_token:
        print_login_instructions(kite)
        return 0

    try:
        holdings = fetch_holdings(kite)
    except Exception as exc:
        print(f"Error fetching holdings: {exc}", file=sys.stderr)
        return 1

    print("Zerodha portfolio holdings:")
    print(json.dumps(holdings, indent=2))
    save_portfolio(holdings)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
