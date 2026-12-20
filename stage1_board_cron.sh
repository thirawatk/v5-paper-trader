#!/bin/bash
# Stage-1 board build — feeds the daily 3-expert pass.
# Always prints (a table, or an explicit "no signals" line) so the agent step never
# gets suppressed by an empty stdout.
cd /root/.hermes/profiles/trader/scripts || exit 1
/usr/local/lib/hermes-agent/venv/bin/python3 stage1_board.py 2>&1
