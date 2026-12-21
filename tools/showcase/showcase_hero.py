"""Hero banner (desktop + phone twin) and the navigation icons of the README, in the school's own theme.

Concept (2026-12-19, art direction for the school inside the ASRP family): "the reading wheel". The family grammar is
kept from the public ASRP_Research_Hub's banner (tools/build_visuals.py, hero(), hero_mobile(), _icon(), icons();
commit ead5091; MIT License, Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC: "Permission is hereby
granted, free of charge, ... The above copyright notice and this permission notice shall be included in all copies or
substantial portions of the Software."): a self-contained dark card, a figure drawn from the registry's own data, a
title column with four numbers, a phone twin with the same content. The colours are the family's
(theme/arcanum12th-night.json = asrp-dark.json plus four shelf hues); what is the school's own is the picture. The hub
draws its studies as a network; the school's library is drawn as a dial of twelve divisions (the school's name holds a
twelve) with one pair of rays per text, grouped in sectors by shelf: the sky-blue ray is the Russian text, the gold ray
the English one, and a ray's length is the number of words in that language; a missing ray means the text does not
exist in that language. The XII at the centre is a numeral, not a symbol of any teaching; the wheel shows what is in
the library, not that anything in it is true.

Numbers come from tools/showcase/showcase_facts.py; text is placed with the measured, overlap-checked canvas of
showcase_svg.py (the build aborts on overlap or on text outside the frame); the banner is static (no SMIL), so the
phone twin and the desktop figure carry the same content.
"""
from __future__ import annotations

import math
import re
from html import escape

import showcase_svg as S
from showcase_svg import PALETTE, Figure, wrap

W = 1000          # as the hub's banner: at GitHub's ~830 px column, 14-unit text is drawn at 11.6 px
RU_C, EN_C = "navy", "amber"     # sky blue and gold, as in every other figure of this hub
GAP = 2.4         # empty slots between two shelves on the wheel, in units of one text

T = {
    "en": {"kicker": "ARCANUM12TH SCHOOL · FREE PUBLIC TEXTS", "title": "Documents Hub",
           "sub": "The school's lectures, essays, memoirs and articles as plain Markdown, in the languages they were "
                  "published in.",
           "chips": lambda c: [(str(c["texts"]), "texts"), (str(c["shelves"]), "shelves"),
                               (str(c["both"]), "in RU and EN"),
                               (f"{c['first_year']}–{c['last_year']}", "years published")],
           "legend": lambda mw: f"One pair of rays per text, grouped by shelf (violet arcs); no ray: no text in that language; longest ray: {mw:,} words.",
           "desc_key": "The texts are drawn as a wheel, one pair of rays per text, grouped by shelf (violet arcs); "
                       "the twelve rim marks and beads are ornament, not a time scale: the sky-blue ray is the Russian text, the gold ray the English one, a missing ray means no "
                       "text in that language; ray length: words.",
           "key_ru": "Russian", "key_en": "English",
           "lead": "Arcanum12th school, Documents Hub",
           "shelf": lambda name, n, both: f"{name}: {n} {'text' if n == 1 else 'texts'}, {both} in Russian and English"},
    "ru": {"kicker": "ШКОЛА ARCANUM12TH · ОТКРЫТЫЕ ТЕКСТЫ", "title": "Хаб документов",
           "sub": "Лекции, эссе, воспоминания и статьи школы в виде обычного Markdown, на тех языках, на которых они "
                  "вышли.",
           "chips": lambda c: [(str(c["texts"]), "текстов"), (str(c["shelves"]), "полок"),
                               (str(c["both"]), "на двух языках"),
                               (f"{c['first_year']}–{c['last_year']}", "годы публикации")],
           "legend": lambda mw: f"Пара лучей\u00a0— один текст; лучи сгруппированы по полкам (фиолетовые дуги); луча нет\u00a0— нет текста на этом языке; самый длинный луч\u00a0— {mw:,} слов.".replace(",", "\u00a0"),
           "desc_key": "Тексты нарисованы колесом, одна пара лучей на текст, по полкам (фиолетовые дуги); двенадцать "
                       "меток обода и бусин — украшение, а не шкала времени: голубой луч — текст на русском, золотой — на английском, луча нет — нет текста на этом языке; длина "
                       "луча — число слов.",
           "key_ru": "Русский", "key_en": "Английский",
           "lead": "Школа Arcanum12th, хаб документов",
           "shelf": lambda name, n, both: f"{name}: текстов {n}, на русском и английском {both}"},
}


