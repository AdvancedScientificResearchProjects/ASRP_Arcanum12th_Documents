# Contributing

English | [Русский](CONTRIBUTING.ru.md) · [Hub](README.md)

Agents follow [AGENTS.md](AGENTS.md); this page is the same in short, for people.

## Add a text

1. Make a folder `documents/<kebab-case-name>/` with `content.ru.md` and/or `content.en.md`, a `metadata.yaml`
   (at least `titles`, `descriptions`, `languages`, `license_note`; `source: added-directly` if it is not from the
   school's site), and an English card `README.md` that starts with a `# Title` line.
2. Put the folder on a shelf in [`guide/data/shelves.yaml`](guide/data/shelves.yaml).
3. Run `python3 tools/showcase/build_pages.py`. It writes the Russian card, the catalogs, the shelves, the pictures
   and the counts under `guide/` and the READMEs. The build stops if a folder is on no shelf or on two.
4. The knowledge record of the new text is written by a knowledge-corner run (writer and verifier are different
   runs), then `python3 tools/build_knowledge_views.py`.

## Fix something

- A broken link or a privacy problem in a text: fix only that, in its own commit, and say why.
- A wrong shelf: change `guide/data/shelves.yaml` (with a reason under `moved` if it then differs from the knowledge
  record) and rebuild.
- A count or a generated page: never by hand; fix the generator.

## Before a pull request

```bash
python3 tools/showcase/build_pages.py --check
python3 tools/build_knowledge_views.py --check
python3 tools/showcase/verify_no_loss.py
python3 -m unittest discover -s tests/showcase -t .
python3 ../asrp.memory/tools/check_knowledge.py .
```

`README.md` and `README.ru.md` are generated; change the generator. Merging into `main` is for the owner.
