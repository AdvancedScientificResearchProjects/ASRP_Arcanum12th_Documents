# Arcanum12th Documents Hub

This repository is a searchable Markdown archive of free public materials from the Arcanum12th school.

The goal is to keep every article in a stable, readable, and indexable format: one folder per article, structured YAML metadata, and Markdown content for every available language version.

## Repository Layout

```text
.
├── README.md
├── data/
│   └── raw/
│       ├── documents_*.json
│       └── documents_content_*.json
└── documents/
    ├── active/
    ├── inactive/
    └── deleted/
```

Article folders use English slugs when an English title exists:

```text
documents/inactive/the-great-pyramid-of-giza/
├── README.md
├── metadata.yaml
├── content.en.md
├── content.ru.md
└── images/
    └── image-slug/
        ├── original.png
        └── metadata.yaml
```

## File Roles

`README.md` inside an article folder is the human-facing card for that article. It contains the title, status, source record ID, publication metadata, short description, available languages, and links to the content files.

`metadata.yaml` is the structured record used for search, later indexing, and validation.

`content.<lang>.md` contains the article body converted from the source HTML into clean Markdown. Raw HTML should not be copied into content files.

- `en` - English
- `ru` - Russian

`images/<image-slug>/` contains locally archived images used by the article. Each image folder keeps the original binary file and a `metadata.yaml` file with source URL, original source path, caption, alt text, dimensions, content type, checksum, and occurrence information.

## Status Buckets

`documents/active/` contains records where the source JSON has `active: true`.

`documents/inactive/` contains records where the source JSON has `active: false` and the record is not marked as deleted.

`documents/deleted/` contains records where the source JSON has a real `deletedAt` value.

The legacy placeholder value `1969-12-31T23:00:00.000Z` is treated as "not deleted".

## Source Data

The raw export is kept under `data/raw/` for traceability. Article folders are built from:

- `documents_202606231336.json` - article-level metadata
- `documents_content_202606231336.json` - HTML content by article and language

The migration is intentionally manual: each article is read, converted, and checked article-by-article instead of using a bulk repository generator.

## Content Rules

- Preserve the original article meaning.
- Migrate only `ru` and `en` article bodies.
- Skip raw placeholder records and records without meaningful article content.
- Keep public image and video links when they are present in the source content.
- Download article images into the article's `images/` folder and point Markdown image links to local files.
- Store article bodies as clean Markdown, not copied HTML.
- Do not add private, paid, or personal materials unless there is explicit permission.
- Keep uncertain source fields as raw metadata instead of guessing.
- Use English for repository structure, operational notes, and indexes.
- Keep article text in Russian or English, matching the available source content.

## Search

Search all migrated article content:

```bash
rg "neurointerface" documents/
```

Search metadata only:

```bash
rg "source_document_id|active|published_at|languages" documents/ -g "metadata.yaml"
```

Find all English article bodies:

```bash
rg --files documents/ -g "content.en.md"
```

## Public References

- [Arcanum12th](https://arcanum12th.education/)
- [Arcanum12th free materials](https://arcanum12th.education/en/documents)
- [About Arcanum12th](https://arcanum12th.education/en/about)
- [ASRP.media](https://asrp.media/)
