"""Logged-in TradingView client shared by the trader scripts.

`tvDatafeed`'s own login posts without a User-Agent, so TradingView answers
with an error payload instead of a user object and the library silently falls
back to nologin. This module fetches the auth token with browser headers and
injects it into a nologin client, which is all the library needs.

Credentials come from TV_USERNAME / TV_PASSWORD in the environment or the
profile .env. Without them the client still works, just unauthenticated.
"""
from __future__ import annotations

import logging
import os
import threading
from pathlib import Path

ENV_FILE = Path(os.getenv("HERMES_TRADER_ENV", "/root/.hermes/profiles/trader/.env"))
LOGIN_URL = "https://www.tradingview.com/accounts/signin/"
LOGIN_HEADERS = {
    "Referer": "https://www.tradingview.com",
    "Origin": "https://www.tradingview.com",
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
}
LOGIN_TIMEOUT_SECONDS = 20

_token_lock = threading.Lock()
_token_cache: dict[str, str | None] = {}
_client_local = threading.local()


def _parse_env_file() -> dict[str, str]:
    """KEY=VALUE pairs from the profile .env, ignoring comments and blanks."""
    if not ENV_FILE.exists():
        return {}
    values: dict[str, str] = {}
    for line in ENV_FILE.read_text().splitlines():
        entry = line.strip()
        if not entry or entry.startswith("#") or "=" not in entry:
            continue
        key, value = entry.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def credentials() -> tuple[str | None, str | None]:
    """(username, password); environment wins over the .env file."""
    env_values = _parse_env_file()
    username = os.getenv("TV_USERNAME") or env_values.get("TV_USERNAME")
    password = os.getenv("TV_PASSWORD") or env_values.get("TV_PASSWORD")
    return username, password


def _request_token(username: str | None, password: str | None) -> str | None:
    """POST the TradingView sign-in form and return its auth token."""
    if not (username and password):
        return None
    import requests

    try:
        response = requests.post(
            LOGIN_URL,
            data={"username": username, "password": password, "remember": "on"},
            headers=LOGIN_HEADERS,
            timeout=LOGIN_TIMEOUT_SECONDS,
        )
        return (response.json().get("user") or {}).get("auth_token")
    except Exception:
        return None


def login_enabled() -> bool:
    """True only when TV_LOGIN is set to a truthy value.

    Off by default: nologin already returns the full 5,000-bar history
    (daily and intraday), so a free login adds no data, while TradingView
    answers repeated scripted sign-ins with a reCAPTCHA challenge.
    """
    flag = os.getenv("TV_LOGIN") or _parse_env_file().get("TV_LOGIN", "")
    return flag.strip().lower() in {"1", "true", "yes", "on"}


def login_token() -> str | None:
    """Auth token, requested at most once per process, only when opted in."""
    if not login_enabled():
        return None
    with _token_lock:
        if "token" not in _token_cache:
            _token_cache["token"] = _request_token(*credentials())
        return _token_cache["token"]


def get_client():
    """One TvDatafeed client per thread, logged in when credentials exist."""
    client = getattr(_client_local, "client", None)
    if client is not None:
        return client

    from tvDatafeed import TvDatafeed

    logging.getLogger("tvDatafeed").setLevel(logging.ERROR)
    client = TvDatafeed()
    token = login_token()
    if token:
        client.token = token
    _client_local.client = client
    return client
