"""Reading frame of each text (genre, flags, reading notices) from guide/data/notices.yaml. Reads, never writes.

Used by tools/showcase/build_pages.py (card banner, ⚠ row marker, guide/NOTICES*.md). tools/geo/build_geo.py reads
the same file for llms.txt. The author's texts are never touched: the frame exists only in generated pages.
"""
from __future__ import annotations

import functools
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
NOTICES = ROOT / "guide" / "data" / "notices.yaml"
GENRE_COUNT = 8


@functools.lru_cache(maxsize=1)
def load() -> dict:
    cfg = yaml.safe_load(NOTICES.read_text(encoding="utf-8"))
    genres, flags, notes, docs = cfg["genres"], cfg["flags"], cfg["notices"], cfg["documents"]
    if len(genres) != GENRE_COUNT:
        raise SystemExit(f"notices.yaml: {len(genres)} genres, expected {GENRE_COUNT}")
    folders = {p.name for p in (ROOT / "documents").iterdir() if p.is_dir()}
    if set(docs) != folders:
        raise SystemExit(f"notices.yaml out of step with documents/: not listed {sorted(folders - set(docs))}, "
                         f"no folder {sorted(set(docs) - folders)}")
    for slug, e in docs.items():
        e.setdefault("flags", [])
        e.setdefault("notices", [])
        bad = ([f"genre {e.get('genre')}"] if e.get("genre") not in genres else []) + \
              [f"flag {f}" for f in e["flags"] if f not in flags] + \
              [f"notice {n}" for n in e["notices"] if n not in notes]
        if ("editorial-corrections" in e["notices"]) != bool(e.get("corrections")):
            bad.append("editorial-corrections and corrections go together")
        if ("claims-about-organisations" in e["notices"]) != bool(e.get("orgs_en") and e.get("orgs_ru")):
            bad.append("claims-about-organisations needs orgs_en and orgs_ru")
        for c in e.get("corrections") or []:
            if not (c.get("en") and c.get("ru")):
                bad.append("a correction needs en and ru")
        if bad:
            raise SystemExit(f"notices.yaml: {slug}: " + "; ".join(bad))
    return cfg


def entry(slug: str) -> dict:
    return load()["documents"][slug]


def genre_label(slug: str, lang: str) -> str:
    return load()["genres"][entry(slug)["genre"]][lang]


def frame(slug: str, lang: str, year) -> str:
    """'**Course fragment, 2020.** A lecture text ...' (the genre banner line)."""
    g = load()["genres"][entry(slug)["genre"]]
    y = year or ("no date" if lang == "en" else "без даты")
    return f"**{g[lang]}, {y}.** {g['frame_' + lang]}"


def notice_ids(slug: str) -> list[str]:
    return list(entry(slug)["notices"])


def flag_labels(slug: str, lang: str) -> list[str]:
    fl = load()["flags"]
    return [fl[f][lang] for f in entry(slug)["flags"]]


def short(nid: str, lang: str) -> str:
    return load()["notices"][nid]["short_" + lang]


def notice_text(slug: str, nid: str, lang: str) -> str:
    """The notice's text for one text: {orgs} filled, the text's extra sentence appended, corrections not included."""
    n = load()["notices"][nid]
    e = entry(slug)
    t = " ".join(n[lang].split())
    if "{orgs}" in t:
        t = t.replace("{orgs}", e["orgs_" + lang])
    extra = (e.get("extra") or {}).get(nid)
    if extra:
        t += " " + " ".join(extra[lang].split())
    return t


def corrections(slug: str, lang: str) -> list[str]:
    out = []
    for c in entry(slug).get("corrections") or []:
        t = " ".join(c[lang].split())
        if c.get("lang") == "en":
            t += " (English text only.)" if lang == "en" else " (Только в английском тексте.)"
        out.append(t)
    return out


def block(slug: str, lang: str, year) -> list[str]:
    """Blockquote lines for the top of a card: genre banner, then each notice (⚠ title, text, corrections)."""
    out = [f"> {frame(slug, lang, year)}"]
    for nid in notice_ids(slug):
        n = load()["notices"][nid]
        out += [">", f"> ⚠ **{n['title_' + lang]}.** {notice_text(slug, nid, lang)}"]
        if nid == "editorial-corrections":
            out += [f"> - {c}" for c in corrections(slug, lang)]
    return out


def marker(slug: str, lang: str, href: str) -> str:
    """'⚠ [health · archived offer](href)' for a row, '' when the text carries no notice."""
    ids = notice_ids(slug)
    if not ids:
        return ""
    return f"⚠ [{' · '.join(short(i, lang) for i in ids)}]({href})"
