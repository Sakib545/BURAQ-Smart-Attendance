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

# key, first day, last day (inclusive), banner title, banner line, quote
WINDOWS = [
    ("victory", date(2026, 12, 16), date(2026, 12, 17),
     "মহান বিজয় দিবস", "বিজয়ের ৫৫ বছর · সবাইকে বিজয় দিবসের শুভেচ্ছা",
     "এক সাগর রক্তের বিনিময়ে বাংলার স্বাধীনতা আনলে যারা, আমরা তোমাদের ভুলবো না"),
]


def current(today: date | None = None) -> dict | None:
    forced = os.getenv("FESTIVE_FORCE", "").strip().lower()
    if forced == "off":
        return None
    if today is None:
        today = datetime.now(ZoneInfo(os.getenv("TIMEZONE", "Asia/Dhaka"))).date()
    for key, start, end, title, line, quote in WINDOWS:
        if forced == key or (not forced and start <= today <= end):
            return {"key": key, "title": title, "line": line, "quote": quote}
    return None


def flag_svg(size: int = 30) -> Markup:
    """Bangladesh flag: bottle green field, red disc set toward the hoist."""
    h = round(size * 0.6)
    return Markup(
        f"<svg class='festive-flag' width='{size}' height='{h}' viewBox='0 0 50 30' aria-hidden='true'>"
        "<rect width='50' height='30' rx='3' fill='#006a4e'/><circle cx='22.5' cy='15' r='10' fill='#f42a41'/></svg>")


def _memorial_svg() -> str:
    """Simplified Jatiyo Smriti Soudho: seven nested triangular walls, the
    tallest in the middle, with the red sun rising behind them."""
    walls = [(66, 12), (57, 19), (49, 26), (42, 33), (36, 40), (31, 47), (27, 54)]
    lines = "".join(
        f"<path d='M{60 - w} 72 L60 {72 - h} L{60 + w} 72' style='--i:{i}'/>"
        for i, (h, w) in enumerate(walls))
    return ("<svg class='festive-memorial' viewBox='0 0 120 74' aria-hidden='true'>"
            "<circle class='festive-sun' cx='60' cy='34' r='22'/>"
            f"<g class='festive-walls'>{lines}</g>"
            "<path class='festive-ground' d='M0 72.5 H120'/></svg>")


_PETALS = "".join(f"<i style='--p:{p};--d:{(p * 37) % 19 * 0.09:.2f}s'></i>" for p in range(18))

# Petals fall once per browser session, never again on the next page.
_PETAL_JS = ("<script>(function(){try{if(sessionStorage.getItem('festive-petals'))return;"
             "sessionStorage.setItem('festive-petals','1')}catch(e){}"
             "if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;"
             "var d=document.createElement('div');d.className='festive-petals';d.setAttribute('aria-hidden','true');"
             f"d.innerHTML=\"{_PETALS}\";document.body.appendChild(d);"
             "setTimeout(function(){d.remove()},7500)})();</script>")


def banner(theme: dict | None) -> Markup:
    if not theme:
        return Markup("")
    quote = theme.get("quote", "")
    q = f"<q>{quote}</q>" if quote else ""
    return Markup(
        f"{BANNER_CSS}<div class='festive-banner' role='note'>"
        f"<span class='festive-flagpole'>{flag_svg(34)}</span>"
        f"<div class='festive-text'><b>{theme['title']}</b><span>{theme['line']}</span>{q}</div>"
        f"{_memorial_svg()}</div>{_PETAL_JS}")


