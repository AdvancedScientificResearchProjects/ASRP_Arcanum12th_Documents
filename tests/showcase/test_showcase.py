"""Showcase layer tests (ported from ASRP_Agents_Hierarchy tests/showcase/test_showcase.py).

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
import build_pages as B  # noqa: E402
import showcase_facts as F  # noqa: E402
import showcase_svg as S  # noqa: E402

HIERARCHY = Path(os.environ.get("ASRP_HIERARCHY", ROOT.parent / "ASRP_Agents_Hierarchy"))


def _has_base():
    return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--verify", "-q", F.base_ref() + "^{commit}"],
                          capture_output=True).returncode == 0


@unittest.skipUnless(_has_base(), "pinned base commit (showcase_facts.BASE_COMMIT) not present in this clone (shallow clone?)")
class ShowcaseTests(unittest.TestCase):
    def test_verify_no_loss_passes(self):
        r = subprocess.run([sys.executable, "-B", str(ROOT / "tools/showcase/verify_no_loss.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])
        self.assertIn("RESULT PASS", r.stdout)

    def test_pages_are_regenerable(self):
        for rel, content in B.outputs().items():
            data = content if isinstance(content, bytes) else content.encode("utf-8")
            self.assertEqual((ROOT / rel).read_bytes(), data, rel)

    def test_knowledge_views_current(self):
        r = subprocess.run([sys.executable, "-B", str(ROOT / "tools/build_knowledge_views.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-1000:])

    def test_numbers_match_files(self):
        f = F.facts()
        self.assertEqual(f["texts"], len([p for p in (ROOT / "documents").iterdir() if p.is_dir()]))
        self.assertEqual(f["texts"], f["both"] + f["ru_only"] + f["en_only"])
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"| {f['texts']} |", readme)
        self.assertIn(f"| {f['img_records']} / {f['img_local']} / {f['img_missing']} |", readme)

    def test_metadata_snapshot_is_computed(self):
        import yaml
        f = F.facts()
        snap = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))["hub_snapshot"]
        self.assertEqual((snap["active_articles"], snap["articles_en_and_ru"], snap["articles_ru_only"],
                          snap["articles_en_only"], snap["image_metadata_records"], snap["local_image_binaries"],
                          snap["missing_source_image_placeholders"], snap["shelves"]),
                         (f["texts"], f["both"], f["ru_only"], f["en_only"], f["img_records"], f["img_local"],
                          f["img_missing"], f["shelves"]))

    def test_old_page_has_no_patent_portfolio_or_llp(self):
        for name in ("README.md", "README.ru.md"):
            t = (ROOT / name).read_text(encoding="utf-8")
            for bad in ("patent portfolio", "патентное портфолио", "KZ 413554", "+ PCT", "Research Projects LLP",
                        "provisional/pending", "asrp-portfolio-public", "Investment inquiries"):
                self.assertNotIn(bad, t, f"{name}: {bad}")

    def test_archive_removed_and_unlinked(self):
        # the old README's archive copy was removed on purpose (waivers.json "removed"); nothing may point at it
        self.assertFalse((ROOT / "archive").exists())
        tracked = [p for p in F.git("ls-files").splitlines() if p.endswith((".md", ".txt", ".py", ".json", ".jsonld"))]
        hits = [p for p in tracked if "README_2026-12-13_pre-showcase" in (ROOT / p).read_text(encoding="utf-8", errors="replace")
                and p not in ("tests/showcase/test_showcase.py",)]
        self.assertEqual(hits, [])

    def test_new_relative_links_resolve(self):
        tracked = set(F.git("ls-files", "-z").split("\0")) - {""}
        dirs = {p.rsplit("/", i)[0] for p in tracked for i in range(1, p.count("/") + 1)}
        pages = ["README.md", "README.ru.md"] + sorted(p for p in tracked if p.startswith(("guide/", "knowledge/views/")) and p.endswith(".md"))
        for page in pages:
            base = Path(page).parent
            text = (ROOT / page).read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)\s#]+)(?:#[^)]*)?\)", text) + re.findall(r'(?:src|srcset)="([^"#]+)"', text):
                if re.match(r"^[a-z]+:", target):
                    continue
                path = os.path.normpath(str(base / target)).rstrip("/")
                self.assertTrue(path in tracked or path in dirs, f"{page}: {target}")

    def test_svgs_are_wellformed_and_on_palette(self):
        svgs = sorted((ROOT / "guide/figures").glob("*.svg"))
        self.assertEqual(len(svgs), 10)  # 4 figures + the hero banner, EN and RU
        allowed = {v.lower() for v in S.PALETTE.values()} | {"none"}
        for p in svgs:
            text = p.read_text(encoding="utf-8")
            xml.dom.minidom.parseString(text)
            fills = {m.lower() for m in re.findall(r'fill="([^"]+)"', text) if not m.startswith("url(")}
            self.assertTrue(fills <= allowed, f"{p.name}: colours off the palette {fills - allowed}")
            self.assertGreaterEqual(len(fills - {"none"}), 3, p.name)
            sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)"', text)]
            self.assertGreaterEqual(min(sizes), S.MIN_FONT, p.name)
            self.assertNotIn("class=", text, p.name)

    @unittest.skipUnless((HIERARCHY / "src/asrp_hierarchy/actions/design_media.py").exists(), "ASRP_Agents_Hierarchy checkout not found")
    def test_svgs_pass_the_hierarchy_instrument(self):
        r = subprocess.run([sys.executable, "-B", str(ROOT / "tools/showcase/verify_no_loss.py"), "--audit-svg", str(HIERARCHY)],
                           capture_output=True, text=True)
        self.assertIn("PASS  H14", r.stdout, r.stdout[-2000:])

    def test_no_pyc_tracked(self):
        self.assertFalse([p for p in F.git("ls-files").splitlines() if p.endswith(".pyc")])


if __name__ == "__main__":
    unittest.main()
