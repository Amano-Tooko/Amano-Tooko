"""Refresh public profile counters, keeping traffic dated when no token is configured."""
import datetime as dt
import json
import os
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import Request, urlopen

packages = ("dsh-quest-service", "dsh-go-quest", "dsh-quest-verifier")
repo = "https://api.github.com/repos/Amano-Tooko/cae-lanes"
readme = Path("README.md")
body = readme.read_bytes().decode()


def fetch(url, token=None):
    req = Request(url, headers={"User-Agent": "Amano-Tooko-profile"})
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urlopen(req, timeout=25) as res:
        return json.load(res)


def count(value):
    if type(value) is not int or value < 0:
        raise ValueError("Invalid counter")
    return value


def badge(alt, label, value, color):
    global body
    url = "https://img.shields.io/badge/" + "-".join(
        quote(s, safe="") for s in (label, value, color))
    body, n = re.subn(f'<img alt="{alt}" src="[^"]+">', f'<img alt="{alt}" src="{url}">', body)
    if n != 1:
        raise ValueError(alt)


data = fetch("https://api.npmjs.org/downloads/point/last-month/" + ",".join(packages))
dates = set()
total = 0
for name in packages:
    row = data[name]
    if row["package"] != name:
        raise ValueError(name)
    dates.add((row["start"], row["end"]))
    total += count(row["downloads"])
if len(dates) != 1:
    raise ValueError("npm date mismatch")
start, end = map(dt.date.fromisoformat, dates.pop())
if (end - start).days != 29:
    raise ValueError("Expected 30 days")
badge("Quest npm downloads", "npm · 3 packages", f"{total:,}/30d", "brightgreen")

apks = {}
for page in range(1, 101):
    releases = fetch(f"{repo}/releases?per_page=100&page={page}")
    for release in releases:
        for asset in release["assets"]:
            if asset["name"].lower().endswith(".apk"):
                apks[asset["id"]] = count(asset["download_count"])
    if len(releases) < 100:
        break
else:
    raise ValueError("Incomplete releases")
if not apks:
    raise ValueError("Missing APKs")
badge("Android APK downloads", "APK downloads", f"{sum(apks.values()):,}", "00897b")

if token := os.getenv("CAE_TRAFFIC_TOKEN"):
    traffic = fetch(repo + "/traffic/clones", token)
    days = [dt.date.fromisoformat(r["timestamp"][:10]) for r in traffic["clones"]]
    if len(days) != 14 or (max(days) - min(days)).days != 13:
        raise ValueError("Incomplete traffic dates")
    badge("CAE Git clones", f"Clones · {min(days):%Y/%m/%d}–{max(days):%m/%d}",
          f"{count(traffic['count']):,}", "blue")
readme.write_bytes(body.encode())
