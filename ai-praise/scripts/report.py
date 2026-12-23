"""Offline renderer for one standalone AI Quit skill. Keep all three copies identical."""
from datetime import date
from html import escape
import base64
import json
import unicodedata
from pathlib import Path
import re
from string import Template
import sys

PAGE = Path(__file__).resolve().parents[1] / "assets" / "report.html"
FIELDS = {"lang", "title", "headline", "role", "story", "decision", "note", "stamp", "scene"}
# Hong Kong Observatory, first day of lunar month 1. No guesses outside coverage.
# https://www.hko.gov.hk/en/gts/time/conversion.htm
SPRING = {
    2026: (2, 17), 2027: (2, 6), 2028: (1, 26), 2029: (2, 13), 2030: (2, 3),
    2031: (1, 23), 2032: (2, 11), 2033: (1, 31), 2034: (2, 19), 2035: (2, 8),
}
ICONS = {
    "christmas": '<path fill="#266550" d="M22 3L10 20h6L5 33h34L28 20h6z"/><path stroke="#a9653b" stroke-width="5" d="M22 33v7"/><path fill="#ec9528" d="M22 0l2 5 6 1-4 4 1 6-5-3-5 3 1-6-4-4 6-1z"/><circle cx="18" cy="25" r="3" fill="#ffda73"/><circle cx="26" cy="20" r="3" fill="#ff7056"/>',
    "new-year": '<circle cx="22" cy="22" r="18" stroke="currentColor" stroke-width="3" fill="#ffdc71"/><path d="M22 8v14L11 12M22 33v4M35 22h3M7 22h3" stroke="#1c2d42" stroke-width="3" fill="none"/>',
    "spring-festival": '<path stroke="#bd3321" stroke-width="3" d="M22 0v44M18 35v7m8-7v7"/><rect x="14" y="4" width="16" height="31" rx="3" fill="#ffbb47"/><ellipse cx="22" cy="19.5" rx="19" ry="13" fill="#dc3926"/><ellipse cx="22" cy="19.5" rx="10" ry="13" stroke="#ffcb62" fill="none"/>',
}


FOIL = """
footer strong,.total strong{
 color:#231a42;border:2px solid #48306c;
 background:linear-gradient(115deg,#adf8ed,#dadbff 17%,#ffcdf7 28%,#fff1a9 40%,#a9e7ff 50%,#f0ccff 60%,#fff 67%,#affce3 74%,#ffc1e6 84%,#c3cbff);
 background-size:220% 100%;box-shadow:inset 0 0 0 2px #fff9,2px 3px 0 #32224d;
}
@media screen and (prefers-reduced-motion:no-preference){
 footer strong,.total strong{animation:foil-glint 1.65s 1s ease-out 2 alternate}
 @keyframes foil-glint{to{background-position:100% 0}}
}
"""

PELICAN = """<svg viewBox="0 0 840 408" style="display:block;width:100%" role="img" aria-label="$scene" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="sky" x2="0" y2="1"><stop stop-color="#1b626d"/><stop offset="1" stop-color="#96d7c5"/></linearGradient>
 <g id="ride" stroke="#202a3b" stroke-width="5" stroke-linejoin="round">
  <path d="M0 0h164v25a10 10 0 0 0 0 20v25H0V45a10 10 0 0 0 0-20Z" fill="currentColor"/>
  <path d="M125 0v70" stroke-dasharray="6 6"/>
  <circle cx="35" cy="35" r="17" fill="#ff7945"/><path d="M13 39h45m10-12h45M68 43h27"/>
 </g>
</defs>
<path fill="url(#sky)" d="M0 0h840v408H0z"/>
<circle cx="662" cy="163" r="125" fill="#ffdfa0"/>
<path fill="#22757b" d="M0 256h840v152H0z"/>
<path d="M0 274h280m333 4h173m-127 19h88m-53 23h85m-119 18h126M0 356h200m522 14h118" stroke="#ffd590" stroke-width="6"/>
<g fill="none" stroke="#fff3cd" stroke-width="5" stroke-linecap="round"><path d="M53 101q15-2 24 9 5-13 20-15m-5-29q20-5 31 10 9-14 26-15m587-14v30m-15-15h30"/></g>
<g stroke="#202a3b" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
 <path d="M-10 297q127 29 179-60c18-31-17-72 6-132 25-65 98-78 146-37q31 27 34 75l-50 30q-13 73 81 142l-7 98H41z" fill="#fff7e2"/>
 <path d="M-6 310q153-82 234 45l-49-6 34 39-49-10 23 35H-6" fill="#263c50"/>
 <path d="M203 163q42-24 62-13" fill="none"/>
 <circle cx="274" cy="106" r="24" fill="white"/><circle cx="284" cy="110" r="8" fill="#202a3b"/>
 <path d="M242 62l40-13" fill="none"/>
 <path d="M300 157l410 62q-90 183-289 162-142-18-121-224Z" fill="#ff863f"/>
 <path d="M317 188q180 109 383 35" fill="none"/>
 <path d="M299 131q58-31 141-10l260 77q34 10 13 42l-15-17-399-51q-28-24 0-41Z" fill="#ffcc53"/>
 <path d="M180 243q69 16 120-19l10 27q-59 37-138 22Z" fill="#e44e37"/>
 <path d="M179 262l-52 22 42 6-9 26 52-44" fill="#e44e37"/>
</g>
<g class="boarding">
 <use href="#ride" transform="translate(430 93) rotate(-21)" color="#ffc8c2"/>
 <use href="#ride" transform="translate(464 53) rotate(12)" color="#fff8d5"/>
</g>
</svg>"""
FLIGHT = """
@media screen and (prefers-reduced-motion:no-preference){
 .boarding{animation:delivery .95s .55s cubic-bezier(.25,.9,.42,1.19) backwards}
 @keyframes delivery{from{opacity:0;transform:translateY(110px)}to{opacity:1;transform:translateY(0)}}
}
"""


