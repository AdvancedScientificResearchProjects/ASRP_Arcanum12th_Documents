"""Checks for the hub's generated files, links, twins and pictures.  Run: python3 -m pytest tests"""
from __future__ import annotations

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_hub  # noqa: E402
import build_knowledge_views as bkv  # noqa: E402

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)|!\[[^\]]*\]\(([^)\s]+)\)")


def md_files():
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


@pytest.mark.parametrize("tool", ["build_hub.py", "build_knowledge_views.py"])
def test_generated_outputs_are_current(tool):
    r = subprocess.run([sys.executable, str(ROOT / "tools" / tool), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def gh_slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def test_relative_links_resolve():
    broken = []
    for p in md_files():
        text = p.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        anchors = {gh_slug(h) for h in re.findall(r"^#+ (.+)$", text, re.M)}
        for m in LINK.finditer(text):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-z]+:", target):
                continue
            path, _, frag = target.partition("#")
            if not path:
                if frag and frag not in anchors:
                    broken.append(f"{p.relative_to(ROOT)}: #{frag}")
                continue
            if not (p.parent / path).exists():
                broken.append(f"{p.relative_to(ROOT)}: {target}")
    assert not broken, f"{len(broken)} broken links, first: {broken[:10]}"


def twins():
    pages = [ROOT / "README.md", ROOT / "SECURITY.md", ROOT / "CONTRIBUTING.md", ROOT / "documents" / "README.md"]
    pages += [p for p in (ROOT / "topics").glob("*.md") if not p.name.endswith(".ru.md")]
    pages += [p for p in (ROOT / "knowledge" / "views").glob("*.md") if not p.name.endswith(".ru.md")]
    pages += sorted((ROOT / "documents").glob("*/README.md"))
    return pages


@pytest.mark.parametrize("en", twins(), ids=lambda p: str(p.relative_to(ROOT)))
def test_en_ru_twins_with_language_switch(en):
    ru = en.with_name(en.name[:-3] + ".ru.md")
    assert ru.exists(), f"no Russian twin for {en.relative_to(ROOT)}"
    assert f"[Русский]({ru.name})" in en.read_text(encoding="utf-8")
    assert f"[English]({en.name})" in ru.read_text(encoding="utf-8")


def test_catalog_lists_every_text_with_its_full_title():
    hub = build_hub.Hub()
    en = (ROOT / "documents" / "README.md").read_text(encoding="utf-8")
    ru = (ROOT / "documents" / "README.ru.md").read_text(encoding="utf-8")
    for d in hub.docs:
        assert f"({d.slug}/README.md)" in en and f"({d.slug}/README.ru.md)" in ru
        assert build_hub.md_escape(d.title["en"]) in en
        assert build_hub.md_escape(d.title["ru"]) in ru


def svg_boxes(path: Path):
    root = ET.parse(path).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    _, _, w, h = map(float, root.get("viewBox").split())
    boxes = []
    for t in root.iter(ns + "text"):
        size = float(t.get("font-size"))
        bold = t.get("font-weight") == "700"
        s = t.text or ""
        tw = build_hub.text_width(s, size, bold)
        x, y = float(t.get("x")), float(t.get("y"))
        anchor = t.get("text-anchor", "start")
        x0 = x - tw if anchor == "end" else x - tw / 2 if anchor == "middle" else x
        boxes.append((x0, y - size * 0.8, x0 + tw, y + size * 0.25, s, size))
    return root, w, h, boxes


@pytest.mark.parametrize("svg", sorted((ROOT / "docs" / "visuals").glob("*.svg")), ids=lambda p: p.name)
def test_svg_text_fits_and_does_not_overlap(svg):
    root, w, h, boxes = svg_boxes(svg)
    raw = svg.read_text(encoding="utf-8")
    assert "prefers-color-scheme: dark" in raw, "no dark palette"
    assert root.find("{http://www.w3.org/2000/svg}title") is not None
    for x0, y0, x1, y1, s, size in boxes:
        assert size >= build_hub.MIN_FONT, f"font below minimum: {s!r}"
        assert x0 >= 0 and y0 >= 0 and x1 <= w and y1 <= h, f"text outside canvas: {s!r}"
    for a in range(len(boxes)):
        for b in range(a + 1, len(boxes)):
            p, q = boxes[a], boxes[b]
            assert not (p[0] < q[2] - 0.5 and q[0] < p[2] - 0.5 and p[1] < q[3] - 0.5 and q[1] < p[3] - 0.5), \
                f"overlap: {p[4]!r} / {q[4]!r}"


def test_svg_en_and_ru_pairs():
    names = {p.name for p in (ROOT / "docs" / "visuals").glob("*.svg")}
    for n in names:
        stem = n.split(".")[0]
        assert {f"{stem}.en.svg", f"{stem}.ru.svg"} <= names


def test_visibility_switch_hides_private_research_notes():
    c = bkv.Corner()
    with_notes = bkv.build(c, {"hub_public": False, "public_corners": []}, None, [], "2000-01-01")
    hidden = bkv.build(c, {"hub_public": True, "public_corners": []}, None, [], "2000-01-01")
    page = bkv.OUT / "research-links.md"
    notes = [x.get("note_en") for d in c.docs.values() for x in d.get("links_research") or [] if x.get("note_en")]
    assert notes, "no research links to test with"
    assert any(bkv.esc(n) in with_notes[page] for n in notes)
    assert not any(bkv.esc(n) in hidden[page] for n in notes)


def test_no_new_email_addresses():
    allowed = {"info@asrp.tech"}
    pat = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}")
    files = [ROOT / "README.md", ROOT / "README.ru.md", ROOT / "SECURITY.md", ROOT / "SECURITY.ru.md",
             ROOT / "AGENTS.md", ROOT / "CONTRIBUTING.md", ROOT / "CONTRIBUTING.ru.md"]
    files += list((ROOT / "topics").glob("*.md")) + list((ROOT / "knowledge" / "views").glob("*.md"))
    found = {m for f in files for m in pat.findall(f.read_text(encoding="utf-8"))}
    assert found <= allowed, found - allowed


def test_passport_line_kept():
    for name in ("README.md", "README.ru.md"):
        t = (ROOT / name).read_text(encoding="utf-8")
        assert "<!-- asrp.memory:passport -->" in t
        assert "**Passport / Паспорт:** `arcanum12th-documents`" in t
