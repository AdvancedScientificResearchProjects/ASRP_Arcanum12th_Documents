# Raw Export Data

This folder keeps the original JSON export used as the source for the Markdown hub. The raw files are preserved for auditability and re-checking source fields.

## Files

- `documents_202606231336.json` - document-level metadata: title maps, descriptions, status flags, source type, publication dates, source URL fields, course IDs, and image fields.
- `documents_content_202606231336.json` - source article bodies by `documentId` and `languageId`. Bodies are HTML fragments in the export.

## Language Mapping

| languageId | Code | Language | Migrated |
| --- | --- | --- | --- |
| 1 | `en` | English | yes |
| 2 | `ru` | Russian | yes |
| 3 | `uk` | Ukrainian | no |
| 4 | `de` | German | no |
| 5 | `es` | Spanish | no |
| 6 | `kk` | Kazakh | no |
| 7 | `fr` | French | no |

Only `en` and `ru` content is migrated into `documents/`. Other language records remain available here for traceability but are intentionally excluded from the hub content.

## Migration Policy

- Skip source records without meaningful `en` or `ru` article content.
- Skip obvious test, placeholder, and raw draft records.
- Convert source HTML into Markdown before storing it as `content.<lang>.md`.
- Keep source IDs and raw record IDs in each article `metadata.yaml`.
- Store source uncertainty as metadata rather than guessing missing values.

## Traceability

To map a migrated article back to the export, read its `metadata.yaml`:

```yaml
source_document_id: ...
raw_content_records:
  en: ...
  ru: ...
```
