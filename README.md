# Arcanum12th Documents Hub

A Markdown knowledge hub for free public materials from the Arcanum12th school and related ASRP publications.

This repository is designed for search, reading, citation, and future indexing. Every migrated article lives in its own folder with a short README card, structured YAML metadata, clean Markdown content, and per-image metadata.

## Hub Snapshot

| Metric | Count |
| --- | ---: |
| Migrated articles | 85 |
| Active source records | 66 |
| Inactive source records | 19 |
| Deleted source records | 0 |
| Articles with English and Russian | 51 |
| Russian-only articles | 25 |
| English-only articles | 9 |
| Image metadata records | 881 |
| Local image binaries | 220 |
| Missing-source image placeholders | 661 |

## Start Here

- [Documents Index](documents/README.md) - complete article catalog.
- [Active Materials](documents/active/README.md) - currently active source records.
- [Inactive Materials](documents/inactive/README.md) - archived or inactive source records.
- [Topic Index](topics/README.md) - thematic entry points across all documents.
- [Raw Export Data](data/raw/README.md) - original JSON export used for traceability.

## Repository Layout

```text
.
├── README.md
├── data/
│   └── raw/
│       ├── README.md
│       ├── documents_202606231336.json
│       └── documents_content_202606231336.json
├── documents/
│   ├── README.md
│   ├── active/
│   ├── inactive/
│   └── deleted/
└── topics/
    ├── README.md
    └── *.md
```

Article folders follow this shape:

```text
documents/active/example-article/
├── README.md          # article card and navigation
├── metadata.yaml      # structured source metadata
├── content.en.md      # full English article when available
├── content.ru.md      # full Russian article when available
└── images/
    └── image-slug/
        ├── original.*
        └── metadata.yaml
```

## Hub Rules

- Repository navigation, structure, and operational notes are in English.
- Article bodies are preserved only for `en` and `ru` source content.
- Placeholder, test, and raw records without meaningful article content are skipped.
- `content.<lang>.md` files contain the full article body as Markdown, not copied HTML.
- Article `README.md` files are cards: abstract, metadata, links, and navigation, not full article copies.
- Images are stored next to the article that uses them whenever a source binary is available.
- Missing image binaries are represented with `metadata.yaml` records instead of broken Markdown images.

## Search Examples

Search all article bodies and cards:

```bash
rg "neurointerface" documents/ topics/
```

Find all English article bodies:

```bash
rg --files documents/ -g "content.en.md"
```

Search structured metadata:

```bash
rg "source_document_id|published_at|languages" documents/ -g "metadata.yaml"
```

Find missing image sources:

```bash
rg "status: missing-source" documents/ -g "metadata.yaml"
```

## Public References

- [Arcanum12th](https://arcanum12th.education/)
- [Arcanum12th free materials](https://arcanum12th.education/en/documents)
- [About Arcanum12th](https://arcanum12th.education/en/about)
- [ASRP.media](https://asrp.media/)
