"""Stamp one new build id into index.html and version.json.

Run before every commit that touches index.html or data.js:  python release.py
"""
import datetime
import json
import pathlib
import re

here = pathlib.Path(__file__).resolve().parent
build = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S")
page = (here / "index.html").read_text(encoding="utf-8")
page, a = re.subn(r"const BUILD='[^']*'", f"const BUILD='{build}'", page)
page, b = re.subn(r"data\.js\?v=[^\"']*", f"data.js?v={build}", page)
if (a, b) != (1, 1):
    raise SystemExit(f"Expected one build id and one data.js link, found {a} and {b}. Nothing written.")
(here / "index.html").write_text(page, encoding="utf-8", newline="\n")
(here / "version.json").write_text(json.dumps({"build": build}) + "\n", encoding="utf-8", newline="\n")
print("Stamped build", build)
