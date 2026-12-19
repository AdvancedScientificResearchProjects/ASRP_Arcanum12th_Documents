#!/usr/bin/env python3
"""Prove the showcase layer lost nothing. Stdlib only for the git checks; H8 reads the computed facts (PyYAML).
Never fetches Git LFS (compares git blob ids).

Ported from ASRP_Agents_Hierarchy tools/showcase/verify_no_loss.py. Differences, each forced by this hub:
  * the old page is one bilingual README.md (no README.ru.md at the base), so its segments and links must be present
    in BOTH new READMEs; README.ru.md is an added file;
  * the base is tag pre-showcase-2026-12, created on the pinned commit TAG_COMMIT (showcase_facts.py); a clone
    without the tag is checked against the pinned commit;
  * additions are allowed under archive/, guide/, tools/, tests/ (the hub had no tools/ or tests/ before), plus the
    paths listed with a reason under "added" in waivers.json;
  * code-block lines of the old README are whitespace-normalised like the page they are searched in (the
    hierarchy compares a stripped line with a normalised page, which can never match a line with inner runs of
    spaces, such as the old STRUCTURE tree);
  * a pre-existing file other than README.md may differ only if listed with a reason under "modified" in
    waivers.json (one pure broken-link fix);
  * a rename may be waived with a reason under "renamed" (from/to) in waivers.json (one portrait .bin -> .jpeg);
  * optional H14 runs the hierarchy's SVG instrument on guide/figures/*.svg (--audit-svg <hierarchy checkout>).

Hard checks (exit 1 on any failure):
  H1 base tag (or pinned commit) exists; the tag, if present, points at the pinned commit
  H2 every path of the base exists at the ref with the same blob id, except README.md and waived files
  H3 the only modified files are README.md and waived files; nothing deleted or renamed
  H4 every added path is README.ru.md, lies under archive/, guide/, tools/, tests/, or is a waived addition
  H5 archive/ README is byte-identical to the base blob
  H6 every link / image target of the old README is present in README.md and in README.ru.md, waived, or moved
  H7 every segment (sentence, table cell, list item, heading) of the old README is present in README.md and in
     README.ru.md, waived with a reason in waivers.json, or moved: listed under "moved" in waivers.json (with a
     reason), present in the byte-identical archive copy (H5), and the page links to that archive copy
  H8 computed numbers on the pages equal the files (tools/showcase/showcase_facts.py)
  H9 forbidden wording absent from new pages and from waivers.json
  H10 EN and RU READMEs have the same heading structure; no unbalanced bold markers
  H11 no .pyc added
  H13 every SVG/raster of the base is covered by a FIGURES row
  H15 every anchor of the old README (GitHub heading slug) is on README.md and README.ru.md, as a heading or <a id>
  H14 (optional) every guide/figures/*.svg returns PASS on audit_svg (display width 830, minimum 9 px)
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import showcase_facts as F  # noqa: E402

ROOT = F.ROOT
OLD = "README.md"
NEW = ("README.md", "README.ru.md")
ADDED_OK = ("archive/", "guide/", "tools/", "tests/")
ARCHIVE = {"README.md": "archive/README_2026-12-13_pre-showcase.md"}
FORBIDDEN = ["ASRP memory", "memory records", "owner ruling", "решение владельца", "memory-policy"]
failures = []


def git(*a, raw=False):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, check=True)
    return r.stdout if raw else r.stdout.decode("utf-8", "surrogateescape")


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  -- {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def tree(ref):
    out = {}
    for line in git("ls-tree", "-r", "-z", ref).split("\0"):
        if not line:
            continue
        meta, path = line.split("\t", 1)
        mode, typ, oid = meta.split()
        out[path] = (mode, oid)
    return out


def norm(s):
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def segments(md):
    segs = []
    in_code = False
    for line in md.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            segs.append(norm(line))  # the page text is whitespace-normalised before the search, so the segment is too
            continue
        if not line.strip() or re.match(r"^\|[-: |]+\|$", line.strip()):
            continue
        if line.startswith("|"):
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
        else:
            parts = [re.sub(r"^(#+\s+|[-*]\s+|>\s*)", "", line.strip())]
        for part in parts:
            for sent in re.split(r"(?<=[.!?])\s+(?=[A-ZА-Я*\[`(])", part):
                sent = norm(sent)
                if len(sent) >= 12:
                    segs.append(sent)
    return segs


def links(md):
    return set(re.findall(r"\]\(([^)\s]+)\)", md)) | set(re.findall(r'(?:src|srcset)="([^"]+)"', md))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--audit-svg", metavar="HIERARCHY", help="ASRP_Agents_Hierarchy checkout: run audit_svg (H14)")
    args = ap.parse_args()
    ref = args.ref

    base = F.base_ref()
    try:
        sha = git("rev-parse", "--verify", base + "^{commit}").strip()
        ok = sha == F.TAG_COMMIT
        check("H1 base tag exists", ok, f"{base} -> {sha[:12]}" + ("" if base == F.TAG else " (tag absent in this clone; pinned commit used)"))
    except subprocess.CalledProcessError:
        check("H1 base tag exists", False, f"{F.TAG} / {F.TAG_COMMIT[:12]}")
        print("RESULT FAIL")
        return 1

    waivers = json.loads((HERE / "waivers.json").read_text(encoding="utf-8"))
    wmod = {w["path"] for w in waivers.get("modified", [])}
    wadd = [w["path"] for w in waivers.get("added", [])]
    allowed_mod = {OLD} | wmod
    wren = {w["from"]: w["to"] for w in waivers.get("renamed", [])}

    t0, t1 = tree(base), tree(ref)
    bad = [p for p, v in t0.items() if p not in allowed_mod and t1.get(p) != v and p not in wren]
    check("H2 all base files unchanged at ref (blob ids)", not bad, f"{len(t0)} files at base; {len(bad)} differ: {bad[:5]}; {len(wmod)} waived link fix")

    ns = [ln.split("\t") for ln in git("diff", "--name-status", "-M", base, ref).splitlines()]
    mod = sorted(x[1] for x in ns if x[0] == "M")
    other = [x for x in ns if x[0] not in ("M", "A") and not (x[0].startswith("R") and wren.get(x[1]) == x[2])]
    check("H3 only README.md (and waived fixes) modified, nothing deleted or renamed", set(mod) <= allowed_mod and not other,
          f"modified={mod} other={other[:3]}")
    added = sorted(x[1] for x in ns if x[0] == "A")
    stray = [p for p in added if p not in NEW and not p.startswith(ADDED_OK) and not any(p == w or (w.endswith("/") and p.startswith(w)) for w in wadd)]
    check("H4 added files only under archive/ guide/ tools/ tests/ or waived", not stray, f"{len(added)} added; stray: {stray[:5]}")

    ok5 = True
    for name, arch in ARCHIVE.items():
        a = git("cat-file", "blob", f"{ref}:{arch}", raw=True) if arch in t1 else None
        b = git("cat-file", "blob", f"{base}:{name}", raw=True)
        ok5 &= a == b
    check("H5 archive README byte-identical to base", ok5)

    new = {n: git("cat-file", "blob", f"{ref}:{n}", raw=True).decode("utf-8") if n in t1 else "" for n in NEW}
    o = git("cat-file", "blob", f"{base}:{OLD}", raw=True).decode("utf-8")
    moved = {}
    for w in waivers.get("moved", []):
        if w["from"] == OLD and w.get("reason") and w["to"] in t1 and ARCHIVE.get(OLD) == w["to"] and ok5:
            arch_text = git("cat-file", "blob", f"{ref}:{w['to']}", raw=True).decode("utf-8")
            for n in w.get("pages", NEW):
                if f"]({w['to']})" in new.get(n, ""):
                    moved[n] = arch_text
    lost_links, lost_segs, waived, nmoved = [], [], 0, 0
    for n in NEW:
        nn = norm(new[n])
        arch_n = moved.get(n)
        lw = {w["text"] for w in waivers["links"] if w["file"] == n}
        for ln in sorted(links(o)):
            if ln not in links(new[n]) and ln not in lw:
                if arch_n is not None and ln in links(arch_n):
                    continue
                lost_links.append((n, ln))
        sw = [w for w in waivers["segments"] if w["file"] == n]
        for s in segments(o):
            if s in nn:
                continue
            if any(s.startswith(w["text"]) or w["text"] in s for w in sw):
                waived += 1
                continue
            if arch_n is not None and s in norm(arch_n):
                nmoved += 1
                continue
            lost_segs.append((n, s[:110]))
    nl, nseg = len(links(o)), len(segments(o))
    check("H6 every old link/image target present in README.md and README.ru.md", not lost_links,
          f"{nl} targets x 2 pages; missing: {lost_links[:5]}")
    check("H7 every old segment present or waived", not lost_segs, f"{nseg} segments x 2 pages; {waived} waived; {nmoved} moved to {ARCHIVE[OLD]}; missing {len(lost_segs)}: {lost_segs[:6]}")

    sys.path.insert(0, str(HERE))
    from build_pages import gh_slugs  # noqa: E402
    want_a = gh_slugs(o)
    miss_a = [(n, a) for n in NEW for a in want_a if a not in set(gh_slugs(new[n]))]
    check("H15 every old README anchor kept on both READMEs", not miss_a, f"{len(want_a)} anchors x 2 pages; missing {miss_a[:4]}")

    f = F.facts()
    common = [f"| {f['texts']} |", f"| {f['both']} / {f['ru_only']} / {f['en_only']} |", f"| {f['shelves']} |",
              f"| {f['img_records']} / {f['img_local']} / {f['img_missing']} |", f"/ {f['core']} / {f['sources']} |",
              f"| {f['claims_stated']} / {f['claims_open']} |", f"{f['first_year']}–{f['last_year']}"]
    want = {"README.md": common + [f"| {f['words']:,} |", f"| {f['findings']:,} /"],
            "README.ru.md": common + [f"| {f['words']:,} |".replace(",", " "), f"| {f['findings']:,} /".replace(",", " ")]}
    miss = [(n, w) for n, ws in want.items() for w in ws if w not in new[n]]
    check("H8 computed numbers on the pages equal the files", not miss, str(miss[:3]))

    pages = dict(new)
    for p in t1:
        if p.startswith("guide/") and p.endswith(".md"):
            pages[p] = git("cat-file", "blob", f"{ref}:{p}", raw=True).decode("utf-8")
    wtxt = (HERE / "waivers.json").read_text(encoding="utf-8")
    hits = [(p, w) for p, t in pages.items() for w in FORBIDDEN if w.lower() in t.lower()] + \
           [("waivers.json", w) for w in FORBIDDEN if w.lower() in wtxt.lower()]
    check("H9 forbidden wording absent", not hits, str(hits[:3]))

    def shape(md):
        out, in_code = [], False
        for line in md.split("\n"):
            if line.startswith("```"):
                in_code = not in_code
            m = None if in_code else re.match(r"^(#{1,6}) ", line)
            if m:
                out.append(len(m.group(1)))
        return out
    bold = [n for n, t in new.items() if t.count("**") % 2]
    check("H10 EN/RU heading structure equal; bold balanced", shape(new["README.md"]) == shape(new["README.ru.md"]) and not bold,
          f"EN headings {len(shape(new['README.md']))} RU {len(shape(new['README.ru.md']))} unbalanced {bold}")
    check("H11 no .pyc added", not [p for p in added if p.endswith(".pyc")])

    figs = ""
    for n in ("guide/FIGURES.md", "guide/FIGURES.ru.md"):
        figs += git("cat-file", "blob", f"{ref}:{n}", raw=True).decode("utf-8") if n in t1 else ""
    prefixes = set()
    for tok in re.findall(r"`([^`]+)`", figs):
        for part in tok.split(" · "):
            prefixes.add(part.strip().split("*")[0])
    figs_all = [p for p in t0 if p.lower().endswith((".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp"))]
    unlisted = [p for p in figs_all if not any(p == x or p.startswith(x) for x in prefixes if x)]
    check("H13 every SVG/raster of the base is covered by a FIGURES row", not unlisted, f"{len(figs_all)} figures; unlisted {len(unlisted)}: {unlisted[:6]}")

    if args.audit_svg:
        sys.path.insert(0, str(Path(args.audit_svg) / "src"))
        from asrp_hierarchy.actions.design_media import audit_svg  # noqa: E402
        svgs = sorted(p for p in t1 if p.startswith("guide/figures/") and p.endswith(".svg"))
        res = {p: audit_svg(ROOT / p, display_width=830, min_px=9) for p in svgs}
        bad14 = {p: r["findings"][:2] for p, r in res.items() if r["verdict"] != "PASS"}
        check("H14 guide/figures SVGs PASS audit_svg", svgs and not bad14, f"{len(svgs) - len(bad14)} PASS of {len(svgs)}; {bad14}")

    print("RESULT " + ("FAIL" if failures else "PASS"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
