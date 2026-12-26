#!/usr/bin/env python3
"""Build the hub knowledge views from knowledge/ (ADR-0006 D10, visibility D13), in English and Russian.

    python3 tools/build_knowledge_views.py           # write knowledge/views/*, append the change feed
    python3 tools/build_knowledge_views.py --check   # exit 1 if any view is stale (nothing is written)

This is a content hub: one corner (this repository's knowledge/), whose findings are about texts, plus links to
research corners in other repositories. The D10 views are adapted to that shape:

  evidence-map     per text: findings, core findings by level, rejected records       (D10 evidence map)
  claims           claims about the whole corpus, stated and open, by kind; tensions    (D10 graph, contradictions)
  weak-supports    theses resting only on E0 or on rejected records                    (D10 weak critical supports)
  sources          sources by reach; what falls if one falls; heavily used, unresolved  (D10 blast radius, gaps)
  circular         the author's own publications as sources; ASRP-affiliated findings   (D10 circular citations)
  research-links   links from texts to research corners                                 (D10 graph, D13)
  changes          status changes since the previous build                              (D10 change feed)
  stale            findings not re-checked within a year of the corner's last check      (D10 stale)
  public-brief     what can honestly be said outside about each text                    (D10 public brief)

Visibility (D13): .asrp/knowledge-views.yaml. hub_public: false shows everything. hub_public: true shows links to a
research corner not listed in public_corners only as the fact of the link (corner and id), without its note text.
Nothing in knowledge/views/ is written by hand. Requires PyYAML.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
K = ROOT / "knowledge"
OUT = K / "views"
CONFIG = ROOT / ".asrp" / "knowledge-views.yaml"
CORNER = "arcanum12th-documents"
GEN = "tools/build_knowledge_views.py"
LEVELS = ["E0", "E1", "E2", "E3", "E4"]
STALE_DAYS = 365

VIEWS = ["evidence-map", "claims", "weak-supports", "sources", "circular", "research-links", "changes", "stale",
         "public-brief"]
TITLE = {
    "evidence-map": ("Evidence map", "Карта доказательности"),
    "claims": ("Claims about the whole corpus", "Утверждения о корпусе в целом"),
    "weak-supports": ("Weak supports", "Слабые опоры"),
    "sources": ("Sources the texts lean on", "Источники, на которые опираются тексты"),
    "circular": ("Own publications and self-support", "Собственные публикации и опора на себя"),
    "research-links": ("Links to ASRP research", "Связи с исследованиями ASRP"),
    "changes": ("Change feed", "Лента изменений"),
    "stale": ("Not re-checked", "Давно не перепроверено"),
    "public-brief": ("Public brief", "Публичный бриф"),
}
WHAT = {
    "evidence-map": ("Per text: how many findings, how strong the core ones are, how many records were rejected.",
                     "По каждому тексту: сколько находок, насколько сильны основные, сколько записей отклонено."),
    "claims": ("The hub's claims about the corpus, stated (passed a check) and open (failed it), grouped by kind.",
               "Утверждения хаба о корпусе: stated (прошли проверку) и open (не прошли), по видам."),
    "weak-supports": ("Theses of texts that rest only on claimed-only (E0) findings or on a rejected record.",
                      "Тезисы текстов, которые держатся только на заявленных (E0) находках или на отклонённой записи."),
    "sources": ("Sources cited by the most texts, what rests on each, and the heavily used ones nobody identified.",
                "Источники, которые цитирует больше всего текстов, что на каждом держится, и неопознанные из них."),
    "circular": ("Where the texts rest on the author's own publications or on ASRP itself.",
                 "Где тексты опираются на собственные публикации автора или на саму ASRP."),
    "research-links": ("Which texts link to which research corners, and how.",
                       "Какие тексты связаны с какими исследовательскими уголками и как."),
    "changes": ("What changed in record statuses and levels between builds of these views.",
                "Что изменилось в статусах и уровнях записей между сборками этих видов."),
    "stale": ("Findings not re-checked within a year of the corner's latest check.",
              "Находки, не перепроверенные в течение года до последней проверки уголка."),
    "public-brief": ("What can honestly be said outside about each text, and what cannot.",
                     "Что можно честно сказать вовне о каждом тексте и чего нельзя."),
}
GENRE = {
    "memoir": ("memoir", "воспоминания"), "practice-guide": ("practice guide", "практическое руководство"),
    "course-fragment": ("course fragment", "фрагмент курса"), "explainer": ("explainer", "объяснение"),
    "opinion": ("opinion", "мнение"), "hypothesis-essay": ("hypothesis essay", "эссе-гипотеза"),
    "review": ("review", "обзор"), "reference": ("reference", "справка"), "news": ("notice", "объявление"),
}


class Yaml12(yaml.SafeLoader):
    """Only true/false are booleans: yes/no stay strings, as the knowledge schemas expect."""


Yaml12.yaml_implicit_resolvers = {k: [(t, r) for t, r in v if t != "tag:yaml.org,2002:bool"]
                                  for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
Yaml12.add_implicit_resolver("tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
                             list("tTfF"))


def ry(p: Path):
    return yaml.load(p.read_text(encoding="utf-8"), Loader=Yaml12) if p.exists() else None


def esc(s) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def entry(first: str, pairs) -> str:
    """One list entry instead of a table row ('first — label: value · ...'): a table wider than a phone screen
    (390 px) scrolls sideways, a list does not. Every cell of the former row is kept."""
    return f"- {first} — " + " · ".join(f"{k}: {v}" if k else f"{v}" for k, v in pairs)


def i(lang: str) -> int:
    return 0 if lang == "en" else 1


# ------------------------------------------------------------------ model

class Corner:
    def __init__(self, root: Path = ROOT):
        k = root / "knowledge"
        self.docs = {}
        for p in sorted((k / "documents").glob("*.yaml")):
            d = (ry(p) or {}).get("document") or {}
            d["_slug"] = p.stem
            self.docs[p.stem] = d
        self.findings = []
        for p in sorted((k / "findings").glob("*.yaml")):
            for f in (ry(p) or {}).get("findings") or []:
                f["_doc"] = p.stem
                self.findings.append(f)
        self.fid = {(f["_doc"], f["id"]): f for f in self.findings}
        self.fglobal = {f"{CORNER}:{f['id']}": f for f in self.findings}
        self.sources = (ry(k / "sources.yaml") or {}).get("sources") or []
        self.claims = (ry(k / "claims.yaml") or {}).get("claims") or []
        self.manifest = ry(k / "manifest.yaml") or {}

    def doc_findings(self, slug):
        return [f for f in self.findings if f["_doc"] == slug]


def config() -> dict:
    c = ry(CONFIG) or {}
    return {"hub_public": bool(c.get("hub_public", False)), "public_corners": list(c.get("public_corners") or [])}


def state_of(c: Corner) -> dict:
    s = {f"{f['_doc']}/{f['id']}": [f.get("record_status"), f.get("evidence_level"), f.get("tier")]
         for f in c.findings}
    s.update({f"claim/{x['id']}": [x["verification"]["record_status"], x["verification"]["evidence_level"], "claim"]
              for x in c.claims})
    return dict(sorted(s.items()))


# ------------------------------------------------------------------ page frame

def frame(view: str, lang: str, body: list[str]) -> str:
    sfx = "" if lang == "en" else ".ru"
    other = f"{view}.ru.md" if lang == "en" else f"{view}.md"
    sw = f"English | [Русский]({other})" if lang == "en" else f"[English]({other}) | Русский"
    hub, idx = ("Hub", "Knowledge views") if lang == "en" else ("Хаб", "Виды уголка знаний")
    gen = (f"Generated by `{GEN}` from `knowledge/`. Do not edit by hand." if lang == "en" else
           f"Создано скриптом `{GEN}` из `knowledge/`. Не править руками.")
    head = (f"<!-- {gen} -->\n\n> [{hub}](../../README{sfx}.md) › [{idx}](README{sfx}.md) › "
            f"{TITLE[view][i(lang)]} · {sw}\n\n# {TITLE[view][i(lang)]}\n\n{WHAT[view][i(lang)]}\n")
    return head + "\n" + "\n".join(body).rstrip() + "\n"


def tlink(c: Corner, slug: str, lang: str) -> str:
    d = c.docs.get(slug, {})
    title = d.get(f"title_{lang}") or d.get("title_en") or slug
    # card with the reading frame (showcase layer): guide/texts/<slug>.md (English) or <slug>.ru.md (Russian)
    target = f"../../guide/texts/{slug}.md" if lang == "en" else f"../../guide/texts/{slug}.ru.md"
    return f"[{esc(title)}]({target})"


# ------------------------------------------------------------------ views

def v_evidence(c: Corner, lang: str) -> list[str]:
    out = []
    core = [f for f in c.findings if f.get("tier") == "core"]
    lv = collections.Counter(f.get("evidence_level") for f in core)
    top = max((f.get("evidence_level") for f in core), default="E0")
    if lang == "en":
        out.append(f"{len(c.findings)} findings in {len(c.docs)} text records; {len(core)} core. Core findings by "
                   "level: " + " · ".join(f"{L} {lv.get(L, 0)}" for L in LEVELS) + f". Highest core level: {top}.\n")
        cols = ("findings", "core E0", "core E1", "core E2+", "rejected records (open)")
    else:
        out.append(f"{len(c.findings)} находок в {len(c.docs)} записях о текстах; основных {len(core)}. Основные по "
                   "уровням: " + " · ".join(f"{L} {lv.get(L, 0)}" for L in LEVELS) +
                   f". Самый высокий уровень основной находки: {top}.\n")
        cols = ("находок", "основных E0", "основных E1", "основных E2+", "отклонённых записей (open)")
    for slug in sorted(c.docs, key=lambda s: -len(c.doc_findings(s))):
        fs = c.doc_findings(slug)
        cf = [f for f in fs if f.get("tier") == "core"]
        cl = collections.Counter(f.get("evidence_level") for f in cf)
        hi = sum(v for k, v in cl.items() if k not in ("E0", "E1"))
        op = sum(f.get("record_status") == "open" for f in fs)
        out.append(entry(tlink(c, slug, lang), zip(cols, (len(fs), cl.get('E0', 0), cl.get('E1', 0), hi, op))))
    return out


def claim_kind(x) -> str:
    m = re.search(r"kind: ([\w-]+)", x.get("notes_en") or "")
    return m.group(1) if m else "other"


def v_claims(c: Corner, lang: str) -> list[str]:
    st = collections.Counter(x["verification"]["record_status"] for x in c.claims)
    out = []
    if lang == "en":
        out.append(f"{len(c.claims)} claims in [`claims.yaml`](../claims.yaml): stated {st.get('stated', 0)}, open "
                   f"{st.get('open', 0)}. A claim is about the corpus (what several texts say), never about whether a "
                   "teaching is true. `stated`: passed an independent semantic check. `open`: failed it; the "
                   "checker's note says what failed and what narrower wording would hold. An open claim is a lead.\n")
    else:
        out.append(f"{len(c.claims)} утверждений в [`claims.yaml`](../claims.yaml): stated {st.get('stated', 0)}, "
                   f"open {st.get('open', 0)}. Утверждение говорит о корпусе (что говорят несколько текстов), а не о "
                   "том, истинно ли учение. `stated`: прошло независимую смысловую проверку. `open`: не прошло; в "
                   "заметке проверяющего сказано, что не так и какая более узкая формулировка устояла бы (заметки — "
                   "на английском, в `claims.yaml`). Открытое утверждение — это зацепка.\n")
    kinds = collections.Counter(claim_kind(x) for x in c.claims)
    tension = [x for x in c.claims if claim_kind(x) in ("contradiction", "tension", "drift")]
    if tension:
        out.append("## " + ("Contradictions, tensions and drift" if lang == "en" else
                            "Противоречия, напряжения и дрейф") + "\n")
        for x in tension:
            out.append(f"- `{x['verification']['record_status']}` · `{claim_kind(x)}` · `{x['id']}`: "
                       f"{esc(x['claim_' + lang])}")
        out.append("")
    for kind, _ in kinds.most_common():
        xs = [x for x in c.claims if claim_kind(x) == kind]
        out.append(f"## {kind} · {len(xs)}\n")
        for x in sorted(xs, key=lambda x: (x["verification"]["record_status"] != "stated", x["id"])):
            v = x["verification"]
            out.append(f"- `{v['record_status']}` · {v['evidence_level']} · `{x['id']}`: {esc(x['claim_' + lang])}")
            if lang == "en" and v["record_status"] == "open" and v.get("notes"):
                out.append(f"  - Checker: {esc(v['notes'])}")
        out.append("")
    return out


# The one wording of what `proven` means wherever a view shows the status (same as tools/showcase/build_pages.py
# PROVEN_GLOSS). Readers see documented; the schema value `proven` is not renamed (owner decision 2026-12-21).
WORD = ({"proven": "documented"}, {"proven": "задокументировано", "stated": "заявлено", "open": "открыто", "refuted": "опровергнуто"})
PROVEN_GLOSS = ('`documented` (stored as `proven`) = checked against the text: the text says this, not that it is true',
                "`задокументировано` (в данных `proven`) = сверено с текстом: текст это говорит, а не «это истинно»")


def v_weak(c: Corner, lang: str) -> list[str]:
    sup = collections.Counter()
    rows, rejected = [], []
    for slug, d in sorted(c.docs.items()):
        rs = [c.fid.get((slug, r["finding"])) for r in d.get("rests_on") or []]
        missing = sum(f is None for f in rs)
        rs = [f for f in rs if f]
        sup.update(f"{WORD[lang != 'en'].get(f.get('record_status'), f.get('record_status'))} {f.get('evidence_level')}" for f in rs)
        rej = [f["id"] for f in rs if f.get("record_status") == "open"]
        if rej or missing:
            rejected.append((slug, rej, missing))
        if rs and all(f.get("evidence_level") == "E0" for f in rs):
            st = sum(f.get("record_status") == "stated" for f in rs)
            rows.append((slug, len(rs), st))
    out = []
    if lang == "en":
        out.append("A text record names the findings its thesis rests on (`rests_on`). Those supports, by record "
                   "status and level: " + " · ".join(f"{k} {v}" for k, v in sup.most_common()) +
                   f" ({PROVEN_GLOSS[0]}).\n")
        out.append(f"- Theses resting on a rejected (`open`) or missing record: {len(rejected)}.")
        out.append(f"- Theses whose every support is `E0` (claimed only, no document shows data): {len(rows)} of "
                   f"{len(c.docs)}. For a teaching or an opinion this is expected; it means the thesis is the text's "
                   "own word and nothing more. `stated` supports rest on a retelling, not on the text's own words.\n")
        cols = ("supports", "all E0", "of them stated (retelling)")
    else:
        out.append("Запись о тексте называет находки, на которых держится его тезис (`rests_on`). Эти опоры по "
                   "статусу записи и уровню: " + " · ".join(f"{k} {v}" for k, v in sup.most_common()) +
                   f" ({PROVEN_GLOSS[1]}).\n")
        out.append(f"- Тезисов, которые опираются на отклонённую (`open`) или отсутствующую запись: {len(rejected)}.")
        out.append(f"- Тезисов, у которых все опоры на уровне `E0` (только заявлено, данных нет ни в одном "
                   f"документе): {len(rows)} из {len(c.docs)}. Для учения или мнения это ожидаемо: тезис — "
                   "собственное слово текста и не более. Опоры `stated` держатся на пересказе, а не на словах "
                   "самого текста.\n")
        cols = ("опор", "все E0", "из них stated (пересказ)")
    for slug, n, st in sorted(rows, key=lambda r: (-r[2], r[0])):
        out.append(entry(tlink(c, slug, lang), zip(cols, (n, 'yes' if lang == 'en' else 'да', st))))
    for slug, rej, missing in rejected:
        out.append(f"\n- {tlink(c, slug, lang)}: " + ", ".join(f"`{x}`" for x in rej) +
                   (f" (+{missing} missing)" if missing else ""))
    n_open = sum(x["verification"]["record_status"] == "open" for x in c.claims)
    out.append("\n## " + ("Open claims about the corpus" if lang == "en" else "Открытые утверждения о корпусе") +
               f" · {n_open}\n")
    out.append("See [claims](claims.md)." if lang == "en" else "См. [утверждения](claims.ru.md).")
    return out


def v_sources(c: Corner, lang: str) -> list[str]:
    rest = collections.defaultdict(set)
    for f in c.findings:
        for e in f.get("evidence") or []:
            if e.get("source") and e["source"] != "self":
                rest[e["source"]].add((f["_doc"], f["id"]))
    rows = []
    for s in c.sources:
        docs = {re.match(r"documents/([^/]+)/", x).group(1) for x in s.get("cited_in") or []
                if re.match(r"documents/([^/]+)/", x)}
        fs = rest.get(s["id"], set())
        rows.append((s, docs, fs))
    rows.sort(key=lambda r: (-len(r[1]), -len(r[2]), r[0]["id"]))
    res = collections.Counter(s.get("resolution") for s in c.sources)
    out = []
    if lang == "en":
        out.append(f"{len(c.sources)} sources: " + " · ".join(f"{k} {v}" for k, v in res.most_common()) +
                   ". Reach = texts citing the source (`cited_in`). If it fell = findings whose evidence names it.\n")
        out.append("## Widest reach (top 25)\n")
        cols = ("kind", "identified", "texts", "if it fell: findings")
    else:
        out.append(f"{len(c.sources)} источников: " + " · ".join(f"{k} {v}" for k, v in res.most_common()) +
                   ". Охват — тексты, которые цитируют источник (`cited_in`). Если он упадёт — находки, в "
                   "доказательствах которых он назван.\n")
        out.append("## Самый широкий охват (25 первых)\n")
        cols = ("вид", "опознан", "текстов", "если упадёт: находок")
    for s, docs, fs in rows[:25]:
        out.append(entry(f"`{s['id']}` {esc(s.get('title'))}",
                         zip(cols, (s.get('kind'), s.get('resolution'), len(docs), len(fs)))))
    gaps = [r for r in rows if r[0].get("resolution") == "unresolved" and len(r[1]) >= 2]
    out.append("\n## " + ("Gaps: unresolved sources cited by two or more texts" if lang == "en" else
                          "Пробелы: неопознанные источники, которые цитируют два текста и больше") +
               f" · {len(gaps)}\n")
    cols = ("kind", "texts", "findings") if lang == "en" else ("вид", "текстов", "находок")
    for s, docs, fs in gaps:
        out.append(entry(f"`{s['id']}` {esc(s.get('title'))}", zip(cols, (s.get('kind'), len(docs), len(fs)))))
    return out


def v_circular(c: Corner, lang: str) -> list[str]:
    own = [s for s in c.sources if s.get("kind") in ("own-publication", "asrp-study")]
    reach = []
    for s in own:
        docs = {re.match(r"documents/([^/]+)/", x).group(1) for x in s.get("cited_in") or []
                if re.match(r"documents/([^/]+)/", x)}
        reach.append((s, docs))
    reach.sort(key=lambda r: (-len(r[1]), r[0]["id"]))
    aff = collections.Counter((f.get("independence") or {}).get("asrp_affiliated") for f in c.findings)
    circ = sum((f.get("independence") or {}).get("circular") == "yes" for f in c.findings)
    out = []
    if lang == "en":
        out.append(f"- Sources of kind `own-publication` or `asrp-study`: {len(own)} of {len(c.sources)}.")
        out.append(f"- Findings marked ASRP-affiliated (`independence.asrp_affiliated`): " +
                   " · ".join(f"{k} {v}" for k, v in aff.most_common()) + ".")
        out.append(f"- Findings marked circular (`independence.circular: yes`): {circ}. In this corner a finding "
                   "records what a text says, so the text quoting itself is not marked circular; the self-support "
                   "shows in the table below instead.\n")
        out.append("## Own publications cited by the most texts\n")
        out.append("| Source | Kind | Texts citing it |")
    else:
        out.append(f"- Источников вида `own-publication` или `asrp-study`: {len(own)} из {len(c.sources)}.")
        out.append(f"- Находок с пометкой об аффилированности с ASRP (`independence.asrp_affiliated`): " +
                   " · ".join(f"{k} {v}" for k, v in aff.most_common()) + ".")
        out.append(f"- Находок с пометкой круговой опоры (`independence.circular: yes`): {circ}. Здесь находка "
                   "записывает, что говорит текст, поэтому цитата текста из самого себя не помечается как круговая; "
                   "опора на собственные публикации видна в таблице ниже.\n")
        out.append("## Собственные публикации, которые цитирует больше всего текстов\n")
        out.append("| Источник | Вид | Текстов, которые его цитируют |")
    out.append("|---|---|---:|")
    for s, docs in reach[:25]:
        if docs:
            out.append(f"| `{s['id']}` {esc(s.get('title'))} | {s.get('kind')} | {len(docs)} |")
    return out


def v_research(c: Corner, lang: str, cfg: dict) -> list[str]:
    links = []
    for slug, d in c.docs.items():
        for x in d.get("links_research") or []:
            corner = x.get("target", "").split(":")[0]
            links.append((corner, slug, x))
    by = collections.defaultdict(list)
    for corner, slug, x in links:
        by[corner].append((slug, x))
    hidden = cfg["hub_public"]
    shut = len(by.get("closed", []))   # links whose corner is not public; how many corners they go to is not said
    texts, n_open = len({s for _, s, _ in links}), len(by) - bool(shut)
    out = []
    if lang == "en":
        out.append(f"{len(links)} links from {texts} texts: {len(links) - shut} to {n_open} public research corners and "
                   f"{shut} to closed ASRP materials "
                   "(`links_research` in the text records). They resolve only against the other corners "
                   "(`check_knowledge.py --corners`).")
        out.append("Visibility: " + ("the hub is marked public; a link to closed ASRP materials shows only "
                                     "that the link exists and its relation." if hidden else
                                     "the hub is private (`hub_public: false`), so every link shows its note.") + "\n")
    else:
        out.append(f"Связей: {len(links)}, текстов: {texts}; {len(links) - shut} — с публичными исследовательскими уголками "
                   f"(их {n_open}), {shut} — с закрытыми материалами ASRP "
                   "(`links_research` в записях о текстах). Они разрешаются только вместе с другими уголками "
                   "(`check_knowledge.py --corners`).")
        out.append("Видимость: " + ("хаб помечен публичным; у связи с закрытыми материалами ASRP "
                                    "показаны только сам факт связи и её вид." if hidden else
                                    "хаб приватный (`hub_public: false`), поэтому у каждой связи видна заметка.") +
                   "\n")
    for corner in sorted(by, key=lambda k: (-len(by[k]), k)):
        # `closed` (standard 1.4, 15.5): only the fact of the link is public
        title = corner if corner != "closed" else ("closed ASRP materials" if lang == "en" else "закрытые материалы ASRP")
        out.append(f"## {title} · {len(by[corner])}\n")
        show = not hidden or corner in cfg["public_corners"]
        cols = ("target", "relation", "strength", "note") if lang == "en" else ("цель", "связь", "сила", "заметка")
        for slug, x in sorted(by[corner], key=lambda t: (t[0], t[1].get("target", ""))):
            note = esc(x.get(f"note_{lang}") or x.get("note_en")) if show else "—"
            out.append(entry(tlink(c, slug, lang), zip(cols, (f"`{x.get('target')}`", x.get('relation'),
                                                             x.get('strength', '—'), note))))
        out.append("")
    return out


def v_changes(feed: list[dict], lang: str) -> list[str]:
    out = [("Each change reads `status/level/tier` before → after; " if lang == "en" else
            "Каждое изменение читается как `статус/уровень/слой` до → после; ") + PROVEN_GLOSS[i(lang)] + ".\n"]
    if not feed:
        out.append("No build has recorded a change yet." if lang == "en" else
                   "Пока ни одна сборка не записала изменений.")
        return out
    for e in reversed(feed):
        out.append(f"## {e['date']}\n")
        if e.get("baseline"):
            out.append(f"First build: {e['baseline']} records taken as the baseline." if lang == "en" else
                       f"Первая сборка: {e['baseline']} записей взяты как исходное состояние.")
        for k, old, new in e.get("changed", [])[:200]:
            out.append(f"- `{k}`: {old} → {new}")
        if e.get("added"):
            out.append(("Added: " if lang == "en" else "Добавлено: ") + str(e["added"]))
        if e.get("removed"):
            out.append(("Removed: " if lang == "en" else "Удалено: ") + str(e["removed"]))
        out.append("")
    return out


def v_stale(c: Corner, lang: str) -> list[str]:
    dates = [str(f.get("checked")) for f in c.findings if f.get("checked")]
    ref = max(dates) if dates else None
    old = []
    if ref:
        r = dt.date.fromisoformat(ref)
        old = [f for f in c.findings if f.get("checked") and (r - dt.date.fromisoformat(str(f["checked"]))).days >
               STALE_DAYS]
    nochk = [f for f in c.findings if not f.get("checked")]
    if lang == "en":
        out = [f"Reference date: the corner's latest check, {ref}. Findings checked more than {STALE_DAYS} days "
               f"before it: {len(old)}. Findings with no check date: {len(nochk)}.\n"]
    else:
        out = [f"Опорная дата — последняя проверка уголка, {ref}. Находок, проверенных раньше неё более чем на "
               f"{STALE_DAYS} дней: {len(old)}. Находок без даты проверки: {len(nochk)}.\n"]
    for f in old[:100]:
        out.append(f"- `{f['_doc']}/{f['id']}` · {f.get('checked')}")
    return out


def v_brief(c: Corner, lang: str) -> list[str]:
    ext = collections.Counter(f.get("external") for f in c.findings)
    out = []
    if lang == "en":
        out.append(f"External use of findings: " + " · ".join(f"`external: {k}` {v}" for k, v in ext.most_common()) +
                   ". No finding is cleared for outside use as a statement of fact. What can be said outside is what "
                   "each text says, attributed to the text, with its level. Never: that a teaching is proven, that a "
                   "text shows an effect, or that a patent application is a patent.\n")
    else:
        out.append(f"Внешнее использование находок: " + " · ".join(f"`external: {k}` {v}" for k, v in
                                                                  ext.most_common()) +
                   ". Ни одна находка не разрешена к использованию вовне как факт. Вовне можно говорить то, что "
                   "говорит каждый текст, со ссылкой на текст и с его уровнем. Нельзя: что учение доказано, что текст "
                   "показывает эффект, что патентная заявка — это патент.\n")
    for slug in sorted(c.docs, key=lambda s: (c.docs[s].get("genre") or "", s)):
        d = c.docs[slug]
        fs = c.doc_findings(slug)
        core = [f for f in fs if f.get("tier") == "core"]
        top = max((f.get("evidence_level") for f in core), default="—")
        g = GENRE.get(d.get("genre"), (d.get("genre"), d.get("genre")))[i(lang)]
        thesis = esc(d.get(f"thesis_{lang}"))
        if lang == "en":
            out.append(f"- **{tlink(c, slug, lang)}** ({g}; core findings up to {top}). Can be said: \"the text "
                       f"says that\" {thesis}")
        else:
            out.append(f"- **{tlink(c, slug, lang)}** ({g}; основные находки до {top}). Можно сказать: «текст "
                       f"говорит, что» {thesis}")
    return out


def v_index(c: Corner, lang: str, cfg: dict) -> str:
    sfx = "" if lang == "en" else ".ru"
    other = "README.ru.md" if lang == "en" else "README.md"
    sw = f"English | [Русский]({other})" if lang == "en" else f"[English]({other}) | Русский"
    out = []
    if lang == "en":
        out.append(f"<!-- Generated by `{GEN}` from `knowledge/`. Do not edit by hand. -->\n\n> [Hub](../../README.md)"
                   f" › Knowledge views · {sw}\n\n# Knowledge views\n\nViews of the knowledge corner in "
                   f"[`knowledge/`](../README.md), built by `{GEN}` (ADR-0006 D10). They show what the texts say and "
                   "what that rests on; they never say whether a teaching is true.\n")
        out.append("| View | What it answers |\n|---|---|")
    else:
        out.append(f"<!-- Создано скриптом `{GEN}` из `knowledge/`. Не править руками. -->\n\n> "
                   f"[Хаб](../../README.ru.md) › Виды уголка знаний · {sw}\n\n# Виды уголка знаний\n\nВиды уголка "
                   f"знаний из [`knowledge/`](../README.md), их строит `{GEN}` (ADR-0006 D10). Они показывают, что "
                   "говорят тексты и на что это опирается; они никогда не говорят, истинно ли учение.\n")
        out.append("| Вид | На что отвечает |\n|---|---|")
    for v in VIEWS:
        out.append(f"| [{TITLE[v][i(lang)]}]({v}{sfx}.md) | {WHAT[v][i(lang)]} |")
    if lang == "en":
        out.append("\n## What the levels and statuses mean\n\n"
                   "| Level | Meaning |\n|---|---|\n| E0 | Claimed only. No document shows data. |\n"
                   "| E1 | A document exists; data not shown or not reproducible. |\n"
                   "| E2 | Shown on our or the source's data; analysis reproducible. |\n"
                   "| E3 | Shown with pre-registration made before the data. |\n"
                   "| E4 | Independent replication, or documented external peer review. |\n\n"
                   "Record status is about the record: " + PROVEN_GLOSS[0] + " (a second reader confirmed it); "
                   "`stated` = checked, but rests on a retelling; `open` = the verifier rejected the wording. "
                   "Definitions: `rules/knowledge-standard.md` in asrp.memory.\n")
        out.append(f"Visibility (ADR-0006 D13): `.asrp/knowledge-views.yaml` has `hub_public: "
                   f"{str(cfg['hub_public']).lower()}`. When true, links to research corners not listed in "
                   "`public_corners` show only the corner and the id.")
    else:
        out.append("\n## Что значат уровни и статусы\n\n"
                   "| Уровень | Значение |\n|---|---|\n| E0 | Только заявлено. Ни один документ не показывает "
                   "данных. |\n| E1 | Документ есть; данные не показаны или невоспроизводимы. |\n"
                   "| E2 | Показано на наших данных или данных источника; анализ воспроизводим. |\n"
                   "| E3 | Показано с предрегистрацией до получения данных. |\n"
                   "| E4 | Независимое повторение или задокументированное внешнее рецензирование. |\n\n"
                   "Статус говорит о записи: " + PROVEN_GLOSS[1] + " (это подтвердил второй читатель); "
                   "`stated` — проверено, но опирается на пересказ; `open` — проверяющий отклонил формулировку. "
                   "Определения: `rules/knowledge-standard.md` в asrp.memory.\n")
        out.append(f"Видимость (ADR-0006 D13): в `.asrp/knowledge-views.yaml` стоит `hub_public: "
                   f"{str(cfg['hub_public']).lower()}`. Если true, связи с исследовательскими уголками, которых нет в "
                   "`public_corners`, показываются только как уголок и идентификатор.")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ build

def build(c: Corner, cfg: dict, old_state: dict | None, feed: list[dict], today: str):
    new_state = state_of(c)
    feed = list(feed)
    if old_state is None:
        feed.append({"date": today, "baseline": len(new_state)})
    elif old_state != new_state:
        changed = [[k, "/".join(map(str, old_state[k])), "/".join(map(str, v))] for k, v in new_state.items()
                   if k in old_state and old_state[k] != v]
        feed.append({"date": today, "changed": changed,
                     "added": len(set(new_state) - set(old_state)), "removed": len(set(old_state) - set(new_state))})
    files = {}
    for lang, sfx in (("en", ""), ("ru", ".ru")):
        files[OUT / f"README{sfx}.md"] = v_index(c, lang, cfg)
        body = {
            "evidence-map": v_evidence(c, lang), "claims": v_claims(c, lang), "weak-supports": v_weak(c, lang),
            "sources": v_sources(c, lang), "circular": v_circular(c, lang),
            "research-links": v_research(c, lang, cfg), "changes": v_changes(feed, lang),
            "stale": v_stale(c, lang), "public-brief": v_brief(c, lang),
        }
        for v in VIEWS:
            files[OUT / f"{v}{sfx}.md"] = frame(v, lang, body[v])
    files[OUT / "state.json"] = json.dumps({"state": new_state, "feed": feed}, ensure_ascii=False, indent=0) + "\n"
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    c = Corner()
    st = ry(OUT / "state.json") if (OUT / "state.json").exists() else None
    old_state, feed = (st or {}).get("state"), (st or {}).get("feed") or []
    today = dt.date.today().isoformat()
    files = build(c, config(), old_state, feed, today)
    stale = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if a.check:
        if stale:
            print("stale: " + ", ".join(p.relative_to(ROOT).as_posix() for p in stale))
            print("run: python3 tools/build_knowledge_views.py")
            return 1
        print("knowledge views: up to date")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for p in stale:
        p.write_text(files[p], encoding="utf-8")
    print(f"knowledge views: wrote {len(stale)} file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
