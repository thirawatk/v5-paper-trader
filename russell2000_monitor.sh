#!/bin/bash
# Russell 2000 Monitor — wrapper for Hermes cron
cd /root/.hermes/profiles/trader/scripts
/usr/local/lib/hermes-agent/venv/bin/python3 us_stocks_monitor.py --universe=/root/.hermes/profiles/trader/scripts/russell2000_universe.txt 2>&1
