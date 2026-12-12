# Arcanum12th Documents Hub

<!-- asrp.memory:passport -->
> **Passport / Паспорт:** `arcanum12th-documents` · status `active` · classification `INTERNAL` · mounted in [asrp.memory](https://github.com/AdvancedScientificResearchProjects/asrp.memory) at `sources/knowledge/arcanum12th-documents` · machine-readable: [`metadata.yaml`](./metadata.yaml)

English | [Русский](README.ru.md)

The free public texts of the **Arcanum12th (12thArcanum) school**, kept as plain Markdown: lectures and course
fragments, essays on Magic and the castes, the memoir series "How I found my way home", and the later engineering
and research articles of ASRP authors. Every text has its own folder and is kept in the language or languages it
was published in. Next to the texts, a **knowledge corner** records what each text says, quoted line by line, and
what it rests on.

![The shelf: every text of the hub as a book spine on its subject shelf. Spine height is the number of words; the left half is the Russian text, the right half the English text, an outline means that language is missing.](docs/visuals/shelf.en.svg)

## Start here

| You want to | Open |
|---|---|
| read a text on a subject, in your language | [Shelves](topics/README.md): one page per subject, series in part order |
| see every text and when it was published | [Texts by year](documents/README.md) |
| know what the texts claim and what that rests on | [What the texts rest on](#what-the-texts-rest-on), then [knowledge views](knowledge/views/README.md) |
| change something in this repository | [CONTRIBUTING.md](CONTRIBUTING.md) and, for agents, [AGENTS.md](AGENTS.md) |

## At a glance

Russian is the main language of these texts: many have no English version. Every number here is counted from the
files by [`tools/build_hub.py`](tools/build_hub.py).

<!-- build_hub:glance -->
<!-- tools/build_hub.py: do not edit inside -->
| What | Count |
|---|---:|
| Texts | 68 ([by year](documents/README.md)) |
| Shelves | 7 ([shelves](topics/README.md)) |
| In Russian and English / Russian only / English only | 47 / 20 / 1 |
| Years of first publication | 2020–2026; no date: 14 |
| Words in all texts (longer version of each) | 243,067 |
| Picture records / files kept / missing at the source | 874 / 220 / 654 |
| Knowledge corner: findings / core / sources | 2,504 / 618 / 799 |
| Claims about the whole corpus: stated / open | 22 / 29 |
<!-- /build_hub:glance -->

## Shelves

<!-- build_hub:shelves -->
<!-- tools/build_hub.py: do not edit inside -->
- **[AI and software engineering](topics/ai-and-software.md)** · 13 texts. AI agents, local language models, developer tools, NLP pipelines and voice systems in telephony. Series: "Production Telephony Systems".
- **[Electronics and operating systems](topics/electronics-and-systems.md)** · 7 texts. Electronics basics, buses and protocols, memory elements, operating systems and embedded systems.
- **[ASRP research and biomedicine](topics/asrp-research.md)** · 5 texts. Essays and reviews in a research register on crystals, biological systems, neurointerfaces and time-based hypotheses.
- **[Dreaming and consciousness](topics/dreaming-and-consciousness.md)** · 6 texts. Fragments of the course "The Art of Dreaming" and related lectures on perception, the assembly point and the body. Series: "The Art of Dreaming: the first gates".
- **[Magic, artifacts and esoteric systems](topics/magic-and-artifacts.md)** · 17 texts. Texts on Magic, artifacts and amulets, Tarot, the castes, magical technologies and the totem. Series: "For the chosen ones"; "Magical technologies".
- **[Memoir and reflections](topics/memoir-and-reflections.md)** · 18 texts. The series "How I found my way home", personal stories and essays on one's own path. Series: "How I found my way home".
- **[Reference and other](topics/reference-and-misc.md)** · 2 texts. Texts that fit none of the other shelves.
<!-- /build_hub:shelves -->

## Two layers in time

The dates in the site export split the shelf in two: the school's teaching texts and memoirs come first, the
engineering and research articles come later, and a group of texts has no date at all. The captions under the
picture are computed from the same dates.

![When the texts were published: one square per text in its year of first publication, coloured by shelf, with a column for texts without a date.](docs/visuals/timeline.en.svg)

## What the texts rest on

These are teachings, opinions, memoirs, course fragments and how-to guides, not studies. The knowledge corner in
[`knowledge/`](knowledge/README.md) reads each text and keeps two separate answers:

- **Is the record right?** `proven` means only that the text really says this, as confirmed by a second reader
  who did not write the record. It never means the claim is true.
- **How strong is the claim?** Levels `E0` to `E4`. A teaching or an opinion stays `E0` however it is worded.

![What the texts rest on: core findings by evidence level and shelf, and the claims about the whole corpus that are stated or open.](docs/visuals/evidence.en.svg)

The views built from the corner, in English and Russian, are in [`knowledge/views/`](knowledge/views/README.md):
an evidence map per text, the claims about the whole corpus with the open ones and why they failed, theses that rest
on rejected records, the sources the texts lean on most, links to ASRP research, and a brief of what can honestly be
said outside. The research-register essays (crystals, the Ovsyannikova–Banchenko hypothesis, Time as Medicine) are
hypotheses in their own words; the views show where they are stronger than the studies they cite.

## Search

```bash
rg "neurointerface" documents/ topics/
```

```bash
rg --files documents/ -g "content.en.md"
```

```bash
rg "source_document_id|published_at|languages" documents/ -g "metadata.yaml"
```

## How this repository is kept

- Texts are kept as published. Edits to a text are limited to broken links and privacy (see `git log -- documents/`).
- Navigation pages, Russian cards, counts and pictures are generated: `python3 tools/build_hub.py`. Knowledge
  views: `python3 tools/build_knowledge_views.py`. Both have `--check`; `python3 -m pytest tests` runs them with the
  link and picture checks. The shelf of each text is set in [`topics/topics.yaml`](topics/topics.yaml).
- The raw export of the school's site is not in this repository, not even as a pointer folder.

```text
.
├── README.md, README.ru.md       this page in English and Russian
├── AGENTS.md, CONTRIBUTING.md    how to change the hub (agents, people)
├── SECURITY.md                   what is published here and how to report a problem
├── metadata.yaml                 machine-readable passport; hub_snapshot is generated
├── .asrp/                        ASRP ecosystem links and the knowledge-views switch
├── documents/<folder>/           one text: cards, content.ru.md / content.en.md, metadata.yaml, images/
├── topics/                       shelves (topics.yaml sets them; the pages are generated)
├── knowledge/                    knowledge corner: records, findings, sources, claims; views/ is generated
├── docs/visuals/                 generated pictures (English and Russian)
├── tools/                        build_hub.py, build_knowledge_views.py
└── tests/                        checks that the generated files are current and every link resolves
```

## Rights

Each text's `metadata.yaml` carries its `license_note`: the texts are free public material, and the rights belong
to their authors or right holders. This repository has no licence file and grants no licence of its own.

## Support

<div align="center">

[![💛 Support our work / Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **If this work is valuable to you — support us.** 7 patron tiers from Principal Philanthropist to Individual Contributor.
>
> **Support:** <https://asrp.tech/en/patrons>
> **Investment inquiries:** _pending — provide URL when available_

</div>

## ASRP ecosystem

| Repository | Role |
|---|---|
| [`AdvancedScientificResearchProjects`](https://github.com/AdvancedScientificResearchProjects) | ASRP organization root |
| [`asrp-portfolio-public`](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public) | Public engineering portfolio |
| [`Hyperbolic_Field_Agricultural_Study`](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) | Public research study (precedent) |
| [`OmniVoice-Studio`](https://github.com/AdvancedScientificResearchProjects/OmniVoice-Studio) | Public open-source voice tooling |

The wider ASRP ecosystem also has private repositories (school platform, courses, research hubs, the `asrp.memory`
verify-lab); they are not linked here. Machine-readable links: [`.asrp/project.yaml`](.asrp/project.yaml).

### Patent filings (context only)

This hub is a library of texts and rests on no patent filing; no number is invented for it. The ASRP filings below
are listed for context. Read each one as an application unless its own repository shows it granted; none of them is
a patent of this hub or of the company.

| Filing | Repository |
|---|---|
| FBHFS KZ 2025/1095.1 | [`denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent) |
| ASRP.art KZ 2025/0592.1 + PCT | [`denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent`](https://github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent) |
| ASRP.drift KZ 413554 | [`denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent`](https://github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent) |
| GFS KZ 2025/1096.1 | [`denisbanchenko/Kazpatent_Global_Forecasting_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent) |
| Biophotonic KZ 2025/1097.1 | [`denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent) |
| Inspira-X KZ 2025/0914.1 | [`denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent`](https://github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent) |
| Body Food System | [`denisbanchenko/Kazpatent_Body_Food_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent) |

## Contact

| | |
|---|---|
| Organization | Advanced Scientific Research Projects LLP |
| Country | Republic of Kazakhstan |
| Website | [`asrp.tech`](https://asrp.tech) |
| Email | [`info@asrp.tech`](mailto:info@asrp.tech) |

Public sources of the school's texts: [Arcanum12th](https://arcanum12th.education/),
[Arcanum12th free materials](https://arcanum12th.education/en/documents),
[About Arcanum12th](https://arcanum12th.education/en/about), [ASRP.media](https://asrp.media/).

Status: the hub is active and publishes only public Arcanum12th school materials, with the raw internal export
excluded. Security and privacy: [SECURITY.md](SECURITY.md).