def _card(w, h, r=18):
    """The card's rounded outline as a path: the gradient layers are paths, so the contrast check of audit_svg measures
    every text against the solid night rect below them (the glow only lightens it to panel_hi, which passes too)."""
    return (f"M{r} 0 H{w - r} A{r} {r} 0 0 1 {w} {r} V{h - r} A{r} {r} 0 0 1 {w - r} {h} H{r} "
            f"A{r} {r} 0 0 1 0 {h - r} V{r} A{r} {r} 0 0 1 {r} 0 Z")


class Canvas(Figure):
    """showcase_svg.Figure without the heading row, on the family's navy canvas with a soft glow behind the wheel."""

    def __init__(self, title, desc, lang, width, height, min_font, glow=(0.5, 0.5)):
        self.min_font, self.font = min_font, S.FONT
        self.w, self.h, self.title, self.desc, self.lang = width, height, title, desc, lang
        self.parts, self.boxes = [], []
        self.glow = glow

    def poly(self, pts, fill, title=None, opacity=None):
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        t = f"<title>{escape(title)}</title>" if title else ""
        op = f' fill-opacity="{opacity}"' if opacity else ""
        end = f">{t}</path>" if t else "/>"
        self.parts.append(f'<path d="{d}" fill="{PALETTE.get(fill, fill)}"{op}{end}')

    def circle(self, cx, cy, r, fill="none", stroke=None, sw=1.5, dash=None, opacity=None):
        st = f' stroke="{PALETTE.get(stroke, stroke)}" stroke-width="{sw}"' if stroke else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity else ""
        self.parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{PALETTE.get(fill, fill)}"{st}{da}{op}/>')

    def arc(self, cx, cy, r, a0, a1, stroke, sw=1.5):
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if (a1 - a0) % (2 * math.pi) > math.pi else 0
        self.parts.append(f'<path d="M{x0:.1f} {y0:.1f} A{r:.1f} {r:.1f} 0 {large} 1 {x1:.1f} {y1:.1f}" fill="none" '
                          f'stroke="{PALETTE.get(stroke, stroke)}" stroke-width="{sw}" stroke-linecap="round"/>')

    def render(self, generator):
        c = PALETTE
        gx, gy = self.glow
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-labelledby="t d" xml:lang="{self.lang}">\n'
                f"<!-- Generated by {generator}; do not edit. -->\n"
                f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>\n'
                f'<defs><linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg"]}"/>'
                f'<stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>'
                f'<radialGradient id="glow" cx="{gx:.3f}" cy="{gy:.3f}" r="0.42"><stop offset="0" stop-color="{c["panel_hi"]}" '
                f'stop-opacity="0.95"/><stop offset="1" stop-color="{c["bg"]}" stop-opacity="0"/></radialGradient></defs>\n'
                f'<rect width="{self.w}" height="{self.h}" rx="18" fill="{c["bg"]}"/>\n'
                f'<path d="{_card(self.w, self.h)}" fill="url(#bgg)"/>\n'
                f'<path d="{_card(self.w, self.h)}" fill="url(#glow)"/>\n'
                + "\n".join(self.parts) + "\n</svg>\n")


def _nb(s, last=True):
    """Typesetting: a one-letter word (Russian и, в, с, к, о, у, я; English a, I) never ends a line; the last two words
    stay together, so no word is left alone on the last line."""
    s = re.sub(r"(?<![\w])(\w) ", "\\1\u00a0", s)
    head, sep, tail = s.rpartition(" ")
    return head + "\u00a0" + tail if last and sep and len(tail) < 12 else s


def _shelves(h):
    out = []
    for tp in h.topics:
        ds = sorted((d for d in h.docs if d.shelf == tp["id"]), key=lambda d: d.sort_key())
        for k in ("short_en", "short_ru"):
            if not tp.get(k):
                raise SystemExit(f"guide/data/shelves.yaml: shelf {tp['id']} needs {k} (hero banner)")
        out.append((tp, ds))
    return out


