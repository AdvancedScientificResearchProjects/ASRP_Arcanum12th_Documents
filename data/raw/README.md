# Raw Export Data

This folder contains the original JSON export used as the source for the manual Markdown migration.

- `documents_202606231336.json` stores article-level metadata.
- `documents_content_202606231336.json` stores HTML article bodies by `documentId` and `languageId`.

Source language mapping:

| languageId | Code | Language |
| --- | --- | --- |
| 1 | `en` | English |
| 2 | `ru` | Russian |
| 3 | `uk` | Ukrainian |
| 4 | `de` | German |
| 5 | `es` | Spanish |
| 6 | `kk` | Kazakh |
| 7 | `fr` | French |

Only `en` and `ru` content is migrated into `documents/`.
