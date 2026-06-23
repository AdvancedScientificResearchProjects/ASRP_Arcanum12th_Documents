# Arcanum12th Documents Hub

A Markdown knowledge hub for active free public materials from the Arcanum12th school and related ASRP publications.

This repository is designed for search, reading, citation, and future indexing. Every article lives in its own folder with a short README card, structured YAML metadata, clean Markdown content, and per-image metadata.

## Hub Snapshot

| Metric | Count |
| --- | ---: |
| Active articles | 65 |
| Articles with English and Russian | 44 |
| Russian-only articles | 20 |
| English-only articles | 1 |
| Image metadata records | 871 |
| Local image binaries | 217 |
| Missing-source image placeholders | 654 |

## Start Here

- [Documents Index](documents/README.md) - complete active article catalog.
- [Topic Index](topics/README.md) - thematic entry points across all documents.
- [Raw Export Data](data/raw/README.md) - original JSON export used for traceability.

## Repository Layout

```text
.
├── README.md
├── data/
│   └── raw/
├── documents/
│   ├── README.md
│   └── <article-slug>/
└── topics/
    ├── README.md
    └── *.md
```

## Hub Rules

- Repository navigation, structure, and operational notes are in English.
- The hub keeps active public source records only.
- Article bodies are preserved only for `en` and `ru` source content.
- Placeholder, test, inactive, deleted, and raw records without meaningful article content are skipped.
- `content.<lang>.md` files contain the full article body as Markdown, not copied HTML.
- Article `README.md` files are cards: abstract, metadata, links, and navigation, not full article copies.
- Images are stored next to the article that uses them whenever a source binary is available.
- Missing image binaries are represented with `metadata.yaml` records instead of broken Markdown images.

## Search Examples

```bash
rg "neurointerface" documents/ topics/
```

```bash
rg --files documents/ -g "content.en.md"
```

```bash
rg "source_document_id|published_at|languages" documents/ -g "metadata.yaml"
```

## Public References

- [Arcanum12th](https://arcanum12th.education/)
- [Arcanum12th free materials](https://arcanum12th.education/en/documents)
- [About Arcanum12th](https://arcanum12th.education/en/about)
- [ASRP.media](https://asrp.media/)