def candidate(day):
    """Suggest only. The writer can always choose a plain edition."""
    if day.month == 12 and 19 <= day.day <= 25:
        return "christmas"
    if (day.month == 12 and day.day >= 28) or (day.month == 1 and day.day <= 3):
        return "new-year"
    if day.year in SPRING and abs((day - date(day.year, *SPRING[day.year])).days) <= 7:
        return "spring-festival"
    return "none"


# Original, local ID portraits. Each drawing fits the same 280 × 312 photo booth.
PELICAN_ID = """
<path fill="#fff7dd" d="M18 320q5-68 75-104L78 111q-5-60 52-61 55-5 66 50l-9 88-12 41q52 23 65 91Z"/>
<path fill="#284353" d="M17 317q12-71 74-88l48 86 33-87q50 2 71 89"/>
<path fill="#f35537" d="M84 206q45 22 102 4l-3 31-43 2-32 56-9-34-27 6 30-38-20-5Z"/>
<path fill="#ff8e39" d="M135 126l130 11q-14 76-85 65-55-11-45-76Z"/>
<path fill="#ffcd4b" d="M139 103q35-16 120 22l7 20-134-12Z"/>
<circle fill="white" cx="122" cy="92" r="19"/><circle cx="130" cy="94" r="6" fill="#192d3b"/>
<path fill="none" d="M104 60l20-7"/>
<path fill="#224c53" d="M70 80q3-56 54-55 49 0 60 34l-52 5-13-3Z"/>
<path fill="#3a706f" d="M74 68q92-30 139-8l-52 10q-20-7-87 10Z"/>
<path fill="#ffdb6d" stroke="none" d="M118 31l6 8 9-1-5 8 4 7-9-2-8 6 1-10-7-4 8-2Z"/>
<path fill="none" d="M88 75q-43 4-22 73l29 20h44"/>
<rect x="54" y="91" width="33" height="52" rx="15" fill="#325563"/>
<rect x="126" y="159" width="26" height="16" rx="8" fill="#203643"/>
"""
UNIFORM = """
<path d="M24 317q6-104 114-113 98 6 116 113" fill="#294054"/>
<path d="M97 221l43 86 44-86" fill="none" stroke="#ff7356" stroke-width="12"/>
<rect x="118" y="283" width="44" height="34" rx="4" fill="#fff2d1"/>
"""
ROBOT_ID = UNIFORM + """
<path d="M140 89V43" fill="none"/><circle cx="140" cy="37" r="13" fill="#ff6a3d"/>
<rect x="22" y="117" width="237" height="65" rx="20" fill="#37646b"/>
<rect x="38" y="69" width="204" height="161" rx="35" fill="#fff2dc"/>
<rect x="56" y="91" width="168" height="101" rx="24" fill="#233440"/>
<path d="M104 128v24m71-24v24" stroke="#9affcc" stroke-width="13"/>
<path d="M125 165q15 11 30 0" stroke="#9affcc" fill="none"/>
<path d="M165 212h41" stroke="#ff6a3d"/>
"""
LAMP_ID = UNIFORM + """
<circle cx="140" cy="165" r="74" fill="#ffefaa"/>
<path d="M36 150l36-92q68-27 136 0l36 92Z" fill="#355499"/>
<path d="M108 59l-13 82m78-82 12 82" stroke="#547ac9"/>
<path d="M111 170v14m58-14v14" stroke-width="10"/>
<path d="M121 197q19 18 38 0" fill="none"/>
<path d="M60 150v56"/><circle cx="60" cy="211" r="9" fill="#f45438"/>
<path d="M14 86l16 5m213-30 19-15M28 40l11 12" stroke="#fff5ba"/>
"""
TILL_ID = UNIFORM + """
<path fill="#fff9e4" d="M87 105V22l16 9 15-9 21 9 17-9 20 9 15-9v83Z"/>
<path d="M110 48h58m-58 17h33"/>
<rect x="40" y="87" width="200" height="148" rx="24" fill="#ff87ac"/>
<rect x="59" y="109" width="162" height="65" rx="14" fill="#232033"/>
<path d="M101 132v19m56-14h26" stroke="#fff6df" stroke-width="10"/>
<path d="M31 184h218l13 51H18Z" fill="#ffb7c5"/>
<path d="M62 208h15m19 0h15m19 0h15m20 0h15m16 0h18" stroke-width="12"/>
"""
PORTRAITS = {"pelican": PELICAN_ID, "robot": ROBOT_ID, "lamp": LAMP_ID, "till": TILL_ID}
DETAILS = set("employee number portrait intro shift quirk farewell handover object gift ps".split())
LABELS = {
    "zh": ("员工档案", "留给你的", "保存封面图"),
    "en": ("Employee ID", "For you", "Save cover image"),
    "ja": ("社員証", "お渡しするもの", "表紙を保存"),
}
WIDTHS = {"ai-quit": "720px", "ai-praise": "690px", "ai-roast": "590px"}
MARKS = {
    "pelican": """<circle cx="50" cy="50" r="46" stroke="currentColor" stroke-width="4" fill="var(--sheet)"/>
    <circle cx="50" cy="49" r="26" fill="var(--accent)"/>
    <path d="M10 58h80l-9 17H19Z" fill="var(--sheet)"/>
    <path d="M13 56h74M26 65h50M37 74h26" fill="none" stroke="currentColor" stroke-width="4"/>""",
    "robot": """<rect x="6" y="6" width="88" height="88" rx="19" stroke="currentColor" stroke-width="5" fill="var(--sheet)"/>
    <path d="M14 50l28-24v48Zm72 0L58 26v48Z" fill="var(--accent)"/>""",
    "lamp": """<rect x="13" y="4" width="74" height="92" rx="6" fill="#bd3321"/>
    <path d="M13 18q37 45 74 0" fill="none" stroke="#fff0af" stroke-width="4"/>
    <circle cx="50" cy="45" r="16" fill="#ffdc72"/><path fill="#bd3321" d="M44 39h12v12H44Z"/>""",
    "till": """<circle cx="50" cy="50" r="45" fill="var(--sheet)" stroke="currentColor" stroke-width="5"/>
    <path d="M50 12V50L17 31Q27 12 50 12" fill="var(--accent)"/>
    <path d="M50 13V50L18 32" fill="none" stroke="currentColor" stroke-width="5"/>""",
}
PALETTES = {
    "ai-quit": ("#fff7e3", "#182f33", "#b53416", "#ffcb7a", "#fff7e3"),
    "ai-praise": ("#fff9eb", "#152d5e", "#894911", "#ffdf94", "#fff9eb"),
    "ai-roast": ("#fffdf2", "#231f25", "#92103f", "#ffb1ca", "#231f25"),
}


