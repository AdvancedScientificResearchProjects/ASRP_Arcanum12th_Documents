"""Glossary of the school's terms (guide/data/glossary.yaml): loader, checks, and the pages guide/GLOSSARY*.md.

Used by tools/showcase/build_pages.py. The build fails when a quote is not on the line it names, so a page can never show
words the school did not publish. Reads the texts, never writes them.
"""
from __future__ import annotations

import collections
import functools
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
GLOSSARY = ROOT / "guide" / "data" / "glossary.yaml"
BLOB = "https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/"
LINK = re.compile(r"\]\(([^)\s]*):(\d+)\)")   # [label](text:line) in our own notes
NOT = re.compile(r"(?:^|\W)(?:не|ни|нет|без|not|no|never|without|cannot|\w+n['’]t)\s+[\x22“”«„'(]*$", re.I)   # a quote may not start right after one of these
QUOTE_KEYS = {"text", "line", "by", "ru", "en", "en_line", "en_ours"}
WORLD_KEYS = {"support", "en", "ru", "refs", "note_en", "note_ru"}
TERM_KEYS = {"id", "en", "ru", "first", "sense", "health", "quotes", "differ_en", "differ_ru", "world", "claims"}
RUN = 5   # words in a row shared by a quote and a finding's evidence quote: the finding records the same passage


def plain(s: str) -> str:
    """A line of a text as a reader sees it: no claim marks, links and emphasis dropped, spaces collapsed."""
    s = re.sub(r"<!--.*?-->", "", s)
    s = re.sub(r"!?\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((?:[^()]|\([^()]*\))*\)", r"\1", s)
    return re.sub(r"\s+", " ", re.sub(r"[*_]{1,3}|\\", "", s)).strip()


@functools.lru_cache(maxsize=None)
def lines(slug: str, lang: str) -> tuple[str, ...]:
    p = ROOT / "documents" / slug / f"content.{lang}.md"
    return tuple(plain(x) for x in p.read_text(encoding="utf-8").split("\n")) if p.exists() else ()


def on_line(quote: str, slug: str, lang: str, n: int) -> bool:
    """True if every part of the quote (parts are separated by …) stands on line n, in order, as whole words.

    At least three words, and no part may start right after a negation that the quote leaves out.
    """
    body, pos = (lines(slug, lang)[n - 1] if 0 < n <= len(lines(slug, lang)) else ""), 0
    for part in (x.strip() for x in quote.split("…")):
        m = part and re.compile(r"(?<!\w)" * part[0].isalnum() + re.escape(part) + r"(?!\w)" * part[-1].isalnum()).search(body, pos)
        if not m or NOT.search(body[:m.start()]):
            return False
        pos = m.end()
    return len(re.findall(r"\w+", quote)) >= 3


