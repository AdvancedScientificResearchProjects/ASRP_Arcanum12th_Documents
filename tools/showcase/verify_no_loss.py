#!/usr/bin/env python3
"""Prove the showcase layer lost nothing. Stdlib only for the git checks; H8 reads the computed facts (PyYAML).
Never fetches Git LFS (compares git blob ids).

Ported from ASRP_Agents_Hierarchy tools/showcase/verify_no_loss.py. Differences, each forced by this hub:
  * the old page is one bilingual README.md (no README.ru.md at the base), so its segments and links must be present
    in BOTH new READMEs; README.ru.md is an added file;
  * the base is the pinned commit BASE_COMMIT (showcase_facts.py), an ancestor of main on the rewritten public
    history (the old tag pre-showcase-2026-12 and its pre-rewrite commit are gone; same tree);
  * the old README's text is removed from main on purpose (2026-12-19): the archive/ copy is deleted and the old page
    lives only in git history at the base commit. A "removed" entry in waivers.json (with the base README blob id and
    a reason) lets H6/H7 count old segments and links that are not on the new pages as removed, and lists the old
    anchors that are dropped (H15). The entry applies only while the base README blob equals the recorded id;
  * additions are allowed under guide/, tools/, tests/ (the hub had no tools/ or tests/ before), plus the
    paths listed with a reason under "added" in waivers.json;
  * code-block lines of the old README are whitespace-normalised like the page they are searched in (the
    hierarchy compares a stripped line with a normalised page, which can never match a line with inner runs of
    spaces, such as the old STRUCTURE tree);
  * a pre-existing file other than README.md may differ only if listed with a reason under "modified" in
    waivers.json (one pure broken-link fix);
  * a rename may be waived with a reason under "renamed" (from/to) in waivers.json (one portrait .bin -> .jpeg);
  * optional H14 runs the hierarchy's SVG instrument on guide/figures/*.svg (--audit-svg <hierarchy checkout>).

Hard checks (exit 1 on any failure):
  H1 the pinned base commit exists and is an ancestor of the ref
  H2 every path of the base exists at the ref with the same blob id, except README.md and waived files
  H3 the only modified files are README.md and waived files; nothing deleted or renamed
  H4 every added path is README.ru.md, lies under guide/, tools/, tests/, or is a waived addition
  H5 retired 2026-12-19 (it checked the byte-identical archive/ copy, which is deleted; see "removed")
  H6 every link / image target of the old README is present in README.md and in README.ru.md, waived, or removed
  H7 every segment (sentence, table cell, list item, heading) of the old README is present in README.md and in
     README.ru.md, waived with a reason in waivers.json, or removed (the "removed" entry, see above)
  H8 computed numbers on the pages equal the files (tools/showcase/showcase_facts.py)
  H9 forbidden wording absent from new pages and from waivers.json
  H10 EN and RU READMEs have the same heading structure; no unbalanced bold markers
  H11 no .pyc added
  H13 every SVG/raster of the base is covered by a FIGURES row
  H15 every anchor of the old README (GitHub heading slug) is on README.md and README.ru.md, as a heading or <a id>,
      unless the "removed" entry drops it (anchors of old sections with no counterpart on the current page)
  H14 (optional) every guide/figures/*.svg returns PASS on audit_svg (display width 830, minimum 9 px)
"""
import argparse
import hashlib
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
ADDED_OK = ("guide/", "tools/", "tests/")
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


# Invisible claim marks (ADR-0018 of ASRP_All_Memory) are the only addition allowed in a published text.
CLAIM_MARK = re.compile(rb"<!-- /?claim:([a-z0-9-]+(?:,[a-z0-9-]+)*) -->")
CODE = re.compile(rb"(?ms)^```.*?^```|`[^`\n]+`")


def strip_marks(data, grounds):
    """Text without its claim marks. A mark that knowledge/grounds.yaml does not declare, or one inside code (it would be
    visible there), stays, so the comparison fails."""
    declared = set(re.findall(rb"(?m)^- id: (\S+)$", grounds.split(b"\nedges:")[0]))
    if any(CLAIM_MARK.search(c) for c in CODE.findall(data)):
        return data
    return CLAIM_MARK.sub(lambda m: b"" if set(m.group(1).split(b",")) <= declared else m.group(), data)