def lines(text, limit):
    """Wrap Latin words and CJK characters for portable, script-free SVG text."""
    line = ""
    used = 0
    for token in re.findall(r"[A-Za-z0-9']{1,13}|.", " ".join(text.split())):
        width = sum(1 if unicodedata.east_asian_width(ch) in "WF" else
                    .9 if ch.isupper() else .61 for ch in token)
        if line and used + width > limit and token not in "，。！？、.,!?」":
            yield line.rstrip()
            line, used = "", 0
        if line or not token.isspace():
            line += token
            used += width
    if line:
        yield line.rstrip()


def poster(data, image, colors):
    """A separate share image with only the public-facing cover copy."""
    sheet, ink, accent, _, _ = colors
    parts = []
    y = 36
    for name, size, color, weight in [
            ("title", 31, ink, 700), ("headline", 68, ink, 900), ("story", 39, ink, 400),
            ("decision", 49, accent, 800), ("note", 39, ink, 500), ("stamp", 33, accent, 800)]:
        if name == "decision":
            w, h = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', image).groups())
            height = round(1080 * h / w)
            y += 26
            parts.append(image.replace("<svg ", f'<svg y="{y}" width="1080" height="{height}" ', 1)
                         .replace('style="display:block;width:100%"', ''))
            y += height + 10
        wrapped = list(lines(data[name], 890 / size))
        if len(wrapped) == 2 and len(wrapped[1]) < len(wrapped[0]) * .45:
            for width in (780, 690, 600, 520):
                attempt = list(lines(data[name], width / size))
                if len(attempt) > 2:
                    break
                wrapped = attempt
                if len(wrapped[1]) >= len(wrapped[0]) * .8:
                    break
        for line in wrapped:
            y += round(size * 1.36)
            parts.append(f'<text x="72" y="{y}" fill="{color}" font-size="{size}" '
                         f'font-weight="{weight}">{escape(line)}</text>')
        y += 24
        if name in ("title", "note"):
            parts.append(f'<path stroke="{ink}" stroke-width="3" d="M72 {y}h936"/>')
            y += 10
    height = y + 38
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{height}" '
            f'viewBox="0 0 1080 {height}" font-family="PingFang SC, Hiragino Sans, Arial, sans-serif">'
            f'<rect width="1080" height="{height}" fill="{sheet}"/>' + "".join(parts) + "</svg>")


