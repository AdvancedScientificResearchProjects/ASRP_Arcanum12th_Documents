"""Phone layout of the showcase layer (ported from ASRP_Ecosystem tests/test_mobile.py, adapted to this hub).

Every figure a page shows has a portrait twin in guide/figures/phone/, pages offer it through <picture>, each figure
has a folded text description equal to the SVG's <desc>, and the twins are drawn for a narrow screen.

    python3 -m unittest discover -s tests/showcase -t .
"""
import os
import re
import subprocess
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "showcase"))
import mobile_pictures as M  # noqa: E402
import showcase_svg as S  # noqa: E402

FIGS = ROOT / "guide" / "figures"
PHONE = FIGS / "phone"
HIERARCHY = Path(os.environ.get("ASRP_HIERARCHY", ROOT.parent / "ASRP_Agents_Hierarchy"))


def shown_figures():
    out = set()
    for page in M.pages():
        out.update(Path(x).name for x in re.findall(r'(?:!\[[^\]]*\]\(|src=")([\w./-]+\.svg)', page.read_text(encoding="utf-8")))
    return out


class MobileTest(unittest.TestCase):
    def test_every_shown_figure_has_a_phone_twin(self):
        shown = shown_figures()
        self.assertTrue(shown)
        for name in sorted(shown):
            self.assertTrue((FIGS / name).is_file(), name)
            self.assertTrue((ROOT / "guide/figures" / M.twin(name)).is_file(), "no phone twin for " + name)
        for svg in sorted(PHONE.glob("*.svg")):
            self.assertIn("-mobile", svg.name)
            self.assertTrue((FIGS / svg.name.replace("-mobile", "")).is_file(), "phone twin without desktop figure: " + svg.name)

    def test_phone_twins_are_480_wide_readable_and_on_palette(self):
        svgs = sorted(PHONE.glob("*.svg"))
        self.assertEqual(len(svgs), len(list(FIGS.glob("*.svg"))))
        allowed = {v.lower() for v in S.PALETTE.values()} | {"none"}
        for p in svgs:
            raw = p.read_text(encoding="utf-8")
            xml.dom.minidom.parseString(raw)
            m = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)', raw)
            self.assertTrue(m, "no viewBox: " + p.name)
            self.assertLessEqual(float(m.group(1)), 480.5, p.name)
            sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)"', raw)]
            # 15 units at 480 wide is 12.2 px when the picture is shown 390 px wide
            self.assertGreaterEqual(min(sizes), S.PHONE_MIN_FONT, p.name)
            fills = {x.lower() for x in re.findall(r'fill="([^"]+)"', raw)}
            self.assertTrue(fills <= allowed, f"{p.name}: colours off the palette {fills - allowed}")
            self.assertNotIn("class=", raw, p.name)
            desktop = (FIGS / p.name.replace("-mobile", "")).read_text(encoding="utf-8")
            self.assertEqual(re.search(r"<title[^>]*>(.*?)</title>", raw).group(1),
                             re.search(r"<title[^>]*>(.*?)</title>", desktop).group(1), "same title as the desktop figure")

    def test_pages_offer_the_phone_twin_and_sources_exist(self):
        r = subprocess.run([sys.executable, "-B", str(ROOT / "tools/showcase/mobile_pictures.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_twin_names(self):
        self.assertEqual(M.twin("guide/figures/x.en.svg"), "guide/figures/phone/x-mobile.en.svg")
        self.assertEqual(M.twin("../guide/figures/x.ru.svg"), "../guide/figures/phone/x-mobile.ru.svg")
        self.assertEqual(M.twin("x.svg"), "phone/x-mobile.svg")

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = ROOT / "README.md"
        line = '![a "b" & c](guide/figures/shelf.en.svg)'
        once = M.to_picture(line, page)
        self.assertIn('srcset="guide/figures/phone/shelf-mobile.en.svg"', once)
        self.assertIn('alt="a &quot;b&quot; &amp; c"', once)
        self.assertEqual(M.to_picture(once, page), once)
        self.assertEqual(M.to_picture("![x](guide/figures/none.en.svg)", page), "![x](guide/figures/none.en.svg)")
        badge = "[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://example.org)"
        self.assertEqual(M.to_picture(badge, page), badge)

    def test_figure_descriptions_equal_the_svg_desc(self):
        blocks = 0
        for page in [p for p in M.pages() if M.described(p)]:
            text = page.read_text(encoding="utf-8")
            for line in text.split("\n"):
                if not M.FIG_LINE.fullmatch(line):
                    continue
                src, alt = M.figure_of(line)
                desc = M.svg_desc(page.parent / src)
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, f"no description under {src} in {page}")
                    self.assertEqual(M.unescape_text(m.group(2)), desc, f"{src} in {page}")
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
                else:
                    self.assertFalse(m, f"description under {src} although the desc is no longer than the alt")
        self.assertGreater(blocks, 0)

    def test_descriptions_are_idempotent_and_replace(self):
        page = ROOT / "guide" / "SHELVES.md"
        line = ('<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/shelf-mobile.en.svg">'
                '<img src="../guide/figures/shelf.en.svg" alt="x"></picture>')
        once = M.add_descriptions(line + "\n\nnext", page)
        self.assertIn("<summary>Figure description</summary>", once)
        self.assertEqual(M.add_descriptions(once, page), once)
        stale = once.replace("<summary>Figure description</summary>\n\n", "<summary>Figure description</summary>\n\nOLD ")
        self.assertEqual(M.add_descriptions(stale, page), once)

    @unittest.skipUnless((HIERARCHY / "src/asrp_hierarchy/actions/design_media.py").exists(), "ASRP_Agents_Hierarchy checkout not found")
    def test_phone_twins_pass_the_hierarchy_instrument_at_390(self):
        code = ("import json,sys; from pathlib import Path; from asrp_hierarchy.actions.design_media import audit_svg; "
                "print(json.dumps({p: audit_svg(Path(p), display_width=390.0, min_px=9)['verdict'] for p in sys.argv[1:]}))")
        svgs = [str(p) for p in sorted(PHONE.glob("*.svg"))]
        r = subprocess.run([sys.executable, "-B", "-c", code, *svgs], capture_output=True, text=True,
                           env={**os.environ, "PYTHONPATH": str(HIERARCHY / "src")})
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        self.assertEqual(set(__import__("json").loads(r.stdout).values()), {"PASS"}, r.stdout)


if __name__ == "__main__":
    unittest.main()