def only_marks_added(base, ref, path):
    """True if a text body at ref equals the base bytes once its claim marks are removed."""
    if not re.fullmatch(r"documents/[^/]+/content\.(en|ru)\.md", path):
        return False
    try:
        grounds = git("cat-file", "blob", f"{ref}:knowledge/grounds.yaml", raw=True)
    except subprocess.CalledProcessError:
        return False
    return strip_marks(git("cat-file", "blob", f"{ref}:{path}", raw=True), grounds) == \
        git("cat-file", "blob", f"{base}:{path}", raw=True)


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
        anc = subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", sha, ref]).returncode == 0
        check("H1 base commit exists and is an ancestor of the ref", sha == F.BASE_COMMIT and anc, f"{sha[:12]} ancestor={anc}")
    except subprocess.CalledProcessError:
        check("H1 base commit exists and is an ancestor of the ref", False, F.BASE_COMMIT[:12])
        print("RESULT FAIL")
        return 1

    waivers = json.loads((HERE / "waivers.json").read_text(encoding="utf-8"))
    # an entry with sha256 covers only those bytes; any later change of the file needs a new entry
    wmod = {w["path"] for w in waivers.get("modified", []) if "sha256" not in w or
            hashlib.sha256(git("cat-file", "blob", f"{ref}:{w['path']}", raw=True)).hexdigest() == w["sha256"]}
    wadd = [w["path"] for w in waivers.get("added", [])]
    allowed_mod = {OLD} | wmod
    wren = {w["from"]: w["to"] for w in waivers.get("renamed", [])}

    t0, t1 = tree(base), tree(ref)
    marked = {p for p, v in t0.items() if p in t1 and t1[p] != v and p not in allowed_mod and only_marks_added(base, ref, p)}
    allowed_mod |= marked
    bad = [p for p, v in t0.items() if p not in allowed_mod and t1.get(p) != v and p not in wren]
    check("H2 all base files unchanged at ref (blob ids)", not bad, f"{len(t0)} files at base; {len(bad)} differ: {bad[:5]}; {len(wmod)} waived link fix; {len(marked)} with claim marks only")

    ns = [ln.split("\t") for ln in git("diff", "--name-status", "-M", base, ref).splitlines()]
    mod = sorted(x[1] for x in ns if x[0] == "M")
    other = [x for x in ns if x[0] not in ("M", "A") and not (x[0].startswith("R") and wren.get(x[1]) == x[2])]
    check("H3 only README.md (and waived fixes) modified, nothing deleted or renamed", set(mod) <= allowed_mod and not other,
          f"modified={mod} other={other[:3]}")
    added = sorted(x[1] for x in ns if x[0] == "A")
    stray = [p for p in added if p not in NEW and not p.startswith(ADDED_OK) and not any(p == w or (w.endswith("/") and p.startswith(w)) for w in wadd)]
    check("H4 added files only under guide/ tools/ tests/ or waived", not stray, f"{len(added)} added; stray: {stray[:5]}")

    print("----  H5 retired: the archive/ copy of the old README was deleted on purpose (see \"removed\" in waivers.json)")
    new = {n: git("cat-file", "blob", f"{ref}:{n}", raw=True).decode("utf-8") if n in t1 else "" for n in NEW}
    o = git("cat-file", "blob", f"{base}:{OLD}", raw=True).decode("utf-8")
    o_blob = git("rev-parse", f"{base}:{OLD}").strip()
    rem = [w for w in waivers.get("removed", []) if w.get("from") == OLD and w.get("reason") and w.get("blob") == o_blob]
    removed_ok = bool(rem)
    dropped_anchors = {a for w in rem for a in w.get("anchors", [])}
    lost_links, lost_segs, waived, nrem, nrem_links = [], [], 0, 0, 0
    for n in NEW:
        nn = norm(new[n])
        lw = {w["text"] for w in waivers["links"] if w["file"] == n}
        for ln in sorted(links(o)):
            if ln not in links(new[n]) and ln not in lw:
                if removed_ok:
                    nrem_links += 1
                    continue
                lost_links.append((n, ln))
        sw = [w for w in waivers["segments"] if w["file"] == n]
        for s in segments(o):
            if s in nn:
                continue
            if any(s.startswith(w["text"]) or w["text"] in s for w in sw):
                waived += 1
                continue
            if removed_ok:
                nrem += 1
                continue
            lost_segs.append((n, s[:110]))
    nl, nseg = len(links(o)), len(segments(o))
    check("H6 every old link/image target present in README.md and README.ru.md", not lost_links,
          f"{nl} targets x 2 pages; {nrem_links} removed on purpose; missing: {lost_links[:5]}")
    check("H7 every old segment present or waived", not lost_segs, f"{nseg} segments x 2 pages; {waived} waived; {nrem} removed on purpose (base README blob {o_blob[:12]}); missing {len(lost_segs)}: {lost_segs[:6]}")

    sys.path.insert(0, str(HERE))
    from build_pages import gh_slugs  # noqa: E402
    want_a = gh_slugs(o)
    miss_a = [(n, a) for n in NEW for a in want_a if a not in set(gh_slugs(new[n])) and a not in dropped_anchors]
    check("H15 every old README anchor kept on both READMEs or dropped by the removed entry", not miss_a,
          f"{len(want_a)} anchors x 2 pages; {len(dropped_anchors & set(want_a))} dropped; missing {miss_a[:4]}")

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
