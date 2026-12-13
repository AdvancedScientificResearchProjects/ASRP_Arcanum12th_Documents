# AGENTS.md — arcanum12th-documents

Rules for any agent or person changing this repository (Claude Code, Codex, OpenCode, a human). Runtime files such
as [`CLAUDE.md`](CLAUDE.md) point here and add no rules of their own. Ecosystem links, the adopted repository
standard and its open gaps are machine-readable in [`.asrp/project.yaml`](.asrp/project.yaml). People: see also
[CONTRIBUTING.md](CONTRIBUTING.md).

## What this repository is

A library of the Arcanum12th school's public texts, one folder per text in `documents/`, plus a knowledge corner in
`knowledge/` (ASRP knowledge standard 1.2, content hub) that records what each text says and what it rests on. It
holds texts, not studies: no claim in a text becomes a fact because it is stored here.

## Generated vs maintained

| File | Kind | How to change it |
|---|---|---|
| `README.md`, `README.ru.md`, `guide/**` (pages, `guide/texts/*.ru.md` Russian cards, `guide/figures/*.svg`), `archive/` | generated (showcase layer) | edit `tools/showcase/build_pages.py` or its inputs, run it |
| `guide/data/shelves.yaml` | maintained | the one place a text's shelf is set; a shelf that differs from the knowledge record needs a reason under `moved` |
| `documents/README.md`, `topics/*.md`, `documents/*/README.md`, `metadata.yaml`, `knowledge/README.md` | kept as before the showcase layer (base tag `pre-showcase-2026-12`) | do not change; `tools/showcase/verify_no_loss.py` fails on any change |
| `knowledge/views/*` | generated | `tools/build_knowledge_views.py` |
| `knowledge/` (other files) | maintained by knowledge-corner runs | follow the knowledge standard; writer and verifier are different runs |
| `documents/*/content.*.md`, `index.md`, `images/` | texts as published | only broken links or privacy fixes, each in its own commit saying why |

After any change: `python3 tools/showcase/build_pages.py && python3 tools/build_knowledge_views.py`, then
`python3 tools/showcase/verify_no_loss.py`, `python3 -m unittest discover -s tests/showcase -t .` and
`python3 <asrp.memory>/tools/check_knowledge.py .`. Commit generator and outputs together. Every SVG added or changed
must return PASS on the ASRP Agents Hierarchy instrument `audit_svg` (display width 830, minimum 9 px).

## Never

- Hand-type a number in a README, a catalog or `metadata.yaml`. Every count comes from a script in `tools/`.
- Mix English and Russian in one new page. Pages come in twins (`X.md` English, `X.ru.md` Russian) with a language
  switch line; only the passport line may use `Passport / Паспорт`. Exception: the bilingual hub page from before
  the showcase layer is carried over verbatim at the end of both READMEs (no-loss rule).
- Upgrade a status: a teaching or opinion stays `E0`; `proven` means the text says it, not that it is true; an open
  hub claim is a lead, not a finding.
- Call a patent application a patent, or any filing "the company's patent".
- Add personal data, e-mail addresses other than `info@asrp.tech`, client names or internal identifiers (removed in
  6f62154, 37c490a, 52d1e4f), secrets or prices.
- Bring back the raw export of the school's site, or a pointer folder to it.
- Remove an owner's earlier decision without saying so: the passport line, the patrons block, the contact line.
- Change `.asrp/knowledge-views.yaml` `hub_public` or the visibility in `metadata.yaml`: owner only.
