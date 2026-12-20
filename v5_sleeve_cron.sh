#!/bin/bash
# V5 signal sleeve — fill, expire or manage injected buy-stop orders.
# Alert-only: prints nothing unless a fill, exit or expiry actually happens.
cd /root/.hermes/profiles/trader/scripts || exit 1

OUT=$(/usr/local/lib/hermes-agent/venv/bin/python3 v5_paper_trader.py \
  --inject v5_inject_current.json \
  --state v5_paper_state_x.json \
  --log v5_paper_trades_x.csv \
  --report v5_paper_report_x.md 2>/dev/null)

EVENTS=$(printf '%s\n' "$OUT" | grep -E '🎯|🟢|🔴|⏰' || true)
[ -z "$EVENTS" ] && exit 0

printf '📊 V5 Signal Sleeve — %s\n%s\n' "$(TZ=Asia/Bangkok date '+%Y-%m-%d %H:%M ICT')" "$EVENTS"
