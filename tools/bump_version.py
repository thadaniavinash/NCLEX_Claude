"""Stamp a fresh cache-busting version on every script and stylesheet in index.html.

Browsers cache style.css, cases-data.js and js/*.js. index.html loads them as
`file?v=<version>`; changing the version makes every visitor fetch the new files.
Run after changing any of them:  python3 tools/bump_version.py
"""
import datetime
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index.html", os.path.join("ehr", "index.html")]  # the practice site and the simulated EHR

version = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S")
for page in PAGES:
    path = os.path.join(ROOT, page)
    html = open(path, encoding="utf-8").read()
    updated, count = re.subn(r'((?:src|href)="[^"?]+\.(?:js|css))\?v=[^"]*"', rf'\1?v={version}"', html)
    open(path, "w", encoding="utf-8").write(updated)
    print(f"Stamped version {version} on {count} files in {page}")
