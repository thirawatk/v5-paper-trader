#!/bin/bash
# Stock MACD Monitor — wrapper for Hermes cron
# Runs the Python MACD monitor script
cd /root/.hermes/profiles/trader/scripts
/usr/local/lib/hermes-agent/venv/bin/python3 stock_macd_monitor.py
