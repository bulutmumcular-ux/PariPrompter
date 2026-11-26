#!/usr/bin/env python3
"""prompter.html + fonts/ -> tek başına çalışan PariPrompter.html (yazı tipleri dosyanın içinde).

Kullanım: python3 build.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "prompter.html"
OUT = ROOT / "PariPrompter.html"


def inline_font(match):
    path = ROOT / match.group(1)
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return 'url("data:font/woff2;base64,' + data + '")'


html = SRC.read_text(encoding="utf-8")
html, count = re.subn(r'url\("(fonts/[^"]+\.woff2)"\)', inline_font, html)
if count == 0:
    raise SystemExit("prompter.html içinde fonts/ bağlantısı bulunamadı")
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {count} yazı tipi gömüldü, {OUT.stat().st_size // 1024} KB")
