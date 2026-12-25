#!/bin/bash
# Every day: news. Mondays (or the first time): market history and company accounts too.
set -e; cd "$(dirname "$0")"
if [ "$(date -u +%u)" = 1 ] || [ ! -f raw/oecd.csv ] || [ ! -d raw/facts ] || [ "$1" = all ]; then
  python3 get_markets.py; python3 get_frames.py; python3 get_facts.py
else
  python3 get_facts.py new  # companies added to the list since the last full download
fi
python3 get_reports.py
python3 get_events.py
python3 get_news.py 90
rm -rf raw/news; find raw/news_v2 -name '*.json' -mtime +100 -delete; find raw/econ -name '*.json' -mtime +20 -delete
python3 markets.py > /dev/null; python3 accounts.py > /dev/null; python3 build.py; python3 check.py
