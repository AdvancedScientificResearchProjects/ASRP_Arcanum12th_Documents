"""Computed facts for the showcase pages and figures. Reads the files of this repository, never writes.

Ported from ASRP_Agents_Hierarchy tools/showcase/showcase_facts.py. Every number on README.md, README.ru.md,
guide/ and guide/figures/ comes from facts() or from the Hub model below. Requires PyYAML (the knowledge corner
files are YAML).

Inputs: documents/*/metadata.yaml, documents/*/content.{en,ru}.md, documents/*/images/*/metadata.yaml,
guide/data/shelves.yaml, guide/data/series.yaml, knowledge/documents/*.yaml, knowledge/findings/*.yaml, knowledge/claims.yaml,
knowledge/sources.yaml, knowledge/runs/*.yaml.
"""
from __future__ import annotations

import collections
import functools
import json
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
# Base of the showcase layer: the hub as on main right after PR #6 (knowledge corner), before the showcase layer.
# Pinned by commit id on the rewritten public history (2026-12-19). It has the same tree as the pre-rewrite commit
# e9b5329 that the old tag pre-showcase-2026-12 named; that tag and commit no longer exist on the remote.
BASE_COMMIT = "0e7df17dfe0024bfe914417389bbd58c01d475fe"
LANGS = ("en", "ru")
SHELVES = ROOT / "guide" / "data" / "shelves.yaml"
SERIES = ROOT / "guide" / "data" / "series.yaml"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def base_ref():
    """The pinned base commit (an ancestor of main, so every full clone has it)."""
    return BASE_COMMIT


def read_yaml(p: Path):
    return yaml.safe_load(p.read_text(encoding="utf-8"))


class Doc:
    def __init__(self, folder: Path, shelf: str):
        self.slug = folder.name
        self.folder = folder
        self.meta = read_yaml(folder / "metadata.yaml") or {}
        krec = ROOT / "knowledge" / "documents" / f"{self.slug}.yaml"
        self.kn = (read_yaml(krec) or {}).get("document", {}) if krec.exists() else {}
        self.langs = [lg for lg in LANGS if (folder / f"content.{lg}.md").exists()]
        # lang_actual: languages the text is really in, when a content.<lg>.md is only a placeholder copy.
        actual = self.meta.get("lang_actual")
        if actual:
            self.langs = [lg for lg in self.langs if lg in actual]
        titles = self.meta.get("titles") or {}
        self.title = {"en": titles.get("en") or self.kn.get("title_en") or self.slug,
                      "ru": titles.get("ru") or self.kn.get("title_ru") or titles.get("en") or self.slug}
        descs = self.meta.get("descriptions") or {}
        self.desc = {"en": (descs.get("en") or "").strip(), "ru": (descs.get("ru") or "").strip()}
        pub = self.meta.get("published_at")
        self.date = str(pub)[:10] if pub else None
        self.year = int(self.date[:4]) if self.date else None
        self.direct = self.meta.get("source") == "added-directly"
        self.cms_type = self.meta.get("type")
        self.genre = self.kn.get("genre")
        s = self.kn.get("series") or {}
        self.series = (s.get("id"), s.get("part")) if s else (None, None)
        self.words_by = {lg: len(re.findall(r"\w+", re.sub(r"<!-- /?claim:[^>]*-->", "",
                                                     (folder / f"content.{lg}.md").read_text(encoding="utf-8"))))
                         for lg in self.langs}
        self.words = max(self.words_by.values(), default=0)
        self.part = None          # (series id, part label, position) from guide/data/series.yaml, set by Hub
        self.img_records = self.img_local = self.img_missing = 0
        for im in sorted((folder / "images").glob("*/metadata.yaml")):
            rec = read_yaml(im) or {}
            self.img_records += 1
            lf = rec.get("local_file")
            if lf and (im.parent / lf).exists():
                self.img_local += 1
            elif rec.get("status") == "missing-source":
                self.img_missing += 1
        self.has_index = (folder / "index.md").exists()
        self.shelf = shelf
        self.findings: list[dict] = []

    def sort_key(self):
        return (self.date is None, self.date or "", self.series[0] or "", self.series[1] or 0, self.slug)