def desc(h, lang):
    t, c = T[lang], h.counts()
    parts = [t["shelf"](tp["title_" + lang], len(ds), sum(len(d.langs) == 2 for d in ds)) for tp, ds in _shelves(h)]
    chips = "; ".join(f"{a} {b}" for a, b in t["chips"](c))
    return f"{t['lead']}. {t['sub']} {chips}. " + "; ".join(parts) + f". {t['desc_key']}"


def _sectors(sh):
    """Angle (radians, clockwise from 12 o'clock) of every text and the span of every shelf."""
    n = sum(len(ds) for _, ds in sh)
    unit = 2 * math.pi / (n + GAP * len(sh))
    a = -math.pi / 2 - unit * len(sh[0][1]) / 2      # the first shelf is centred at 12 o'clock, the list follows clockwise
    out = []
    for tp, ds in sh:
        a0 = a
        angles = [a + unit * (j + 0.5) for j in range(len(ds))]
        a += unit * len(ds)
        out.append((tp, ds, a0, a, angles))
        a += unit * GAP
    return out, unit


def _wheel(f, cx, cy, sh, maxw, r0, length, rim, ray_w, lang):
    """Medallion, twelve-division rim, and the rays. Returns the sectors (for labels)."""
    secs, unit = _sectors(sh)
    # astrolabe guide rings and the rim with twelve marks
    f.circle(cx, cy, r0 + length * 0.5, stroke="border", sw=1, dash="2 5")
    f.circle(cx, cy, rim, stroke="border", sw=1.5)
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6
        ri, ro = rim - 7, rim
        f.parts.append(f'<line x1="{cx + ri * math.cos(a):.1f}" y1="{cy + ri * math.sin(a):.1f}" '
                       f'x2="{cx + ro * math.cos(a):.1f}" y2="{cy + ro * math.sin(a):.1f}" stroke="{PALETTE["line"]}" '
                       f'stroke-width="{2.2 if k == 0 else 1.4}" stroke-linecap="round"/>')
    # shelf arcs at the foot of the rays
    for tp, ds, a0, a1, _ in secs:
        f.arc(cx, cy, r0 - 7, a0 + unit * 0.15, a1 - unit * 0.15, "accent2", sw=2.2)
    # one pair of rays per text: Russian on the leading side, English on the trailing side
    spread = unit * 0.2
    for tp, ds, a0, a1, angles in secs:
        for d, a in zip(ds, angles):
            tip_t = f"{d.title[lang]}" if lang == "en" else f"{d.title['ru']}"
            for lg, col, da in (("ru", RU_C, -spread), ("en", EN_C, spread)):
                if lg not in d.langs:
                    continue
                words = d.words_by.get(lg, 0)
                ln = max(4.0, length * words / maxw)
                ang = a + da
                ux, uy = math.cos(ang), math.sin(ang)
                nx, ny = -uy * ray_w / 2, ux * ray_w / 2
                b = (cx + r0 * ux, cy + r0 * uy)
                e = (cx + (r0 + ln) * ux, cy + (r0 + ln) * uy)
                lab = (f"{tip_t} — {'Russian' if lg == 'ru' else 'English'}: {words} words" if lang == "en"
                       else f"{tip_t} — {'русский' if lg == 'ru' else 'английский'}: слов {words}")
                f.poly([(b[0] + nx, b[1] + ny), (e[0] + nx, e[1] + ny), (e[0] - nx, e[1] - ny), (b[0] - nx, b[1] - ny)],
                       col, title=lab)
    # medallion with the numeral XII and twelve beads
    f.circle(cx, cy, r0 - 14, fill="panel_hi", stroke="amber", sw=1.6)
    f.circle(cx, cy, r0 - 20, stroke="border", sw=1)
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6
        f.circle(cx + (r0 - 14) * math.cos(a), cy + (r0 - 14) * math.sin(a), 2.2, fill="amber")
    return secs


