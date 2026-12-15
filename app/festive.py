"""Short-lived celebration themes.

A theme switches itself on for the dates in WINDOWS (Asia/Dhaka) and off
again afterwards, with no deploy needed either way. Only colours, a banner
and small decorations change; no page, data or permission is touched.

FESTIVE_FORCE=<key> (or "off") overrides the calendar, for previews.
"""
from __future__ import annotations

import os
from datetime import date, datetime
from zoneinfo import ZoneInfo

from markupsafe import Markup

# key, first day, last day (inclusive), banner title, banner line
WINDOWS = [
    ("victory", date(2026, 12, 16), date(2026, 12, 17),
     "মহান বিজয় দিবস", "বিজয়ের ৫৫ বছর · সবাইকে বিজয় দিবসের শুভেচ্ছা"),
]


def current(today: date | None = None) -> dict | None:
    forced = os.getenv("FESTIVE_FORCE", "").strip().lower()
    if forced == "off":
        return None
    if today is None:
        today = datetime.now(ZoneInfo(os.getenv("TIMEZONE", "Asia/Dhaka"))).date()
    for key, start, end, title, line in WINDOWS:
        if forced == key or (not forced and start <= today <= end):
            return {"key": key, "title": title, "line": line}
    return None


def flag_svg(size: int = 30) -> Markup:
    """Bangladesh flag: bottle green field, red disc set toward the hoist."""
    h = round(size * 0.6)
    return Markup(
        f"<svg class='festive-flag' width='{size}' height='{h}' viewBox='0 0 50 30' aria-hidden='true'>"
        "<rect width='50' height='30' rx='3' fill='#006a4e'/><circle cx='22.5' cy='15' r='10' fill='#f42a41'/></svg>")


def banner(theme: dict | None) -> Markup:
    if not theme:
        return Markup("")
    return Markup(
        f"<div class='festive-banner' role='note'>{flag_svg()}"
        f"<div><b>{theme['title']}</b><span>{theme['line']}</span></div></div>")


# Styles for pages that do not use the main stylesheet (employee portal,
# WhatsApp location page). The main app styles live in static/css/app.css.
STANDALONE_CSS = """<style>
.festive-banner{display:flex;align-items:center;gap:12px;margin:0 auto 14px;padding:10px 14px;max-width:560px;
border-radius:16px;background:linear-gradient(100deg,#006a4e,#0b5a43);color:#fff;font-family:inherit;
box-shadow:0 10px 24px -12px rgba(0,106,78,.7);position:relative;overflow:hidden}
.festive-banner::after{content:"";position:absolute;right:-18px;top:-18px;width:76px;height:76px;border-radius:50%;background:#f42a41;opacity:.9}
.festive-banner div{position:relative;z-index:1;display:grid;line-height:1.3}.festive-banner b{font-size:16px}
.festive-banner span{font-size:13px;color:#d4efe4}.festive-flag{flex:0 0 auto;border-radius:3px;box-shadow:0 0 0 1.5px rgba(255,255,255,.55);position:relative;z-index:1}
body.festive-victory{border-top:4px solid #f42a41;--forest:#00553f;--forest-2:#006a4e}
.festive-wrap{padding:14px 16px 0;background:var(--forest,#0E3B2E)}
.festive-wrap .festive-banner{margin-bottom:0;background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}
</style>"""