@functools.lru_cache(maxsize=1)
def hub_claims() -> dict:
    d = yaml.safe_load((ROOT / "knowledge" / "claims.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c["verification"]["record_status"] for c in d["claims"]}


@functools.lru_cache(maxsize=None)
def findings(slug: str) -> tuple:
    p = ROOT / "knowledge" / "findings" / f"{slug}.yaml"
    return tuple(yaml.safe_load(p.read_text(encoding="utf-8"))["findings"]) if p.exists() else ()


def problems(cfg: dict) -> list[str]:
    bad = []
    ids = [t["id"] for t in cfg["terms"]]
    bad += [f"term id {i} used twice" for i, n in collections.Counter(ids).items() if n > 1]
    bad += [f"text {k}: no folder {v}" for k, v in cfg["texts"].items() if not (ROOT / "documents" / v).is_dir()]
    used = set()
    for t in cfg["terms"]:
        bad += [f"{t['id']}: unknown field {k}" for k in set(t) - TERM_KEYS]
        bad += [f"{t['id']}: unknown quote field {k}" for q in t["quotes"] for k in set(q) - QUOTE_KEYS]
        bad += [f"{t['id']}: unknown claim field {k}" for w in t["world"] for k in set(w) - WORLD_KEYS]
        for n, q in enumerate(t["quotes"], 1):
            at = f"{t['id']} quote {n}"
            slug = cfg["texts"].get(q["text"], "")
            if q.get("by", "school") not in cfg["speakers"]:
                bad.append(f"{at}: speaker {q['by']}")
            if not on_line(q["ru"], slug, "ru", q["line"]):
                bad.append(f"{at}: the Russian quote is not on line {q['line']}")
            if bool(q.get("en")) == bool(q.get("en_ours")):
                bad.append(f"{at}: needs either en with en_line or en_ours")
            if q.get("en") and not on_line(q["en"], slug, "en", q.get("en_line", 0)):
                bad.append(f"{at}: the English quote is not on line {q.get('en_line')}")
        for w in t["world"]:
            if w["support"] not in cfg["support"]:
                bad.append(f"{t['id']}: support {w['support']}")
            if w["support"] in ("supported", "partly", "not-supported") and not w.get("refs"):
                bad.append(f"{t['id']}: {w['support']} needs a publication")
            bad += [f"{t['id']}: {k} missing" for k in ("en", "ru", "note_en", "note_ru") if not w.get(k)]
            used |= set(w.get("refs", []))
            if w["support"] == "unsettled" and not (w.get("refs") or LINK.search(w.get("note_ru", ""))):
                bad.append(f"{t['id']}: unsettled needs a publication or a link to the text")
            bad += [f"{t['id']}: a link belongs in the note, not in the claim" for k in ("en", "ru") if "](" in w.get(k, "")]
        bad += [f"{t['id']}: no hub claim {c}" for c in t.get("claims", []) if c not in hub_claims()]
        bad += [f"{t['id']}: {k} missing" for k in ("differ_en", "differ_ru", "first") if not t.get(k)]
        for en, ru in [(t.get("differ_en", ""), t.get("differ_ru", ""))] + [(w.get("note_en", ""), w.get("note_ru", "")) for w in t["world"]]:
            a, b = LINK.findall(en), LINK.findall(ru)
            if a != b or len(a) != en.count("](") or len(b) != ru.count("]("):
                bad.append(f"{t['id']}: the links of the English and Russian notes differ, or one is not text:line")
            for key, n in a + b:
                body = lines(cfg["texts"].get(key, ""), "ru")
                if not (0 < int(n) <= len(body) and body[int(n) - 1]):
                    bad.append(f"{t['id']}: link {key}:{n}")
    bad += [f"ref {r} unknown" for r in used - set(cfg["refs"])] + [f"ref {r} not used" for r in set(cfg["refs"]) - used]
    return bad


@functools.lru_cache(maxsize=1)
def load() -> dict:
    cfg = yaml.safe_load(GLOSSARY.read_text(encoding="utf-8"))
    bad = problems(cfg)
    if bad:
        raise SystemExit("glossary.yaml: " + "; ".join(bad))
    return cfg


def line_url(slug: str, lang: str, n: int) -> str:
    return f"{BLOB}documents/{slug}/content.{lang}.md?plain=1#L{n}"


def usage(term: dict, h) -> tuple[int, object]:
    """(number of Russian texts that use the term, the earliest dated one)."""
    rx = re.compile(term["first"], re.I)
    strip = lambda x: re.sub(r"https?://\S+", "", x).replace("\u0301", "")  # noqa: E731
    hits = [d for d in h.docs if any(rx.search(strip(x)) for x in lines(d.slug, "ru"))]
    return len(hits), min((d for d in hits if d.date), key=lambda d: d.date, default=None)


def _words(s):
    return re.findall(r"\w+", s.lower())


def same_passage(a: str, b: str) -> bool:
    a, b = _words(a), _words(b)
    n = min(RUN, len(a), len(b))
    runs = {tuple(a[i:i + n]) for i in range(len(a) - n + 1)}
    return n >= 3 and any(tuple(b[i:i + n]) in runs for i in range(len(b) - n + 1))


def recorded(term: dict, cfg: dict) -> list[tuple[str, str, str]]:
    """Findings of the knowledge corner made from the same passages: [(id, status, text folder)]."""
    out = {}
    for q in term["quotes"]:
        slug = cfg["texts"][q["text"]]
        at = {f"documents/{slug}/content.ru.md:{q['line']}": q["ru"]}
        if q.get("en"):
            at[f"documents/{slug}/content.en.md:{q['en_line']}"] = q["en"]
        for f in findings(slug):
            for e in f["evidence"]:
                if e.get("locator") in at and same_passage(at[e["locator"]], e.get("quote") or ""):
                    out[f["id"]] = (f["id"], f["record_status"], slug)
    return list(out.values())


W = {
    "en": dict(title="Glossary: 30 terms of the school", line="line", words="In the school's words",
               differ="How the texts differ", world="Claims about the world", kc="Already in the knowledge corner",
               pub="the school's English", ours="our translation", first="Earliest dated text", used="the word occurs in {n} of {m} Russian texts",
               used_sense="the word is used in this sense in {n} of {m} Russian texts",
               terms="Terms", refs="Outside publications", claims="claims about the hub", finds="findings", hub="Hub", guide="Guide",
               health="⚠ Statements about health here are the school's words, not advice. They do not replace medical care. "
                      "Do not try the practices described: holding the breath, lowering oxygen and psychoactive substances can "
                      "cause fainting, seizures and other serious harm. People with psychosis, bipolar disorder, trauma or a "
                      "sleep disorder should not practise altered states of consciousness. [Full health notice](NOTICES.md)."),
    "ru": dict(title="Словарь: 30 понятий школы", line="строка", words="Словами школы",
               differ="Чем тексты различаются", world="Утверждения о мире", kc="Уже есть в уголке знаний",
               pub="", ours="", first="Самый ранний датированный текст", used="слово встречается в {n} из {m} русских текстов",
               used_sense="в этом смысле слово встречается в {n} из {m} русских текстов",
               terms="Понятия", refs="Внешние публикации", claims="утверждения о хабе", finds="находки", hub="Хаб", guide="Путеводитель",
               health="⚠ Утверждения о здоровье здесь — слова школы, а не рекомендация. Медицинской помощи они не заменяют. "
                      "Не повторяйте описанные практики: задержка дыхания, снижение кислорода и психоактивные вещества могут "
                      "вызвать обморок, судороги и другой серьёзный вред. Людям с психозом, биполярным расстройством, травмой "
                      "или расстройством сна не следует практиковать изменённые состояния сознания. "
                      "[Полное предупреждение](NOTICES.ru.md)."),
}


def intro(lang, cfg, n_terms):
    c = collections.Counter(w["support"] for t in cfg["terms"] for w in t["world"])
    tally = ", ".join(f"{cfg['support'][k][lang]} — {c[k]}" for k in cfg["support"] if c[k])
    if lang == "en":
        return (f"What {n_terms} words mean in the texts of the Arcanum12th school, in the school's own words. **A quote shows that the "
                f"school says so, not that it is so.** These are teachings, not results of ASRP research, and nothing here is "
                f"medical advice.\n\n"
                f"Of the {sum(c.values())} statements about the world listed below: {tally}.\n\n"
                f"- Quotes are in italics, with their typos; each links to its line in the published text. Where the school has "
                f"no English text, or it departs from the Russian, the translation is ours and is marked so.\n"
                f"- Dates are the publication dates of the texts on the school's site. A lecture or an idea may be older, and some texts were edited after that date.\n"
                f"- “No data in the texts” means that the texts of this hub give none. It does not mean that the statement was "
                f"tested and failed.\n"
                f"- The scientific papers were read as abstracts on {cfg['checked']}; Lai et al. (2012) was read in full. The Dissernet entry is a register card of a journal, not a paper. The terms, comparisons "
                f"and verdicts were prepared by AI models; no human expert has checked them.\n"
                f"- The word next to a record of the knowledge corner is the status of the record: `documented` — the text says this, not that it "
                f"is true; `stated` — the record is checked, but the claim rests on a retelling; `open` — our check did not accept the "
                f"record, it is kept for audit and nothing on this page rests on it.\n"
                f"- Set in [`data/glossary.yaml`](data/glossary.yaml); the build checks every quote against its line.\n")
    return (f"Что значат {n_terms} понятий в текстах школы Arcanum12th, словами самой школы. **Цитата показывает, что школа так говорит, "
            f"а не что это так.** Это учение, а не результаты исследований ASRP, и медицинских рекомендаций здесь нет.\n\n"
            f"Утверждений о мире ниже {sum(c.values())}: {tally}.\n\n"
            f"- Цитаты набраны курсивом, с опечатками оригинала; каждая ведёт на свою строку опубликованного текста.\n"
            f"- Даты — это даты публикации текстов на сайте школы. Лекция или сама мысль могла появиться раньше, а некоторые тексты после этой даты правили.\n"
            f"- «Данных в текстах нет» значит, что их не приводят тексты этого хаба. Это не значит, что утверждение проверили и "
            f"опровергли.\n"
            f"- Научные статьи прочитаны {cfg['checked']} по аннотациям; Lai et al. (2012) — целиком. Запись «Диссернета» — карточка журнала в реестре, а не статья. Понятия, сравнения и оценки подготовили "
            f"модели ИИ; эксперт-человек их не проверял.\n"
            f"- Слово у записи уголка знаний — это статус записи: `задокументировано` — текст это говорит, а не что это истинно; `заявлено` — "
            f"запись проверена, но утверждение опирается на пересказ; `открыто` — наша проверка запись не приняла, она хранится для "
            f"истории, и ничто на этой странице на неё не опирается.\n"
            f"- Задаётся в [`data/glossary.yaml`](data/glossary.yaml); сборка сверяет каждую цитату с её строкой.\n")


def build(lang, h, header, card_link, status_word):
    """The page guide/GLOSSARY.md or guide/GLOSSARY.ru.md. header, card_link and status_word come from build_pages.py."""
    cfg, w, s = load(), W[lang], "" if lang == "en" else ".ru"
    docs = {d.slug: d for d in h.docs}
    n_ru = sum(bool(lines(d.slug, "ru")) for d in h.docs)
    expand = lambda x: LINK.sub(lambda m: f"]({line_url(cfg['texts'][m.group(1)], 'ru', int(m.group(2)))})", x)  # noqa: E731
    out = [header(lang, [(w["hub"], f"../README{s}.md"), (w["guide"], f"README{s}.md"), (w["title"], None)],
                  "GLOSSARY.ru.md" if lang == "en" else "GLOSSARY.md")]
    out.append(f"# {w['title']}\n\n{intro(lang, cfg, len(cfg['terms']))}")
    out.append(f"## {w['terms']}\n\n" + " · ".join(f"[{t[lang]}](#term-{t['id']})" for t in cfg["terms"]) + "\n")
    for i, t in enumerate(cfg["terms"], 1):
        n, first = usage(t, h)
        out.append(f'<a id="term-{t["id"]}"></a>\n\n## {i}. {t[lang]}\n')
        out.append(f"{w['first']}: {card_link(first, lang, '../')}, {first.date}; {w['used_sense' if t.get('sense') else 'used'].format(n=n, m=n_ru)}.\n")
        if t.get("health"):
            out.append(f"> {w['health']}\n")
        out.append(f"**{w['words']}**\n")
        for q in sorted(t["quotes"], key=lambda q: docs[cfg["texts"][q["text"]]].date or "9999"):
            slug = cfg["texts"][q["text"]]
            pub = lang == "en" and q.get("en")
            url = line_url(slug, "en", q["en_line"]) if pub else line_url(slug, "ru", q["line"])
            no = q["en_line"] if pub else q["line"]
            tail = [cfg["speakers"][q.get("by", "school")][lang], "" if lang == "ru" else w["pub"] if pub else w["ours"]]
            tail = "; ".join(x for x in tail if x)
            text = q["ru"] if lang == "ru" else q.get("en") or q["en_ours"]
            out.append(f"- {docs[slug].date or '—'}, [{w['line']} {no}]({url}): *{text}*" + (f" ({tail})" if tail else ""))
        out.append(f"\n**{w['differ']}.** {expand(t['differ_' + lang])}\n")
        out.append(f"**{w['world']}**\n")
        for x in t["world"]:
            refs = "; ".join(f"[{cfg['refs'][r]['text']}]({cfg['refs'][r]['url']})" for r in x.get("refs", []))
            out.append(f"- {x[lang]}<br>**{cfg['support'][x['support']][lang].capitalize()}.** {expand(x['note_' + lang])}"
                       + (f" ({refs})" if refs else ""))
        kc = [f"`{c}` ({status_word[lang][hub_claims()[c]]})" for c in t.get("claims", [])]
        fs = [f"[`{f}`](../knowledge/findings/{slug}.yaml) ({status_word[lang][st]})" for f, st, slug in recorded(t, cfg)]
        bits = ([f"{w['claims']} ([`claims.yaml`](../knowledge/claims.yaml)): " + ", ".join(kc)] if kc else []) + \
               ([f"{w['finds']}: " + ", ".join(fs)] if fs else [])
        if bits:
            out.append(f"\n{w['kc']}: " + "; ".join(bits) + ".\n")
        else:
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"