class Hub:
    def __init__(self):
        cfg = read_yaml(SHELVES)
        self.topics = cfg["topics"]
        self.topic = {t["id"]: t for t in self.topics}
        self.moved = cfg.get("moved") or {}
        self.series_names = cfg.get("series") or {}
        shelf_of = {}
        for t in self.topics:
            for s in t["texts"]:
                if s in shelf_of:
                    raise SystemExit(f"shelves.yaml: {s} is on two shelves")
                shelf_of[s] = t["id"]
        folders = sorted(p for p in (ROOT / "documents").iterdir() if p.is_dir())
        missing = [f.name for f in folders if f.name not in shelf_of]
        extra = sorted(set(shelf_of) - {f.name for f in folders})
        if missing or extra:
            raise SystemExit(f"shelves.yaml out of step with documents/: not listed {missing}, no folder {extra}")
        self.docs = [Doc(f, shelf_of[f.name]) for f in folders]
        self.by_slug = {d.slug: d for d in self.docs}
        for d in self.docs:
            kt = d.kn.get("topic")
            if kt and kt != d.shelf and d.slug not in self.moved:
                raise SystemExit(f"shelves.yaml: {d.slug} differs from its knowledge record ({kt}) without a reason "
                                 "under `moved`")
        scfg = read_yaml(SERIES) or {}
        self.series_list = scfg.get("series") or []
        self.series_unconfirmed = scfg.get("unconfirmed") or []
        for sr in self.series_list:
            for i, m in enumerate(sr["members"]):
                d = self.by_slug.get(m["slug"])
                if d is None:
                    raise SystemExit(f"series.yaml: {sr['id']}: no folder {m['slug']}")
                if d.part:
                    raise SystemExit(f"series.yaml: {m['slug']} is in two series")
                d.part = (sr["id"], str(m["part"]), i)
        self.series_by_id = {sr["id"]: sr for sr in self.series_list}
        k = ROOT / "knowledge"
        self.findings = []
        for fp in sorted((k / "findings").glob("*.yaml")):
            for f in (read_yaml(fp) or {}).get("findings") or []:
                f["_doc"] = fp.stem
                self.findings.append(f)
                if fp.stem in self.by_slug:
                    self.by_slug[fp.stem].findings.append(f)
        self.claims = (read_yaml(k / "claims.yaml") or {}).get("claims") or []
        self.sources = (read_yaml(k / "sources.yaml") or {}).get("sources") or []
        self.doc_records = len(list((k / "documents").glob("*.yaml")))
        self.runs = len(list((k / "runs").glob("*.yaml")))
        fdoc = {f"arcanum12th-documents:{f['id']}": f["_doc"] for f in self.findings}
        self.claim_docs = {c["id"]: sorted({fdoc[m["finding"]] for m in c.get("members") or [] if m["finding"] in fdoc})
                           for c in self.claims}

    def counts(self) -> dict:
        d = self.docs
        core = [f for f in self.findings if f.get("tier") == "core"]
        cs = collections.Counter(c["verification"]["record_status"] for c in self.claims)
        dated = [x.year for x in d if x.year]
        return {
            "texts": len(d),
            "both": sum(len(x.langs) == 2 for x in d),
            "ru_only": sum(x.langs == ["ru"] for x in d),
            "en_only": sum(x.langs == ["en"] for x in d),
            "img_records": sum(x.img_records for x in d),
            "img_local": sum(x.img_local for x in d),
            "img_missing": sum(x.img_missing for x in d),
            "shelves": len(self.topics),
            "first_year": min(dated), "last_year": max(dated),
            "undated": sum(x.year is None for x in d),
            "direct": sum(x.direct for x in d),
            "words": sum(x.words for x in d),
            "with_index": sum(x.has_index for x in d),
            "findings": len(self.findings), "core": len(core),
            "f_status": collections.Counter(f.get("record_status") for f in self.findings),
            "basis": collections.Counter(f.get("basis") for f in self.findings),
            "core_level": collections.Counter(f.get("evidence_level") for f in core),
            "max_core_level": max((f.get("evidence_level") for f in core), default="E0"),
            "sources": len(self.sources),
            "source_resolution": collections.Counter(s.get("resolution") for s in self.sources),
            "claims": len(self.claims), "claims_stated": cs.get("stated", 0), "claims_open": cs.get("open", 0),
            "moved": len(self.moved),
            "doc_records": self.doc_records, "runs": self.runs,
        }


@functools.lru_cache(maxsize=1)
def hub() -> Hub:
    return Hub()


def facts() -> dict:
    return hub().counts()


@functools.lru_cache(maxsize=1)
def _tag_files():
    return git("ls-tree", "-r", "--name-only", base_ref()).splitlines()


def tag_files():
    return list(_tag_files())


if __name__ == "__main__":
    print(json.dumps(facts(), indent=1, ensure_ascii=False, default=str))
