#!/bin/bash
# NASDAQ 100 Monitor — wrapper for Hermes cron
cd /root/.hermes/profiles/trader/scripts
/usr/local/lib/hermes-agent/venv/bin/python3 us_stocks_monitor.py --universe=/root/.hermes/profiles/trader/scripts/nasdaq100_universe.txt 2>&1
