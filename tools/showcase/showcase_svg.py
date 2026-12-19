"""SVG helpers for the showcase figures (stdlib only).

Ported from ASRP_Agents_Hierarchy tools/showcase/showcase_svg.py (title 30 px bold, subtitle 16 px muted, 55 px side
margin). Reskinned to the visual system of the public ASRP_Research_Hub (theme structure, rounded dark card, font stack with
DejaVu Sans first) and its palette (theme/arcanum12th-night.json = asrp-dark.json plus four shelf hues). The width estimate below is conservative for DejaVu Sans, the widest face of the stack.

Figure adds what the data figures of this hub need on that canvas: measured text that must fit its box, a check
that no two text boxes overlap and that nothing leaves the frame (the build aborts otherwise), and explicit fill
attributes (no CSS classes) so the instrument sees every colour.
"""
from html import escape

import json
from pathlib import Path

# The school's theme (theme/arcanum12th-night.json) is the ASRP family palette of the public ASRP_Research_Hub
# (theme/asrp-dark.json, the reference, kept next to it): every family colour, font and type size unchanged (checked
# below: the build fails on drift), plus four shelf hues. Self-contained dark canvas: the figures read the same on
# GitHub's light and dark page themes.
FAMILY_THEME = json.loads((Path(__file__).resolve().parent / "theme" / "asrp-dark.json").read_text(encoding="utf-8"))
THEME = json.loads((Path(__file__).resolve().parent / "theme" / "arcanum12th-night.json").read_text(encoding="utf-8"))
_C = THEME["colors"]
_DRIFT = {k: (v, _C.get(k)) for k, v in FAMILY_THEME["colors"].items() if _C.get(k, "").upper() != v.upper()}
if _DRIFT or THEME["fonts"] != FAMILY_THEME["fonts"] or THEME["type_scale"] != FAMILY_THEME["type_scale"]:
    raise SystemExit(f"theme/arcanum12th-night.json left the ASRP family palette (asrp-dark.json): colours {_DRIFT}, "
                     "fonts and type scale must be the family's")
# Semantic names used by the figures. Russian is sky blue ("navy") and English is gold ("amber") wherever a
# figure shows languages, and those two never mark a shelf (shelves use orange, lime and the other hues);
# the other hues are of similar lightness and at least 11 CIEDE2000 apart; colour is never the only signal (every
# shelf and language is also named in a legend and in the figure description).
PALETTE = {
    "bg": _C["bg"], "bg2": _C["bg2"], "panel": _C["panel"], "panel_hi": _C["panel_hi"], "border": _C["border"],
    "ink": _C["text"], "muted": _C["muted"], "line": _C["line"], "accent": _C["accent"], "accent2": _C["accent2"],
    "navy": _C["moon"], "green": _C["verified"], "amber": _C["implemented"], "teal": _C["quartz"],
    "rose": _C["blocked"], "grey": _C["planned"], "violet": _C["accent2"], "sand": _C["sand"],
    "orange": _C["orange"], "lime": _C["lime"],
}
OUTLINE = _C["border"]
FONT = THEME["fonts"]["sans"]    # DejaVu Sans first, then Liberation Sans / Arial / Helvetica: never a serif fallback
MONO = THEME["fonts"]["mono"]
MIN_FONT = 14          # 14 px at 1200 px wide is 9.7 px in the 830 px README column (instrument minimum: 9)
WIDTH = 1200
MARGIN = 55


def char_w(ch):
    """Conservative advance width in em for Noto Sans (wider than the real glyphs, so nothing is clipped)."""
    if ch == " ":
        return 0.28
    if ch in "iljtfrI.,:;|!'()[]·-/":
        return 0.36
    if ch in "–—":
        return 0.62
    if ch in "mwMWЖШЩЮМжшщюмЫы%@":
        return 0.95
    if ch.isdigit():
        return 0.6
    if ch.isupper():
        return 0.72
    if "Ѐ" <= ch <= "ӿ":
        return 0.62
    return 0.6


def text_width(s, size, bold=False):
    return sum(char_w(c) for c in s) * size * (1.06 if bold else 1.0)


def wrap(s, size, maxw, bold=False):
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if text_width(cand, size, bold) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    return lines + ([cur] if cur else [])


def keep_tail(s, longest=12):
    """Typesetting for a wrapped label: the last two words stay together (no short word alone on the last line)."""
    head, sep, tail = s.rpartition(" ")
    return head + "\u00a0" + tail if sep and len(tail) < longest else s


