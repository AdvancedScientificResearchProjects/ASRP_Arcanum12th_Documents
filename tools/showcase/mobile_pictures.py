#!/usr/bin/env python3
"""Offer the phone variant of a figure wherever a page shows the desktop one.

Ported from ASRP_Ecosystem tools/mobile_pictures.py. Adapted to this hub: the portrait twin of
`guide/figures/NAME.en.svg` is `guide/figures/phone/NAME-mobile.en.svg` (a sub-folder, because the
showcase tests count the desktop figures in guide/figures/); pages are README.md, README.ru.md,
guide/**/*.md (except guide/qa/) and knowledge/views/*.md; no page is frozen. Page generators pass
`files` (path -> content of the outputs they are about to write), so a twin or a <desc> written in
the same run counts as present.

A figure `NAME.en.svg` may have a portrait twin `phone/NAME-mobile.en.svg` drawn for a narrow
screen. GitHub keeps `<picture>` with `<source media="(max-width: 600px)">`, so a page can
show the twin on a phone and the original everywhere else. This script rewrites

    ![alt](path/NAME.en.svg)            and            <img src="path/NAME.en.svg" ...>

into

    <picture><source media="(max-width: 600px)" srcset="path/phone/NAME-mobile.en.svg"><img src="path/NAME.en.svg" alt="alt"></picture>

only where the twin exists. It is idempotent.

Usage:  python3 tools/showcase/mobile_pictures.py            rewrite all reader-facing pages
        python3 tools/showcase/mobile_pictures.py --check    exit 1 if a page would change or a twin is missing on disk
`to_picture(text, md_path)` is importable for page generators.

Text equivalent of a figure (every reader-facing page except guide/qa/; figures inside table cells,
list items, quotes or indented lines are skipped, because a block-level <details> would break them).  GitHub shows an SVG through
<img>, so the SVG's own <desc> never reaches a screen reader.  `add_descriptions(text, md_path)` puts the desktop SVG's <desc>
(in the language of the figure file) under each embedded figure in a folded block

    <details><summary>Figure description</summary>        (RU: Описание рисунка)

    text of the <desc>

    </details>

and skips a figure whose <desc> is absent or no longer than its alt.  It removes any block it wrote earlier before it writes
again, so a re-run never duplicates; `--check` fails when a block is missing, stale or surplus.  Text is escaped for Markdown
(`$`, `*`, `_` ... get a backslash, `<`, `>`, `&` become entities); `unescape_text()` reverses that.
Pictures without a <source> (decorative icons, alt="") have no phone twin and are left as they are.
"""
from pathlib import Path
import html, re, sys

ROOT = Path(__file__).resolve().parents[2]
MEDIA = '(max-width: 600px)'
FROZEN = set()
PHONE = 'phone'

MD_IMG = re.compile(r'!\[([^\]]*)\]\(([^)\s]+\.svg)\)')
CODE_SPAN = re.compile(r'`[^`]*`')
HTML_IMG = re.compile(r'<img\b[^>]*?\bsrc="([^"]+\.svg)"[^>]*>')


def twin(src):
    m = re.match(r'(.*?)(\.(?:en|ru))?\.svg$', src)
    head, _, name = m.group(1).rpartition('/')
    return f"{head + '/' if head else ''}{PHONE}/{name}-mobile{m.group(2) or ''}.svg"


def _rel(path):
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return None


def _read(path, files=None):
    """Content of a file: from `files` (outputs about to be written) when it is there, else from disk; None if absent."""
    rel = _rel(path)
    if files and rel in files:
        c = files[rel]
        return c.decode('utf-8') if isinstance(c, bytes) else c
    p = Path(path)
    return p.read_text(encoding='utf-8') if p.is_file() else None


def has_twin(src, md_path, files=None):
    if src.startswith(('http:', 'https:')) or '-mobile' in src:
        return False
    p = Path(md_path).parent / twin(src)
    return p.is_file() or bool(files and _rel(p) in files)


def to_picture(text, md_path, files=None):
    """Return text with eligible images wrapped in <picture>."""
    md_path = Path(md_path)
    out = []
    in_picture = False
    for line in text.split('\n'):
        probe = CODE_SPAN.sub('', line)  # `<picture>` written as code in a sentence is not a tag
        if '<picture' in probe:
            in_picture = '</picture>' not in probe
            out.append(line)
            continue
        if in_picture:
            if '</picture>' in probe:
                in_picture = False
            out.append(line)
            continue

        def md_sub(m):
            alt, src = m.group(1), m.group(2)
            if not has_twin(src, md_path, files):
                return m.group(0)
            return (f'<picture><source media="{MEDIA}" srcset="{twin(src)}">'
                    f'<img src="{src}" alt="{html.escape(alt, quote=True)}"></picture>')

        def html_sub(m):
            src = m.group(1)
            if not has_twin(src, md_path, files):
                return m.group(0)
            return f'<picture><source media="{MEDIA}" srcset="{twin(src)}">{m.group(0)}</picture>'

        line = MD_IMG.sub(md_sub, line)
        if '<picture' not in CODE_SPAN.sub('', line):
            line = HTML_IMG.sub(html_sub, line)
        out.append(line)
    return '\n'.join(out)


