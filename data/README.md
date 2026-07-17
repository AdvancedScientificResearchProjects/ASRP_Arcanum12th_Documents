# Data / Данные

> **EN:** This folder documents the **raw internal DB export** used as the source for the Markdown hub.
> **The raw export itself is kept internally and is intentionally excluded from the public repository**
> (see `.gitignore`). It contains internal document UUIDs, deleted/draft records, and raw article bodies
> straight from the source CMS — internal artefacts that do not belong on the public surface. The migrated,
> public-facing content lives under [`../documents/`](../documents/README.md).
>
> **RU:** В этой папке описан **сырой экспорт внутренней базы данных**, послуживший источником для
> Markdown-хаба. **Сам сырой экспорт хранится внутри и намеренно исключён из публичного репозитория**
> (см. `.gitignore`). Он содержит внутренние UUID документов, удалённые/черновые записи и исходные тела
> статей напрямую из CMS — внутренние артефакты, которым не место в публичном доступе. Перенесённый
> публичный контент находится в [`../documents/`](../documents/README.md).

## What the raw export contains / Что содержит сырой экспорт

> **EN:** Listed for traceability only. The files themselves are internal-only.
>
> **RU:** Приведено только для отслеживаемости. Сами файлы доступны только внутри.

- `data/raw/documents_*.json` — document-level metadata: title maps, descriptions, status flags, source type, publication dates, source URL fields, course IDs, image fields.
- `data/raw/documents_content_*.json` — source article bodies keyed by `documentId` and `languageId` (HTML fragments in the export).

## Language Mapping / Языковая карта

| languageId | Code / Код | Language / Язык | Migrated / Перенесён |
| --- | --- | --- | --- |
| 1 | `en` | English / Английский | yes / да |
| 2 | `ru` | Russian / Русский | yes / да |
| 3 | `uk` | Ukrainian / Украинский | no / нет |
| 4 | `de` | German / Немецкий | no / нет |
| 5 | `es` | Spanish / Испанский | no / нет |
| 6 | `kk` | Kazakh / Казахский | no / нет |
| 7 | `fr` | French / Французский | no / нет |

> **EN:** Only `en` and `ru` content is migrated into `../documents/`. Other language records remain available internally for traceability but are intentionally excluded from the hub content.
>
> **RU:** В `../documents/` переносится только контент на `en` и `ru`. Записи на других языках остаются доступны внутри для отслеживаемости, но намеренно исключены из контента хаба.

## Traceability / Отслеживаемость

> **EN:** To map a migrated article back to the (internal) export, read its `metadata.yaml`:
> **RU:** Чтобы сопоставить перенесённую статью с (внутренним) экспортом, откройте её `metadata.yaml`:

```yaml
source_document_id: ...
raw_content_records:
  en: ...
  ru: ...
```
