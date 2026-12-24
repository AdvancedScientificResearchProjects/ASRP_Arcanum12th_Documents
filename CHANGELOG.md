# Changelog

English | [Русский](CHANGELOG.ru.md)

All notable changes to this repository. Versions follow `version` in [CITATION.cff](CITATION.cff).

## Unreleased

- **Glossary.** 30 terms of the school in its own words ([guide/GLOSSARY.md](guide/GLOSSARY.md)): dated quotes linked to
  their lines, how the texts differ, and whether anything supports each claim about the world. The build fails if a quote is not on
  the line it names.
- **Visual identity.** The figures and icons use the ASRP family palette (`tools/showcase/theme/arcanum12th-night.json`
  = the hub's `asrp-dark.json` unchanged plus four shelf hues; the build fails on drift). Russian is sky blue and
  English gold wherever a figure shows languages. The README banner is a reading wheel: one pair of rays per text,
  grouped by shelf, ray length = words. All drawn by `tools/showcase/showcase_hero.py`; no text of the authors changed.
- **README as the family's.** Same opening as the hub (language switch, title, lede, centred banner, passport,
  Start here with 44 px icons, a site map and an agents row); footer split into Security, ASRP ecosystem (the other
  public ASRP repositories), Patent applications, Contact information (with the Kazakhstan line and CITATION.cff),
  Disclaimer and the Support line, which the removal of the old page had dropped without saying so.
- **Figure fixes.** Shelf figure: short texts drawn at a minimum height (said in the legend). Timeline: a runner-up shelf
  is named only when it is a real second. Memoir series: a word scale. Phone banner: the shelf list follows the dial.

## 1.0.0 (2026-12-19)

First public release.

- **Public.** The repository is public from 2026-12-19.
- **History rewritten** before the release: personal identities in commit metadata and the raw internal export were
  removed from the history of `main`. Commit ids from before the rewrite are not on `main`.
- **Licence: CC BY 4.0.** [LICENSE](LICENSE) holds the official legal code. Texts are © their authors; code and
  generated pages are by Advanced Scientific Research Projects LLC. Third-party material is not covered: see
  [NOTICE](NOTICE).
- **Reading frame.** Every text carries a genre label, and health, archived-offer, named-organisation, personal and
  ASRP-hypothesis texts carry a ⚠ notice ([guide/NOTICES.md](guide/NOTICES.md)). The authors' texts are not changed.
- **English cards.** Each text has an English and a Russian reading card in [guide/texts/](guide/texts/) with its
  frame and notices; the topic pages now link to these cards.
- **GEO files.** [llms.txt](llms.txt), [llms-full.txt](llms-full.txt) and a schema.org JSON-LD record
  (`metadata.jsonld`) for every text.
- **Earlier hub page removed.** The archived copy of the pre-showcase README is deleted from `main`; it had four
  wrong lines and hand-typed counts. It remains in the git history.
- **Patent applications.** In [metadata.yaml](metadata.yaml) each application is marked `review_status: overdue`
  with `last_checked_at: null` until the owner checks it in the Kazpatent registry. These are applications, not
  granted patents.