def _key(f, x, y, lang, size):
    """Small key: a blue and a gold ray with their language names."""
    t = T[lang]
    for i, (col, name) in enumerate(((RU_C, t["key_ru"]), (EN_C, t["key_en"]))):
        f.rect(x, y - size * 0.75, 18, 4, col, rx=2)
        w = f.text(x + 26, y, name, size, fill="muted")
        x += 26 + w + 22
    return y


def hero(h, lang, generator):
    t, c = T[lang], h.counts()
    sh = _shelves(h)
    maxw = max(max(d.words_by.get(lg, 0) for lg in d.langs) for d in h.docs)
    H = 556 if lang == "ru" else 486   # the Russian legend wraps to more lines
    cx, cy = 318, H / 2   # family layout: picture left, text right
    f = Canvas(f"Arcanum12th — {t['title']}", desc(h, lang), lang, W, H, 14, glow=(cx / W, cy / H))
    # left: the reading wheel with its shelf labels
    r0, length, rim = 64, 84, 156
    secs = _wheel(f, cx, cy, sh, maxw, r0, length, rim, 2.3, lang)
    f.text(cx, cy + 10, "XII", 28, True, fill="amber", anchor="middle")
    rl = rim + 20
    for tp, ds, a0, a1, _ in secs:
        m = (a0 + a1) / 2
        ux, uy = math.cos(m), math.sin(m)
        x, y = cx + rl * ux, cy + rl * uy
        anchor = "start" if ux > 0.35 else "end" if ux < -0.35 else "middle"
        if anchor == "middle":       # top or bottom of the wheel: count and name on one line
            nm = tp["short_" + lang]
            wc, wn = S.text_width(str(len(ds)), 17, True), S.text_width(nm, 14)
            xs = x - (wc + 8 + wn) / 2
            yy = y - 8 if uy < 0 else y + 20
            f.text(xs, yy, str(len(ds)), 17, True, fill="amber")
            f.text(xs + wc + 8, yy, nm, 14, fill="muted", maxw=200)
            continue
        name = wrap(_nb(tp["short_" + lang], last=False), 14, 126)
        lines = [(str(len(ds)), 17, True, "amber")] + [(ln, 14, False, "muted") for ln in name]
        block = sum(sz + 4 for _, sz, _, _ in lines)
        yy = y - block / 2 + 14
        for s_, sz, bold, col in lines:
            f.text(x, yy, s_, sz, bold, fill=col, anchor=anchor, maxw=130)
            yy += sz + 4
    # right: kicker, title, gold rule, subtitle, four numbers, key and legend
    x0 = 612
    rw = W - 40 - x0
    y = 58
    for ln in wrap(t["kicker"], 14, rw, True):
        f.text(x0, y, ln, 14, True, fill="accent2", maxw=rw)
        y += 20
    y += 30
    for ln in wrap(t["title"], 40, rw, True):
        f.text(x0, y, ln, 40, True, maxw=rw)
        y += 50
    y -= 30
    f.rect(x0, y, 56, 3, "amber", rx=1.5)
    y += 30
    for ln in wrap(_nb(t["sub"]), 16, rw):
        f.text(x0, y, ln, 16, fill="muted", maxw=rw)
        y += 22
    y += 14
    cw = rw / 2
    for i, (big, label) in enumerate(t["chips"](c)):
        r, k = divmod(i, 2)
        bx, by = x0 + k * cw, y + r * 64
        f.rect(bx, by, 2, 50, "amber" if i == 0 else "border")
        f.text(bx + 14, by + 24, big, 24, True, fill="amber" if i == 0 else "ink", maxw=cw - 20)
        if len(wrap(label, 14, cw - 20)) > 1:
            raise SystemExit(f"hero number label too long: {label!r}")
        f.text(bx + 14, by + 45, label, 14, fill="muted", maxw=cw - 20)
    y += 128 + 18
    _key(f, x0, y, lang, 14)
    y += 22
    for ln in wrap(_nb(t["legend"](maxw)), 14, rw):
        f.text(x0, y, ln, 14, fill="muted", maxw=rw)
        y += 19
    if y - 19 + 10 > H:
        raise SystemExit("hero: text column below the frame")
    return f.render(generator)