class Figure:
    """The showcase canvas with a heading row (title + subtitle lines), as in flow()."""

    def __init__(self, title, subtitle_lines, desc, lang, height, width=WIDTH):
        self.w, self.h, self.title, self.desc, self.lang = width, height, title, desc, lang
        self.parts, self.boxes = [], []
        self.min_font = getattr(self, "min_font", MIN_FONT)
        self.font = getattr(self, "font", FONT)
        self.text(MARGIN, 52, title, 30, True, maxw=width - 2 * MARGIN)
        for i, line in enumerate(subtitle_lines):
            self.text(MARGIN, 82 + i * 22, line, 16, fill="muted", maxw=width - 2 * MARGIN)

    def text(self, x, y, s, size=16, bold=False, fill="ink", anchor="start", maxw=None):
        if size < self.min_font:
            raise SystemExit(f"svg font below {self.min_font}px: {s!r}")
        w = text_width(s, size, bold)
        if maxw is not None and w > maxw:
            raise SystemExit(f"svg text does not fit ({w:.0f} > {maxw:.0f}px): {s!r}")
        x0 = x - w if anchor == "end" else x - w / 2 if anchor == "middle" else x
        box = (x0, y - size * 0.95, x0 + w, y + size * 0.3, s)
        if box[0] < 0 or box[2] > self.w or box[1] < 0 or box[3] > self.h:
            raise SystemExit(f"svg text outside the canvas: {s!r} {box[:4]}")
        for b in self.boxes:
            if box[0] < b[2] and b[0] < box[2] and box[1] < b[3] and b[1] < box[3]:
                raise SystemExit(f"svg texts overlap: {s!r} and {b[4]!r}")
        self.boxes.append(box)
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        fw = ' font-weight="700"' if bold else ""
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{self.font}" font-size="{size}"{fw}{a} '
                          f'fill="{PALETTE.get(fill, fill)}">{escape(s)}</text>')
        return w

    def rect(self, x, y, w, h, fill, stroke=None, rx=0, dash=None, title=None, sw=1.5):
        st = f' stroke="{PALETTE.get(stroke, stroke)}" stroke-width="{sw}"' if stroke else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        t = f"<title>{escape(title)}</title>" if title else ""
        end = f">{t}</rect>" if t else "/>"
        self.parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
                          f'fill="{PALETTE.get(fill, fill)}"{st}{da}{end}')

    def line(self, x1, y1, x2, y2, color="line", width=1.5):
        self.parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                          f'stroke="{PALETTE.get(color, color)}" stroke-width="{width}"/>')

    def render(self, generator):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-labelledby="t d" xml:lang="{self.lang}">\n'
                f"<!-- Generated by {generator}; do not edit. -->\n"
                f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>\n'
                f'<rect width="{self.w}" height="{self.h}" rx="18" fill="{PALETTE["bg"]}"/>\n'
                + "\n".join(self.parts) + "\n</svg>\n")


# ------------------------------------------------------------------ phone canvas

PHONE_WIDTH = 480      # the portrait twin's canvas; shown about 358-390 px wide on a phone
PHONE_MARGIN = 24
PHONE_MIN_FONT = 15    # 15 units at 480 wide is 12.2 px at 390 px and 11.2 px in a 358 px column
PHONE_FONT = FONT


class PhoneFigure(Figure):
    """The same canvas drawn for a narrow screen: 480 wide, 24 px margins, the title and subtitle wrapped onto as many
    lines as they need, text never below PHONE_MIN_FONT. The height is set at the end (fit()), once the layout below
    the heading is known; text that would fall outside the final frame aborts the build, as on the desktop canvas."""

    TITLE, SUB = 24, 15

    def __init__(self, title, subtitles, desc, lang):
        self.min_font, self.font = PHONE_MIN_FONT, PHONE_FONT
        self.w, self.h, self.title, self.desc, self.lang = PHONE_WIDTH, 10 ** 6, title, desc, lang
        self.parts, self.boxes = [], []
        inner = PHONE_WIDTH - 2 * PHONE_MARGIN
        y = 40
        for line in wrap(title, self.TITLE, inner, True):
            self.text(PHONE_MARGIN, y, line, self.TITLE, True, maxw=inner)
            y += 31
        y += 2
        for sub in subtitles:
            for line in wrap(sub, self.SUB, inner):
                self.text(PHONE_MARGIN, y, line, self.SUB, fill="muted", maxw=inner)
                y += 21
        self.top = y + 14

    def fit(self, bottom, pad=20):
        self.h = int(bottom + pad)
        low = max((b[3] for b in self.boxes), default=0)
        if low > self.h:
            raise SystemExit(f"phone svg text below the frame ({low:.0f} > {self.h})")
        return self


def flow(title, subtitle, boxes, legend, note, width=1200):
    """boxes: list of (colour, heading, detail, dashed_arrow_to_next). As in the hierarchy; font Noto Sans."""
    bh, gap, top = 78, 34, 110
    height = top + len(boxes) * (bh + gap) + 120
    f = f'font-family="{FONT}"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="t d">',
           f'<title id="t">{escape(title)}</title><desc id="d">{escape(subtitle)}</desc>',
           '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0 0L10 5L0 10z" fill="#4f6482"/></marker></defs>',
           f'<rect width="{width}" height="{height}" fill="{PALETTE["bg"]}"/>',
           f'<text x="55" y="52" {f} font-size="30" font-weight="700" fill="{PALETTE["ink"]}">{escape(title)}</text>',
           f'<text x="55" y="82" {f} font-size="16" fill="{PALETTE["muted"]}">{escape(subtitle)}</text>']
    y = top
    for i, (col, head, detail, dashed) in enumerate(boxes):
        out.append(f'<rect x="55" y="{y}" width="{width-110}" height="{bh}" rx="14" fill="{PALETTE[col]}" stroke="{OUTLINE}" stroke-width="2"/>')
        out.append(f'<text x="77" y="{y+32}" {f} font-size="19" font-weight="700" fill="{PALETTE["ink"]}">{escape(head)}</text>')
        out.append(f'<text x="77" y="{y+58}" {f} font-size="15" fill="{PALETTE["muted"]}">{escape(detail)}</text>')
        if i < len(boxes) - 1:
            d = ' stroke-dasharray="6 5"' if dashed else ""
            out.append(f'<line x1="{width//2}" y1="{y+bh}" x2="{width//2}" y2="{y+bh+gap-2}" stroke="{PALETTE["line"]}" stroke-width="2.5"{d} marker-end="url(#a)"/>')
        y += bh + gap
    for k, line in enumerate(legend + [note]):
        out.append(f'<text x="55" y="{y+8+k*22}" {f} font-size="14" fill="{PALETTE["muted"]}">{escape(line)}</text>')
    out.append("</svg>\n")
    return "\n".join(out)
