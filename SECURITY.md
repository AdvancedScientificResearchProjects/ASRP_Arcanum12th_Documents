# Security and privacy

English | [Русский](SECURITY.ru.md) · [Hub](README.md)

## What is published here

Only the public tier: the free public texts of the Arcanum12th school as they appeared on the school's site, a few
articles added directly by their authors, and the knowledge corner about them.

- No student personal data (contacts, biodata, EEG, genetic or medical records).
- The raw export of the school's site is kept outside this repository entirely, not even as a pointer folder.
- Internal identifiers and client domains were removed from two articles (commits 37c490a, 6f62154); example phone
  numbers were redacted from a quoted snippet in the knowledge corner (52d1e4f).
- The knowledge corner had a privacy sweep: personal data, funding, valuation and legal-entity content were removed.

## Classification levels used by ASRP

Kept from the earlier hub README (2026-07-17) as it was:

| Level | Access | Label |
|---|---|---|
| **PUBLIC** | Open | 🟢 GREEN |
| **RESEARCH** | Team Only | 🟡 YELLOW |
| **RESTRICTED** | Core Team | 🔴 RED |
| **INTERNAL** | Director Only | ⚫ BLACK |

This hub publishes PUBLIC material. Its passport in `metadata.yaml` says `data_classification: INTERNAL` and
`visibility_intended: public`; which one stands is the owner's decision, recorded as an open gap in
[`.asrp/project.yaml`](.asrp/project.yaml).

## Reporting a problem

If you find personal data, a secret, or text that should not be public, write to
[`info@asrp.tech`](mailto:info@asrp.tech). Do not open a public issue with the sensitive content in it.
