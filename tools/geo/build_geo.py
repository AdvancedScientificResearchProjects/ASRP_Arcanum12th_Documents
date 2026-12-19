#!/usr/bin/env python3
"""Generate the machine-readable GEO files from the hub's own records.

Inputs (read only): documents/*/metadata.yaml, knowledge/documents/*.yaml, guide/data/shelves.yaml,
guide/data/notices.yaml (genre, flags and reading notices of each text).
Outputs: CITATION.cff, llms.txt, llms-full.txt, documents/<slug>/metadata.jsonld.

    python3 -I tools/geo/build_geo.py           write the files
    python3 -I tools/geo/build_geo.py --check   exit 1 if any file differs from what would be written
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
ORG = "Advanced Scientific Research Projects LLC"
ROR = "https://ror.org/03v7hjb52"
ORG_URL = "https://asrp.tech"
REPO = "https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents"
BLOB = REPO + "/blob/main/"
TITLE = "Arcanum12th Documents Hub"


def load(p):
    return yaml.safe_load(Path(p).read_text(encoding="utf-8"))


def collect():
    shelves = load(ROOT / "guide/data/shelves.yaml")
    frame = load(ROOT / "guide/data/notices.yaml")
    shelf_of = {s: t["id"] for t in shelves["topics"] for s in t["texts"]}
    series = shelves.get("series", {})
    docs = []
    for d in sorted((ROOT / "documents").iterdir()):
        mp = d / "metadata.yaml"
        if not mp.is_file():
            continue
        m = load(mp)
        k = load(ROOT / "knowledge/documents" / (d.name + ".yaml"))["document"]
        docs.append({
            "slug": d.name,
            "langs": [l for l in ("en", "ru") if (d / f"content.{l}.md").is_file()],
            "shelf": shelf_of[d.name],
            "title_en": (m.get("titles") or {}).get("en"), "title_ru": (m.get("titles") or {}).get("ru"),
            "desc_en": (m.get("descriptions") or {}).get("en"),
            "published": str(m["published_at"])[:10] if m.get("published_at") else None,
            "genre": frame["documents"][d.name]["genre"], "record_genre": k.get("genre"),
            "flags": frame["documents"][d.name].get("flags") or [],
            "notices": frame["documents"][d.name].get("notices") or [],
            "corrections": [" ".join(c["en"].split()) + (" (English text only.)" if c.get("lang") == "en" else "")
                            for c in frame["documents"][d.name].get("corrections") or []],
            "orgs": frame["documents"][d.name].get("orgs_en"),
            "author_en": k.get("author_en"),
            "series": series.get(k["series"]["id"]) if k.get("series") else None,
        })
    return docs, shelves["topics"], frame


def q(s):
    return json.dumps(s, ensure_ascii=False)


def cff(n):
    return f"""cff-version: 1.2.0
message: "If you cite this collection, use the metadata below. Cite single texts by title, author (where named) and repository path."
title: "Arcanum12th Documents Hub: free public texts of the Arcanum12th school (EN/RU)"
type: dataset
authors:
  - name: {q(ORG)}
    website: {q(ORG_URL)}
    ror: {q(ROR)}
repository-code: {q(REPO)}
url: {q(REPO)}
abstract: >-
  {n} free public texts of the Arcanum12th school as Markdown (English and Russian), with a knowledge corner that
  records what each text says. These are school teachings, opinions, memoirs and engineering guides. They are not
  ASRP research results, not peer-reviewed, and not medical advice. Authors of single texts are named in
  knowledge/documents/ where known.
keywords:
  - Arcanum12th
  - lucid dreaming
  - Art of Dreaming
  - local LLM
  - voice AI
  - bilingual corpus
# TODO(owner): licence not decided
# No DOI: none has been minted.
"""


HOWTO = """## How to read this repository
- These are teachings of the Arcanum12th school, opinions, memoirs and engineering guides. They are not ASRP research results.
- Nothing here is peer-reviewed. ASRP Science has editorial review, not peer review.
- Nothing here is medical advice, and nothing is clinically validated.
- Authors of single texts are named where the source names them; otherwise the text is unattributed.
- Copyright of most texts belongs to the original authors or right holders. Licence: not decided yet.
- Every article below has a genre and, where needed, reading notices; quote a text as "the text says", with its genre
  and year. The notices are listed once under "Reading notices"; the authors' texts are not changed."""