def hero_mobile(h, lang, generator):
    t, c = T[lang], h.counts()
    sh = _shelves(h)
    maxw = max(max(d.words_by.get(lg, 0) for lg in d.langs) for d in h.docs)
    MW, M = S.PHONE_WIDTH, S.PHONE_MARGIN
    inner = MW - 2 * M
    f = Canvas(f"Arcanum12th — {t['title']}", desc(h, lang), lang, MW, 10 ** 6, S.PHONE_MIN_FONT)
    y = 40
    for ln in wrap(t["kicker"], 15, inner, True):
        f.text(M, y, ln, 15, True, fill="accent2", maxw=inner)
        y += 21
    y += 30
    for ln in wrap(t["title"], 34, inner, True):
        f.text(M, y, ln, 34, True, maxw=inner)
        y += 46
    y -= 26
    f.rect(M, y, 48, 3, "amber", rx=1.5)
    y += 28
    for ln in wrap(_nb(t["sub"]), 15, inner):
        f.text(M, y, ln, 15, fill="muted", maxw=inner)
        y += 21
    # the wheel, full width; shelf counts on the rim, names in the list below
    r0, length, rim = 56, 78, 146
    cx, cy = MW / 2, y + 14 + rim + 26
    secs = _wheel(f, cx, cy, sh, maxw, r0, length, rim, 2.0, lang)
    f.text(cx, cy + 9, "XII", 24, True, fill="amber", anchor="middle")
    for tp, ds, a0, a1, _ in secs:
        m = (a0 + a1) / 2
        x, yy = cx + (rim + 17) * math.cos(m), cy + (rim + 17) * math.sin(m) + 6
        f.text(x, yy, str(len(ds)), 16, True, fill="amber", anchor="middle")
    y = cy + rim + 26 + 30
    # shelf list in wheel order (clockwise from the top), two columns
    cw = (inner - 12) / 2
    half = (len(secs) + 1) // 2
    rows = 0
    for i, (tp, ds, *_r) in enumerate(secs):
        k, r = divmod(i, half)
        bx = M + k * (cw + 12)
        lines = wrap(tp["short_" + lang], 15, cw - 34)
        if len(lines) > 1:
            raise SystemExit(f"hero phone: shelf name does not fit: {tp['short_' + lang]!r}")
        f.text(bx, y + r * 26, str(len(ds)), 15, True, fill="amber", maxw=30)
        f.text(bx + 32, y + r * 26, lines[0], 15, fill="ink", maxw=cw - 34)
        rows = max(rows, r + 1)
    y += rows * 26 + 8
    _key(f, M, y, lang, 15)
    y += 26
    for ln in wrap(_nb(t["legend"](maxw)), 15, inner):
        f.text(M, y, ln, 15, fill="muted", maxw=inner)
        y += 21
    y += 2
    chw = (inner - 12) / 2
    for i, (big, label) in enumerate(t["chips"](c)):
        r, k = divmod(i, 2)
        bx, by = M + k * (chw + 12), y + r * 64
        f.rect(bx, by, 2, 50, "amber" if i == 0 else "border")
        f.text(bx + 14, by + 24, big, 22, True, fill="amber" if i == 0 else "ink", maxw=chw - 20)
        if len(wrap(label, 15, chw - 20)) > 1:
            raise SystemExit(f"hero number label too long (phone): {label!r}")
        f.text(bx + 14, by + 45, label, 15, fill="muted", maxw=chw - 20)
    y += 128
    f.h = int(y + 10)
    f.glow = (0.5, cy / f.h)
    return f.render(generator)