DESC_SUMMARY = {'en': 'Figure description', 'ru': 'Описание рисунка'}
DESC_BLOCK = re.compile(r'\n\n<details><summary>(?:Figure description|Описание рисунка)</summary>\n\n.*?\n\n</details>', re.S)
FIG_LINE = re.compile(r'(?m)^(?![ \t|>-])(?=.*(?:<img\b[^>]*\bsrc="[^"]+\.svg"|!\[[^\]]*\]\([^)\s]+\.svg\))).*$')
MD_ESCAPE = re.compile(r'([\\`*_\[\]$~|])')


def described(md_path):
    """True for the pages that get figure descriptions: all reader-facing pages (guide/qa/ is a report folder)."""
    rel = Path(md_path).resolve().relative_to(ROOT).as_posix()
    return rel not in FROZEN and not rel.startswith('guide/qa/')


def svg_desc(svg_path, files=None):
    """The text of the figure's <desc> (entities decoded, white space collapsed); '' when there is none."""
    m = re.search(r'<desc\b[^>]*>(.*?)</desc>', _read(svg_path, files) or '', re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))).strip() if m else ''


def escape_text(s):
    return MD_ESCAPE.sub(r'\\\1', html.escape(s, quote=False))


def unescape_text(s):
    return html.unescape(re.sub(r'\\([\\`*_\[\]$~|])', r'\1', s))


def figure_of(line):
    """(desktop svg src, alt) of the figure on a page line."""
    m = re.search(r'<img\b[^>]*\bsrc="([^"]+\.svg)"', line)
    if m:
        a = re.search(r'\balt="([^"]*)"', line)
        return m.group(1), html.unescape(a.group(1)) if a else ''
    m = MD_IMG.search(line)
    return m.group(2), m.group(1)


def description_block(src, alt, md_path, files=None):
    """The folded block for one figure, or '' when its <desc> is missing or not longer than the alt."""
    desc = svg_desc(Path(md_path).parent / src, files)
    if not desc or len(desc) <= len(alt):
        return ''
    lang = 'ru' if re.search(r'\.ru\.svg$', src) else 'en'
    return f'\n\n<details><summary>{DESC_SUMMARY[lang]}</summary>\n\n{escape_text(desc)}\n\n</details>'


def add_descriptions(text, md_path, files=None):
    """Return text with a description block under each figure (idempotent)."""
    if not described(md_path):
        return text
    text = DESC_BLOCK.sub('', text)
    return FIG_LINE.sub(lambda m: m.group(0) + description_block(*figure_of(m.group(0)), md_path, files), text)


def for_phone(text, md_path, files=None):
    """Both passes, as a page generator applies them before it writes a page."""
    return add_descriptions(to_picture(text, md_path, files), md_path, files)


def pages():
    out = [ROOT / 'README.md', ROOT / 'README.ru.md'] + sorted((ROOT / 'guide').rglob('*.md'))
    out += sorted((ROOT / 'knowledge' / 'views').glob('*.md'))
    return [p for p in out if '/guide/qa/' not in p.as_posix() and p.relative_to(ROOT).as_posix() not in FROZEN]


def missing_sources(text, md_path):
    return [s for s in re.findall(r'<source\b[^>]*\bsrcset="([^"]+)"', text)
            if not s.startswith('http') and not (md_path.parent / s).is_file()]


def main():
    check = '--check' in sys.argv
    changed, missing = [], []
    for p in pages():
        old = p.read_text(encoding='utf-8')
        new = for_phone(old, p)
        missing += [f'{p.relative_to(ROOT)}: {s}' for s in missing_sources(new, p)]
        if new != old:
            changed.append(p.relative_to(ROOT).as_posix())
            if not check:
                p.write_text(new, encoding='utf-8')
    for m in missing:
        print('MISSING phone variant file:', m)
    print(f"pages {'needing change' if check else 'changed'}: {len(changed)}; missing files: {len(missing)}")
    if missing or (check and changed):
        for c in changed:
            print('  ', c)
        sys.exit(1)


if __name__ == '__main__':
    main()