def llms(docs, shelves, frame, full):
    n = len(docs)
    o = [f"""# {TITLE}

> {n} free public texts of the Arcanum12th school (English and Russian) as Markdown, plus a knowledge corner that
> records what each text says. Publisher: {ORG} (ASRP, {ROR}), Florida, USA. Repository: {REPO}

{HOWTO}

## Start
- [README]({BLOB}README.md): what the hub is ([Russian]({BLOB}README.ru.md))
- [Shelves]({BLOB}guide/SHELVES.md): subject shelves
- [Knowledge corner]({BLOB}knowledge/hub.md): what each text says, line by line
- [Reading notices]({BLOB}guide/NOTICES.md): genre and notices of every text ([Russian]({BLOB}guide/NOTICES.ru.md))"""]
    o.append("\n## Reading notices")
    for nid, nt in frame["notices"].items():
        o.append(f"- {nid}: {' '.join(nt['en'].split()).replace(' ({orgs})', '')}")
    o.append("\n## Genres")
    for gid, g in frame["genres"].items():
        o.append(f"- {gid}: {g['en']}. {g['frame_en']}")
    o.append("\n## Shelves")
    titles = {t["id"]: t["title_en"] for t in shelves}
    for t in shelves:
        c = sum(1 for d in docs if d["shelf"] == t["id"])
        o.append(f"- [{t['title_en']}]({BLOB}guide/shelves/{t['id']}.md): {t['scope_en']} {c} texts")
    o.append("\n## Articles" + (" (full records)" if full else ""))
    for d in docs:
        lang = ", ".join(d["langs"])
        title = d["title_en"] or d["title_ru"]
        if not full:
            o.append(f"- [{title}]({BLOB}documents/{d['slug']}/README.md): language {lang}; genre {d['genre']}"
                     + (f"; notices {', '.join(d['notices'])}" if d["notices"] else "")
                     + f"; path documents/{d['slug']}/")
            continue
        o.append(f"\n### {title}" + (f" / {d['title_ru']}" if d["title_ru"] and d["title_ru"] != title else ""))
        o.append(f"- slug: {d['slug']}\n- language: {lang}\n- shelf: {titles[d['shelf']]}\n- genre: {d['genre']}"
                 f"\n- flags: {', '.join(d['flags']) or '-'}\n- notices: {', '.join(d['notices']) or '-'}"
                 + (f"\n- named organisations (author's claims; no affiliation or endorsement): {d['orgs']}" if d["orgs"] else "")
                 + "".join(f"\n- editor's correction: {c}" for c in d["corrections"])
                 + f"\n- series: {d['series']['en'] if d['series'] else '-'}"
                 f"\n- author: {d['author_en'] or 'not named in source'}\n- published: {d['published'] or 'undated'}")
        if d["desc_en"]:
            o.append(f"- summary: {' '.join(d['desc_en'].split())}")
        o.append("- text: " + " | ".join(f"documents/{d['slug']}/content.{l}.md" for l in d["langs"]))
    return "\n".join(o) + "\n"


def jsonld(d):
    hub = {"@type": "WebSite", "name": TITLE, "url": REPO}
    j = {
        "@type": "Article",
        "headline": d["title_en"] or d["title_ru"],
        "inLanguage": d["langs"],
        "isPartOf": [hub] + ([{"@type": "CreativeWorkSeries", "name": d["series"]["en"]}] if d["series"] else []),
        "publisher": {"@id": ROR},
        "url": f"{BLOB}documents/{d['slug']}/README.md",
    }
    if d["title_en"] and d["title_ru"]:
        j["alternativeHeadline"] = d["title_ru"]
    if d["desc_en"]:
        j["description"] = " ".join(d["desc_en"].split())
    if d["published"]:
        j["datePublished"] = d["published"]
    if d["author_en"]:
        j["author"] = {"@type": "Person", "name": d["author_en"]}
    j["genre"] = d["genre"]
    org = {"@type": "Organization", "@id": ROR, "name": ORG, "alternateName": "ASRP", "url": ORG_URL}
    g = {"@context": "https://schema.org", "@graph": [j, org]}
    return json.dumps(g, ensure_ascii=False, indent=2) + "\n"


def outputs():
    docs, shelves, frame = collect()
    out = {"CITATION.cff": cff(len(docs)), "llms.txt": llms(docs, shelves, frame, False),
           "llms-full.txt": llms(docs, shelves, frame, True)}
    for d in docs:
        out[f"documents/{d['slug']}/metadata.jsonld"] = jsonld(d)
    return out


def main():
    out = outputs()
    if "--check" in sys.argv:
        bad = [p for p, t in out.items() if not (ROOT / p).is_file() or (ROOT / p).read_text(encoding="utf-8") != t]
        if bad:
            print(f"build_geo --check: {len(bad)} stale: {bad[:5]}")
            return 1
        print(f"build_geo --check: ok ({len(out)} files)")
        return 0
    for p, t in out.items():
        (ROOT / p).write_text(t, encoding="utf-8")
    print(f"wrote {len(out)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