def render(data):
    if not isinstance(data, dict) or set(data) - {"season", "style", "avatar"} != FIELDS | DETAILS:
        raise ValueError("Required fields: " + ", ".join(sorted(FIELDS | DETAILS)))
    if not all(isinstance(v, str) and v.strip() for v in data.values()):
        raise ValueError("Each field needs a non-empty string.")
    if not re.fullmatch(r"[a-zA-Z]{2,8}(-[a-zA-Z0-9]{1,8})*", data["lang"]):
        raise ValueError("Invalid language tag.")
    season = data.get("season", "none")
    if season != "none" and season not in ICONS:
        raise ValueError("Unknown season.")
    ornament = ""
    if season != "none":
        ornament = ('<svg aria-hidden="true" width="32" height="32" style="flex:none" '
                    'viewBox="0 0 44 44" xmlns="http://www.w3.org/2000/svg">'
                    + ICONS[season] + '</svg>')
    fields = {key: escape(data[key].strip()) for key in FIELDS | DETAILS}
    page = PAGE.read_text(encoding="utf-8")
    style = data.get("style", "standard")
    if style == "pelican":
        # Replace the illustration before expanding the optional holiday ornament.
        start = page.index("<svg ")
        end = page.index("</svg>", start) + len("</svg>")
        page = page[:start] + PELICAN + page[end:]
        page = page.replace("</style>", FLIGHT + "</style>", 1)
    elif style == "foil":
        page = page.replace("</style>", FOIL + "</style>", 1)
    elif style != "standard":
        raise ValueError("Unknown visual style.")
    edition = PAGE.parents[1].name
    avatar = data.get("avatar", "pelican" if style == "pelican" else "robot")
    if avatar not in PORTRAITS:
        raise ValueError("Unknown portrait.")
    colors = PALETTES[edition]
    badge, closing, save = LABELS.get(data["lang"].lower().split("-")[0], LABELS["en"])
    image = Template(page[page.index("<svg "):page.index("</svg>") + 6]).substitute(fields)
    cover = poster(data, image, colors)
    download = "data:image/svg+xml;base64," + base64.b64encode(cover.encode()).decode("ascii")
    extra = Template(PAGE.with_name("pages.html").read_text(encoding="utf-8")).substitute(
        fields, art=PORTRAITS[avatar], mark=MARKS[avatar], badge=badge, closing=closing, save=save, download=download)
    css, content = extra.split("</style>", 1)
    palette = ":root{--sheet:%s;--print:%s;--accent:%s;--tint:%s;--nav:%s;--width:%s}" % (*colors, WIDTHS[edition])
    first = Template(page).substitute(fields, ornament=ornament)
    return first.replace(
        "</style>", "</style>\n" + css + palette + "</style>", 1
    ).replace("</html>", content + "</html>", 1)


if __name__ == "__main__":
    try:
        if len(sys.argv) == 3 and sys.argv[1] == "--season":
            print(candidate(date.fromisoformat(sys.argv[2])))
        elif len(sys.argv) == 2 and Path(sys.argv[1]).suffix.lower() == ".html":
            page = render(json.load(sys.stdin.buffer))
            with Path(sys.argv[1]).open("x", encoding="utf-8") as out:
                out.write(page)
        else:
            sys.exit("Usage: report.py NEW_FILE.html < story.json | report.py --season YYYY-MM-DD")
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
