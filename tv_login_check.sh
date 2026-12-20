#!/bin/bash
# One-shot TradingView login check for us_stocks_monitor.py.
# Uses the Hermes venv python (bare python3 lacks tvDatafeed/requests).
cd /root/.hermes/profiles/trader/scripts || exit 1
exec /usr/local/lib/hermes-agent/venv/bin/python3 us_stocks_monitor.py --tv-login 2>&1