BANNER_CSS = """<style>
.festive-banner{position:relative;overflow:hidden;display:flex;align-items:center;gap:14px;padding:14px 18px;margin:0 0 18px;
border-radius:18px;color:#fff;isolation:isolate;
background:radial-gradient(120% 160% at 85% 120%,#0b8a64 0%,transparent 55%),linear-gradient(100deg,#006a4e 0%,#00563f 75%);
box-shadow:0 14px 30px -18px rgba(0,80,58,.8);animation:fb-rise .55s cubic-bezier(.22,1,.36,1) both}
.festive-banner::before{content:"";position:absolute;inset:0;z-index:-1;opacity:.12;
background:repeating-linear-gradient(115deg,#fff 0 1px,transparent 1px 22px)}
.festive-text{position:relative;display:grid;gap:1px;min-width:0;flex:1}
.festive-text b{font-size:19px;font-weight:600;letter-spacing:-.01em}
.festive-text span{font-size:13.5px;color:#d4efe4}
.festive-text q{font-size:13px;color:#ffd5da;margin-top:3px;font-style:italic;quotes:"\201C" "\201D"}
.festive-flagpole{position:relative;padding-left:5px;flex:0 0 auto}
.festive-flagpole::before{content:"";position:absolute;left:0;top:-4px;bottom:-14px;width:2.5px;border-radius:2px;background:#e9f3ee}
.festive-flag{display:block;border-radius:2px;transform-origin:left center;animation:fb-flutter 3.2s ease-in-out infinite;
box-shadow:0 0 0 1px rgba(255,255,255,.35)}
.festive-memorial{position:relative;flex:0 0 auto;width:150px;height:92px;margin:-14px -6px -16px 0}
.festive-sun{fill:#f42a41;transform-origin:60px 34px;animation:fb-sun 1.4s cubic-bezier(.22,1,.36,1) both .1s;
filter:drop-shadow(0 0 10px rgba(244,42,65,.55))}
.festive-walls path{fill:none;stroke:#fff;stroke-width:1.5;stroke-linejoin:round;stroke-dasharray:160;stroke-dashoffset:160;
animation:fb-draw 1.1s ease-out forwards;animation-delay:calc(.35s + var(--i) * .08s);opacity:.92}
.festive-ground{stroke:rgba(255,255,255,.5);stroke-width:1}
@keyframes fb-rise{from{opacity:0;transform:translateY(10px)}}
@keyframes fb-sun{from{transform:translateY(26px) scale(.7);opacity:0}}
@keyframes fb-draw{to{stroke-dashoffset:0}}
@keyframes fb-flutter{0%,100%{transform:perspective(80px) rotateY(0) skewY(0)}50%{transform:perspective(80px) rotateY(-14deg) skewY(2deg)}}
.festive-petals{position:fixed;inset:0;pointer-events:none;z-index:120;overflow:hidden}
.festive-petals i{position:absolute;top:-24px;left:calc(var(--p) * 5.6% + 1%);width:11px;height:14px;border-radius:70% 0 70% 0;
background:#f42a41;opacity:0;animation:fb-fall 5.2s cubic-bezier(.3,.5,.5,1) forwards;
animation-delay:var(--d)}
.festive-petals i:nth-child(3n){background:#006a4e;width:9px;height:12px}
.festive-petals i:nth-child(4n){animation-duration:6.2s}
@keyframes fb-fall{0%{opacity:0;transform:translate(0,0) rotate(0)}10%{opacity:.95}
100%{opacity:0;transform:translate(calc(var(--p) * 3px - 26px),105vh) rotate(calc(var(--p) * 47deg + 200deg))}}
@media(max-width:620px){.festive-memorial{width:104px;height:66px;margin-right:-10px}.festive-text q{display:none}.festive-text b{font-size:17px}}
@media(prefers-reduced-motion:reduce){.festive-banner,.festive-sun,.festive-flag,.festive-walls path{animation:none!important}
.festive-walls path{stroke-dashoffset:0}}
@media print{.festive-banner,.festive-petals{display:none!important}}
</style>"""


# Styles for pages that do not use the main stylesheet (employee portal,
# WhatsApp location page). The main app styles live in static/css/app.css.
STANDALONE_CSS = """<style>
body.festive-victory{border-top:4px solid #f42a41;--forest:#00553f;--forest-2:#006a4e}
.festive-wrap{padding:14px 16px 0;background:var(--forest,#0E3B2E)}
.festive-wrap .festive-banner{max-width:560px;margin:0 auto}
</style>"""