# ------------------------------------------------------------------ navigation icons (64x64, no text inside)
def _icon(body, stroke):
    """A night tile with a hairline frame, the wheel's twelve-o'clock mark in the icon's own colour on top and its six
    o'clock mark below."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" '
            f'aria-hidden="true"><rect x="2" y="2" width="60" height="60" rx="12" fill="{PALETTE["panel"]}" '
            f'stroke="{PALETTE["border"]}" stroke-width="2"/>'
            f'<rect x="26" y="1.5" width="12" height="3" rx="1.5" fill="{stroke}"/>'
            f'<rect x="28" y="59.5" width="8" height="3" rx="1.5" fill="{PALETTE["border"]}"/>{body}</svg>\n')


def icons():
    p = PALETTE
    a, a2, v, im, mu, tx = p["navy"], p["accent2"], p["green"], p["amber"], p["muted"], p["ink"]
    sw = 'fill="none" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    return {
        "shelves": _icon(f'<path d="M12 50 H52" stroke="{mu}" {sw}/>'
                         f'<rect x="16" y="22" width="7" height="26" rx="1.5" fill="{a}"/>'
                         f'<rect x="25" y="16" width="7" height="32" rx="1.5" fill="{im}"/>'
                         f'<rect x="34" y="26" width="7" height="22" rx="1.5" fill="none" stroke="{a2}" stroke-width="2"/>'
                         f'<path d="M44 20 L51 22 L46 48 L39 47 Z" fill="{v}"/>', a),
        "series": _icon(f'<path d="M18 32 H46" stroke="{mu}" {sw}/>'
                        f'<circle cx="16" cy="32" r="6" fill="{a}"/><circle cx="32" cy="32" r="6" fill="{a2}"/>'
                        f'<circle cx="48" cy="32" r="6" fill="none" stroke="{im}" stroke-width="2.6"/>'
                        f'<path d="M28 44 L36 44 L33 41 M36 44 L33 47" stroke="{tx}" {sw}/>', a2),
        "catalog": _icon(f'<rect x="14" y="16" width="36" height="34" rx="4" stroke="{im}" {sw}/>'
                         f'<path d="M14 25 H50 M23 12 V19 M41 12 V19" stroke="{im}" {sw}/>'
                         f'<rect x="20" y="30" width="6" height="6" rx="1" fill="{a}"/>'
                         f'<rect x="29" y="30" width="6" height="6" rx="1" fill="{a2}"/>'
                         f'<rect x="38" y="30" width="6" height="6" rx="1" fill="{v}"/>'
                         f'<rect x="20" y="39" width="6" height="6" rx="1" fill="{mu}"/>', im),
        "knowledge": _icon(f'<path d="M14 50 H50" stroke="{mu}" {sw}/>'
                           f'<rect x="16" y="38" width="6" height="10" rx="1.5" fill="{mu}"/>'
                           f'<rect x="25" y="32" width="6" height="16" rx="1.5" fill="{a2}"/>'
                           f'<rect x="34" y="24" width="6" height="24" rx="1.5" fill="{a}"/>'
                           f'<rect x="43" y="16" width="6" height="32" rx="1.5" fill="none" stroke="{v}" '
                           f'stroke-width="2" stroke-dasharray="3 2"/>', a),
        "read": _icon(f'<path d="M32 20 Q22 14 12 18 V48 Q22 44 32 50 Q42 44 52 48 V18 Q42 14 32 20 Z" stroke="{v}" {sw}/>'
                      f'<path d="M32 20 V50" stroke="{v}" {sw}/>'
                      f'<path d="M17 26 Q22 24 27 27 M17 33 Q22 31 27 34 M37 27 Q42 24 47 26 M37 34 Q42 31 47 33" '
                      f'stroke="{mu}" stroke-width="2" fill="none" stroke-linecap="round"/>', v),
        "sitemap": _icon(f'<rect x="26" y="12" width="12" height="10" rx="2" fill="{a}"/>'
                         f'<path d="M32 22 V30 M16 30 H48 M16 30 V38 M32 30 V38 M48 30 V38" stroke="{mu}" {sw}/>'
                         f'<rect x="10" y="38" width="12" height="10" rx="2" fill="{im}"/>'
                         f'<rect x="26" y="38" width="12" height="10" rx="2" fill="{a2}"/>'
                         f'<rect x="42" y="38" width="12" height="10" rx="2" fill="none" stroke="{v}" stroke-width="2.4"/>', a),
        "agents": _icon(f'<path d="M14 18 L26 32 L14 46" stroke="{a}" {sw}/>'
                        f'<path d="M30 46 H50" stroke="{im}" {sw}/>'
                        f'<rect x="34" y="16" width="16" height="6" rx="2" fill="{a2}"/>'
                        f'<rect x="34" y="27" width="12" height="6" rx="2" fill="{mu}"/>', im),
    }
