#!/bin/bash
# Every hour: news. Every 5 hours: reports and events. Mondays, once (or the first time): market history and company accounts too.
set -e; cd "$(dirname "$0")"
mkdir -p raw; week=raw/.week_$(date -u +%G%V)
slow=1; [ "$1" != all ] && [ -n "$(find raw/.slow -mmin -290 2>/dev/null)" ] && slow=0
if [ ! -f "$week" ] || [ ! -f raw/oecd.csv ] || [ ! -d raw/facts ] || [ "$1" = all ]; then
  python3 get_markets.py; python3 get_frames.py; python3 get_facts.py; rm -f raw/.week_*; touch "$week"
elif [ $slow = 1 ]; then
  python3 get_facts.py new  # companies added to the list since the last full download
fi
if [ $slow = 1 ]; then python3 get_reports.py; python3 get_events.py; python3 get_numbers.py; python3 get_rank.py || true; [ -n "$(find raw/.world -mmin -1200 2>/dev/null)" ] || { python3 get_world.py && touch raw/.world || true; }; touch raw/.slow; fi
python3 get_news.py 90
rm -rf raw/news; find raw/news_v2 -name '*.json' -mtime +100 -delete; find raw/econ -name '*.json' -mtime +20 -delete
python3 markets.py > /dev/null; python3 accounts.py > /dev/null; python3 build.py; node top10.js; python3 check.py
