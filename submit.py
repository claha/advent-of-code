#!/usr/bin/env python
"""Submit an Advent Of Code answer."""

import argparse
import datetime
import html
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# Parse arguments
parser = argparse.ArgumentParser()
parser.add_argument("part", type=int, choices=(1, 2), help="part number (1 or 2)")
parser.add_argument("answer", help="answer to submit")
parser.add_argument("day", type=int, nargs="?", help="day (default: today)")
parser.add_argument("year", type=int, nargs="?", help="year (default: current year)")
args = parser.parse_args()

# Setup default values to today if not specified
today = datetime.datetime.now(tz=datetime.UTC)
if args.year is None:
    args.year = today.year
if args.day is None:
    args.day = today.day

# Read token from file and create cookies
token_path = Path(__file__).resolve().parent / ".token"
with token_path.open() as f:
    token = f.read().strip()

# Create url and form data from arguments
url = f"https://adventofcode.com/{args.year}/day/{args.day}/answer"
data = urllib.parse.urlencode({"level": args.part, "answer": args.answer}).encode()
req = urllib.request.Request(  # noqa: S310
    url,
    data=data,
    headers={
        "Cookie": f"session={token}",
        "Content-Type": "application/x-www-form-urlencoded",
    },
)

# Submit answer and print the response message
try:
    with urllib.request.urlopen(req, timeout=10) as response:  # noqa: S310
        page = response.read().decode()
except urllib.error.HTTPError as error:
    page = error.read().decode()

match = re.search(r"<article>(.*?)</article>", page, re.DOTALL)
if match:
    message = re.sub(r"<[^>]+>", "", match.group(1))
    print(html.unescape(message).strip())
else:
    print(page)
