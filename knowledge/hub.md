# Hub map — arcanum12th-documents
# Карта хаба — arcanum12th-documents

What this body of 68 school documents says as a whole, what it rests on, and how it meets ASRP research. The claims
live in `claims.yaml` (51 claims, 309 members); every number below is computed from the files of this corner
(`documents/`, `findings/`, `sources.yaml`, `documents/*/metadata.yaml`) on 2026-12-09. Claims were written by one agent run (`agent:opus:run-arcanum12th-documents-0701`) and checked by a second one
(`agent:sonnet:run-arcanum12th-documents-0702`, 2026-12-09): 22 claims passed and stay `stated`; 29 failed the semantic
check and are `open`, marked **[open]** below. For each, `verification.notes` in `claims.yaml` says what failed and what
narrower wording would hold. An open claim is a lead, not a finding about the corpus.

How to read a claim: open `claims.yaml`, take the `members` (global ids `arcanum12th-documents:f-…`), find each finding in
`findings/<document>.yaml` and read its `quote` at its `locator`. `notes_en` gives the kind, the documents, the strength,
the counter-members and the research links. The hub never says whether a teaching is true; it says what the corpus says
and what that rests on.

## 1. The corpus at a glance
## 1. Корпус в целом

| | |
|---|---|
| Documents | 68 — memoir 14, practice-guide 13, course-fragment 11, explainer 9, opinion 9, hypothesis-essay 6, review 3, reference 2, news 1 |
| Topic (as recorded) | ai-and-software 21, memoir-and-reflections 17, magic-and-artifacts 15, dreaming-and-consciousness 5, electronics-and-systems 5, asrp-research 4, reference-and-misc 1 |
| Author as printed (`author_en`) | Banchenko 24, Kapustin 8, not printed 36 |
| Findings | 2235 (core 618); basis of core: study-text 308, own-text 307, own-data 3 |
| Core types | observation 136, teaching 73, opinion 69, definition 68, hypothesis 63, personal-account 49, method 40, mechanism 39, causal 31, other 50 |
| Core evidence level | E0 380, E1 238 (no core finding above E1) |
| Sources | 799 — resolved 188, probable 294, unresolved 317 |

**Two corpora in one.** Dates (`published_at` in `metadata.yaml`, CMS timestamps) split the hub in two:

| Year | Docs | Topics |
|---|---|---|
| 2020 | 20 | magic-and-artifacts 8, dreaming-and-consciousness 4, memoir 3, electronics 2, ai-and-software 2, misc 1 |
| 2021 | 19 | memoir-and-reflections 12 (the "How I found my way home" series), magic-and-artifacts 5, dreaming 1, ai 1 |
| 2022-2024 | 4 | memoir 2, magic-and-artifacts 2 |
| 2025 | 9 | ai-and-software 6, electronics 2, asrp-research 1 |
| 2026 | 2 | asrp-research 2 (Ovsyannikova–Banchenko I-II) |
| undated | 14 | ai-and-software 12, asrp-research 1 (Time as Medicine), electronics 1 |

The 2020-2021 layer is the Magic school (course fragments, caste essays, memoirs); the 2025-2026 and undated layer is
technical writing plus four research-register essays. Core findings by topic (documents / core / own-text / E0 /
teaching+opinion+hypothesis): magic-and-artifacts 15 / 147 / 83 / 118 / 73 · memoir-and-reflections 17 / 138 / 59 / 64 / 33 ·
ai-and-software 21 / 186 / 94 / 94 / 47 · dreaming-and-consciousness 5 / 49 / 23 / 30 / 13 · electronics-and-systems
5 / 47 / 20 / 24 / 9 · asrp-research 4 / 39 / 23 / 38 / 23 · reference-and-misc 1 / 12 / 5 / 12 / 7.

## 2. Themes and claims
## 2. Темы и утверждения

Claims by kind: recurring-idea 15 · gap 7 · presentation 6 · basis 4 · drift 4 · shared-source 4 · chain 3 ·
stronger-than-source 3 · stronger-than-study 3 · tension 1 · contradiction 1.

### 2.1 The Magic system: what the teaching says
### 2.1 Система Магии: что говорит учение

The 2020-2021 texts teach one coherent system, and they state it consistently.

- `c-caste-doctrine-recurs` **[open]** — castes fixed by birth (three human castes plus Magi) set field, values and access to Magic; 7 documents, no cited work.
- `c-caste-basis-axiom-vs-anatomy` — the same doctrine is "axioms" in one text, brain anatomy (a retold fortyfold variation) in another, zodiac stages in a third.
- `c-gaia-conscious-planet` — Earth as a conscious superorganism of which people are elements; 8 documents; status drifts from "proven hypothesis" to "axiom".
- `c-assembly-point-central` — the assembly point is the master variable: perception, caste, abilities; Magic = its controlled movement; 7 documents (verifier removed the cocoon member).
- `c-assembly-point-castaneda-plus-chakras` — the term is Castaneda's; the chakra scale, extrasensory channels and caste link are the author's additions.
- `c-seven-bodies` — a person is seven bodies with their own mass and organs; 4 documents, source = the author's courses.
- `c-system-channels-fifteenth-drift` **[open]** — Tarot arcana are numbered system channels of the Genius of the Earth; the 15th channel gets three different jobs.
- `c-pineal-organ-of-magic` **[open]** — the pineal gland as the organ of magical perception (adrenochrome, calcification, "multidimensional vision").
- `c-adrenochrome-article-reused` **[open]** — the adrenochrome lecture is reused as an explanation in two later texts.
- `c-breath-ph-opens-access` **[open]** — breathing that shifts blood pH opens hidden states; 3 lectures, no measurement.
- `c-planet-wide-brain-sync` — REM sleepers form one "biological mainframe"; the Schumann resonance synchronises all brains; 4 documents.
- `c-totem-earthquake-consistent` — the Totem teaching on earthquakes is told the same way in 2020 and 2021.

### 2.2 How the teaching argues
### 2.2 Как учение аргументирует

- `c-critics-explained-by-suppression` — 8 documents explain missing evidence or critics by suppression, disinformation or ignorance; 2 documents cut against it.
- `c-irreproducibility-shield-persists` **[open]** — "not meeting or reproducing it is no evidence against it": 2020 Magic essays and the 2026 research-register hypothesis alike.
- `c-magic-is-science-definitions-drift` **[open]** — Magic is "a science" in 6 documents, under five different definitions.
- `c-magic-exist-repeats-chosen-two` **[open]** — the 2023 essay restates the 2020 essay point by point.
- `c-mechanisms-deferred-to-own-articles` — key mechanisms are deferred to the author's other articles and courses, linked but not shown.
- `c-real-papers-used-by-analogy` **[open]** — real papers are named, then a step is taken that the papers do not take; the articles print the limit themselves.
- `c-ans-control-stronger-than-sources` **[open]** — Kox 2014 and Muzik 2018 become "a direct indication" of conscious control of the autonomic nervous system.
- `c-ancient-civilisations-ahead` **[open]** — earlier civilisations had a science ahead of ours, on an unnamed tradition.
- `c-closed-elite-markets` **[open]** — advanced technologies traded on closed markets of initiated elites, up to extraterrestrial trade.
- `c-artifacts-necessary-not-measured` **[open]** — artifacts and magical machines have a "registrable" effect that is never registered.
- `c-evidence-offered-is-own-media` **[open]** — where evidence is offered, it is the author's own video, post list or student reviews.
- `c-tarot-precise-without-accuracy` **[open]** — Tarot is a "precise science"; no accuracy figure anywhere.

### 2.3 The "How I found my way home" series (2021)
### 2.3 Серия «Как я нашёл дорогу домой» (2021)

- `c-lazar-reference-point` — Lazar's account is the yardstick for parts five to nine.
- `c-ufo-series-reads-sources-stronger` **[open]** — element 115 "confirmed" and a DoD statement read as "official recognition", against the series' own quotes.
- `c-arecibo-reply-thread` **[open]** — crop pictograms as a reply from another civilisation, decoded by unnamed researchers.
- `c-personal-accounts-without-witness` **[open]** — the strongest memoir events rest on recollection alone; several texts admit memory gaps.

### 2.4 Research-register essays and ASRP research
### 2.4 Эссе в научном регистре и исследования ASRP

- `c-research-register-hedges` **[open]** — the 2025-2026 essays call their main claims hypothetical; the 2020 teachings were axioms. Counter-members record the strong sentences that remain.
- `c-time-as-medicine-stronger-than-studies` — the hyperbolic-field programme retold as a working therapy class, while research holds all results preliminary.
- `c-crystal-eeg-two-works-overstated` — "both works demonstrate crystal influence" vs the DAAT audit's "one uncontrolled study plus a dowsing preprint".
- `c-chakra-gland-map` — the chakra-plexus-gland map, stated in the article's own voice; the DAAT audit counts zero empirical sources.
- `c-daat-crystal-sold-before-study` **[open]** — in 2020 the DAAT crystal is already auctioned and "helped a lot"; the DAAT study has no human data.
- `c-gfs-motivates-app-review-signal` **[open]** — GFS named as the frame of an app-review sentiment pipeline.

### 2.5 How ASRP is presented, and how that changes
### 2.5 Как подаётся ASRP и как это меняется

- `c-asrp-named-only-from-2025` **[open]** — ASRP is named in the prose of 8 documents (2 dated 2025, 6 undated); none of the 43 documents dated 2020-2024 names it. A case-insensitive search for "ASRP" also hits the crystals article (2025), which only links asrp.media.
- `c-asrp-self-description-varies` — research infrastructure, holding, EdTech company, journal builder, biomedical department.
- `c-asrp-products-running-vs-planned` **[open]** — Arcanum12th "already" uses agents; the Docling pilot is a plan.
- `c-commercial-frame` — 25 documents promote the author's courses, books, services or donations (`links_other_hubs` relation promotes: 50 links).

The shift is from a personal Magic school (mostly 2020-2021; author printed as Banchenko in 24 documents; ASRP never named) to an ASRP
technical and research voice (2025-2026, author printed as Kapustin in 8 documents). The defence against non-replication
(`c-irreproducibility-shield-persists`, open: it holds for chosen-ones part one and the 2026 hypothesis, not for part two) is the one
recorded idea that crosses the shift.

### 2.6 Technical articles
### 2.6 Технические статьи

- `c-architecture-not-model` **[open]** — reliability of AI agents comes from architecture, not the model; 5 articles.
- `c-telephony-series-one-model` **[open]** — one ownership model across the four-part telephony series.
- `c-decomposition-without-metric` — splitting agents "improved quality", with no metric in either text.
- `c-production-experience-unnamed` **[open]** — lessons rest on one unnamed integration or client each.
- `c-lm-studio-guide-twice` — the same guide twice (EN, RU), same unmeasured near-FP16 claim.
- `c-electronics-lessons-unsourced` — five electronics lessons rest on unidentified sources.

## 3. Source base
## 3. База источников

**Kinds of the 799 sources:** web 184 · other 106 · own-publication 102 · video 71 · article 66 · book 56 · unspecified 52 ·
tradition 36 · personal-experience 31 · course 26 · media-article 23 · interview 16 · report 11 · oral-teaching 10 ·
internal-experiment 5 · asrp-study 2 · dataset 1 · thesis 1. **Attribution:** explicit 484 · named 200 · implicit 97 ·
none 16 · speaker 2.

**What the corpus leans on most** (source records matched by id, title, venue or URL; documents = distinct documents in
`cited_in`):

| Family | Source records | Documents |
|---|---|---|
| Wikipedia-type pages ("wiki") | 154 | 37 |
| The author's own publications (kind own-publication) | 102 | 36 |
| Personal experience (kind personal-experience) | 31 | 30 |
| Courses (kind course) | 26 | 24 |
| Traditions (kind tradition) | 36 | 22 |
| Tarot (id or title) | 39 | 20 |
| Chakras / assembly point (id or title) | 24 | 15 |
| Castaneda (id or title) | 21 | 12 |
| Gaia / Lovelock / Lenton (id or title) | 14 | 11 |
| Lazar (id or title) | 7 | 5 |

**Single source records cited by the most documents:** the Udemy Tarot course (7 documents) · the author's article
"How to become a successful person" (5) · Lovelock–Margulis Gaia, the caste article "Why would an eagle need
binoculars", the Basics of Extrasensory Perception course, the Tarot book, the caste-motivation article (4 each).

**Inside the corpus** (`links_internal`, 253 links: related 96, cites 88, part_of_series 55, repeats_idea 5, expands 4,
continues 4, contradicts 1): the most-cited documents are Artifacts | Amulets (12), The Power of Attraction (12), the
caste-motivation article (9) and the Market of Magic fragment (7). See `c-closed-citation-network` (open: 12 documents is not more than Castaneda's 12),
`c-castaneda-most-named-outside-author`, `c-wikipedia-scaffold`, `c-gaia-peer-review-deferred`.

**What rests on what.** Definitions, history and physiology rest on encyclopedia pages (`c-wikipedia-scaffold` is open: its contrast with the teaching is not carried; one teaching claim also cites Wikipedia); the teaching rests on the author's
voice, his other articles and courses, and an unnamed "Magic tradition"; Castaneda supplies the vocabulary of
perception; real papers (Kox, Muzik, Blue Brain, Sudakov, the IQ studies) are named but used by analogy (`c-real-papers-used-by-analogy` is open: for Lenton the article prints no limit). The
technical articles rest on the author's own production work and on vendor documentation. Only 2 sources are of kind
asrp-study, and 13 carry `asrp_ref` (9 of them point to other documents of this corpus, 4 to research).

## 4. Bridges to research
## 4. Мосты к исследованиям

The document records hold 47 `links_research` from 23 documents: same_topic 40, qualifies 5, undermines 2; strength
thematic 42, direct 5. Target corners: research-hub 19, hyperbolic-daat-crystal 12, uap-reverse-engineering 12,
global-forecasting-system 3, hyperbolic-blood-plasma 1. **No document record has a link of relation `explains`**: no
school text retells an ASRP study by name. The claims add two `explains` chains (Time as Medicine → hyperbolic programme;
App Store pipeline → GFS) where a finding rests on a source with `asrp_ref`.

| Document | Research id | Relation |
|---|---|---|
| d-time-as-medicine-… | research-hub:c-all-asrp-results-preliminary-not-confirmatory · research-hub:c-no-direct-primary-endpoint-measured | explains (claim) · stronger than study |
| d-time-as-medicine-… | hyperbolic-platform:p-1 · research-hub:c-channel19-accelerates-channel21-decelerates · hyperbolic-blood-plasma:t-main | qualifies · same_topic · same_topic |
| d-crystals-chakras-… | hyperbolic-daat-crystal:f-p3-…-c6-crystals-change-eeg-one-weak-source | qualifies/direct (record) · undermines (claim) |
| d-crystals-chakras-… | hyperbolic-daat-crystal:f-p3-…-c7-gland-map-zero-empirical-sources · …-serpent-power-no-glands-plexuses · …-chakra-article-gdv-no-validated-endocrine-link | undermines · qualifies · undermines |
| d-crystals-chakras-… | research-hub:c-expectancy-and-placebo-explain-crystal-and-biofield-effects · research-hub:c-hyperbolic-field-theory-supports-biological-effect | qualifies · qualifies |
| d-building-an-app-store-… | global-forecasting-system:t-main · global-forecasting-system:p-no-accuracy (claim) | same_topic/direct · explains → qualifies |
| d-market-of-magical-forms-… · d-covid-19-taught-me-… | hyperbolic-daat-crystal:t-main | same_topic (DAAT by name only) · qualifies (claim) |
| d-tochka-sborki-… · d-i-see-you-… · d-market-of-magical-forms-… | hyperbolic-daat-crystal:p-5-centre-to-assembly-point | same_topic |
| d-what-is-cocoon-… · d-ovsyannikova-banchenko-hypothesis-p2 | hyperbolic-daat-crystal:t-main | same_topic |
| d-how-i-found-my-way-home parts 4-9 and ten-II (7 documents) | uap-reverse-engineering:p-archives-record-not-validate / t-main | same_topic |
| d-how-i-found-my-way-home-part-seven | uap-reverse-engineering:f-dubna-element115-refs-no-antigravity-observed · f-lazar-chernobrov-core-lazar-unfalsifiable-with-public-evidence | same_topic (record) · qualifies (claim) |
| d-what-are-dreams-… · d-psychokinesis-… · d-does-magic-exist | research-hub:c-em-schumann-mechanism-is-hypothesis | same_topic (record) · qualifies (claim) |
| d-what-are-dreams-… · d-psychokinesis-… | research-hub:c-percipient-and-psi-style-reports-unestablished | same_topic (record); the claim link was removed by the verifier (the research claim is about percipient sessions, not rabbit experiments) |
| d-adrenochrome-… · d-artifacts-amulets-… | research-hub:c-dream-forecasting-mechanism-hypotheses-untested | same_topic (record) · qualifies (claim, Gaia) |
| d-adrenochrome-… · d-consciousness-access-… | research-hub:c-banchenko-papers-misstate-duane-kline-kox | same_topic (direct for consciousness-access: Kox 2014) |
| d-artifacts-amulets-… · d-ovsyannikova-banchenko-hypothesis-p2 | research-hub:c-expectancy-and-placebo-explain-crystal-and-biofield-effects | same_topic (record) · qualifies (claim) |
| d-docling-… | global-forecasting-system:t-main | same_topic (the demo prints the GFS paper) |
| d-adrenochrome-… | global-forecasting-system:f-p2-literature-notes-and-bem-precognition-lovelock1989-gaia-not-intelligent | same_topic |

**Where the article is stronger than the study:** `c-time-as-medicine-stronger-than-studies`,
`c-crystal-eeg-two-works-overstated` (both passed), `c-daat-crystal-sold-before-study` (open: only the name DAAT is shared). Where it is
stronger than its outside source: `c-ans-control-stronger-than-sources`, `c-ufo-series-reads-sources-stronger`,
`c-real-papers-used-by-analogy` (all three open; see their verification notes).
All 15 research members resolve with `--corners` (research-hub and its studies, branch feat/knowledge-graph).

## 5. Tensions
## 5. Напряжения

- **Contradiction (one):** `c-magic-lead-2000-vs-8000-years` — Magic leads academic science by "about 2000 years"
  (Artifacts | Amulets) and by "8000 years" (For the chosen ones, part one). Both quotes are verified own-text; the figures differ, their scopes differ slightly (verifier note).
- **Tension:** `c-assembly-point-gradual-vs-sudden` — "moves only smoothly" vs a one-night shift; not shown to exclude each other.
- **Drift (passed):** `c-gaia-conscious-planet` ("proven" vs "axiom"), `c-caste-basis-axiom-vs-anatomy`.
- **Drift (open, not to be relied on):** `c-system-channels-fifteenth-drift` (one channel, three functions; only three documents tie
  channels to Tarot), `c-magic-is-science-definitions-drift` (only three of six documents call Magic a science),
  `c-soviet-biocommunication-shared-sources` (no 1973 vs 1981 conflict; the 525 vs 535 count stands),
  `c-magic-exist-repeats-chosen-two` (the repetition holds; the corpus-wide inference does not).
- Not recorded as a tension, by rule: the crystals article and Time as Medicine are never set against each other
  (memory hold B); differences of stance are not contradictions.

## 6. Gaps
## 6. Пробелы

Ideas asserted often with no source at all, or with a source that does not carry them. Passed: `c-gaia-peer-review-deferred`
(peer review claimed in 5 documents, no journal named), `c-decomposition-without-metric`, `c-electronics-lessons-unsourced`.
Open (corpus-wide absence not carried by the findings; narrower wording in the verification notes):
`c-tarot-precise-without-accuracy`, `c-artifacts-necessary-not-measured`, `c-evidence-offered-is-own-media`,
`c-personal-accounts-without-witness`. In numbers: 16 sources have attribution none and
97 implicit; 317 of 799 sources are unresolved; 307 of 618 core findings are own-text; 380 of 618 core findings are E0.
Of the 73 core teachings, every one is E0 by rule (a teaching makes no empirical claim).

## 7. Not expressible
## 7. Не выражается в формате

The claims schema (`rules/knowledge/claims.schema.json`) allows only `id, claim_en/ru, members, notes_en/ru,
verification, as_of, origin, same_as`. Nothing in the standard was extended; instead:

1. **kind, documents, strength, counter, research links** — written as labelled lines in `notes_en`/`notes_ru`
   (`kind:`, `documents (N):`, `strength:`, `counter:`, `research:`). Counter-findings are also members with relation
   `qualifies` or `undermines`.
2. **record_status and evidence level of a claim** — no field; kept in `verification` (free object) as `record_status:
   stated`, `evidence_level` (of the claim about the corpus, E1) and `content_level: E0` on claims whose content is a teaching.
3. **same_topic research links** — `members.relation` has no `same_topic`; such links are only in the `research:` note line.
   Links whose relation fits (`qualifies`, `undermines`, `explains`) are members.
4. **`explains` inside the corpus** — the checker (K22) forces `explains` on any member whose source carries `asrp_ref`,
   and 9 `asrp_ref` values point to other documents of this corpus, not to research; in `c-closed-citation-network` it
   therefore means "retells a sibling document".
5. **contradiction and tension** — no relation for "these two members contradict each other"; both members are `supports`
   of the contradiction claim and the kind line says `contradiction`.
6. **document dates** — `published_at` lives in `documents/*/metadata.yaml` (CMS timestamps), not in the document records
   (`published` is empty in all 68), so time claims cite the metadata path in their strength line.

<!-- source-reading 2026-12-11: generated by run/deep/integrate/school/integrate.py -->

## 8. Sources opened (2026-12-11)
## 8. Открытые источники (2026-12-11)

Until now the sources of this hub were appraised from metadata only. On 2026-12-11 the 202 sources named in the readings were opened for the first time (run-arcanum12th-documents-1101) and each attribution of the articles was checked against the text reached; a second agent re-opened the pages and re-found the quotes (run-arcanum12th-documents-1102). Only checks that passed it count below.

| What was reached | Sources |
|---|---|
| full text reached | 67 |
| abstract or summary reached, not the full text | 14 |
| only a catalogue or metadata record reached | 30 |
| no copy reached | 91 |

| Verdict on the attribution (passed checks) | Count |
|---|---|
| supported | 96 |
| partly | 145 |
| contradicted | 12 |
| not-in-text-read | 32 |
| not-checkable | 345 |
| failed or not verified (open) | 51 |

630 of 681 checks passed. Every passed check with a verdict other than not-checkable is a `claim-check` finding next to the finding it checks (269 in all; id `f-chk-<source>-<n>`); the checked finding names it in `verification.notes`. The record status of the checked findings does not change: they say what the article says, and a retold source does not become proven by being opened (K13). Not-checkable mostly means no work is named, the work is a tradition or the author's own experience, or the copy is behind a login or paywall.

**Contradicted** — the source says otherwise than the article attributes to it:

- `f-chk-docling-1` (`f-docling-what-docling-is`): Source describes a general document-conversion toolkit started by an AI-for-knowledge team (IBM Research Zurich). No mention of linguists, digital humanities, corpora, ELAN or FLEx in README or concepts page.
- `f-chk-docling-8` (`f-docling-paper-as-knowledge-graph`): Items link to parents and children (a tree). "Inherently supports linking any node to any other" and queryable argument links are not in the source; the article presents an opinion as a product feature.
- `f-chk-fbi-vault-tesla-2` (`f-evp-fbi-tesla-1938-interplanetary`): Source says: invented 1938, built only after Tesla died (1943), operated from 1950, claims made by the Storms. Article moves it to 1938 build and operation under Tesla's command, and treats a contactee newsletter as an FBI statement. "Subtle plane" not found in the OCR …
- `f-chk-kox-2014-pnas-3` (`f-ans-ctrl-hof-2014-hyperventilation`): The study was run in the Netherlands (Radboud University Medical Centre), not by American scientists. The article's own caption already prints the Dutch address.
- `f-chk-moscovium-naming-2015-1` (`f-hm7-element-115-synthesised`): The name was proposed in June 2016 and approved on 28 November 2016, not 2015. In 2015 (30 Dec) IUPAC only recognised the discovery, with the temporary name ununpentium (Uup). The 2003 experiments and the short-lived isotopes were not checked against these pages.
- `f-chk-muzik-2018-neuroimage-4` (`f-ans-ctrl-muzik-bat-intercostal-glucose`): Abstract says BAT activation was unremarkable; it does not report increased BAT glucose uptake. (Only the abstract was read; the body text could contain a detail, but the abstract's summary points the other way.)
- `f-chk-nvidia-blog-2` (`f-lms-gpu-offload-nvidia`, `f-lmstudio-offloaded-speed-figures-differ`): No 12-15 tok/s value appears in the blog text or table (values are 2.1, 2.5, 3.8, 5.8, 8.2, 39). The number is not from this source.
- `f-chk-semmelweis-history-3` (`f-chosen2-semmelweis-rejection-story`): Birth year 1818 is right; birthplace is wrong (Buda, not Oberdobling near Vienna). The 1851 St Rochus post is supported by an older reprint (PMC7945804: took charge of the obstetric clinic of St. Rochus, May 20, 1851, as unpaid honorary senior physician).
- `f-chk-semmelweis-wikipedia-6` (`f-magic-semmelweis-mortality`): Birth year right; place wrong (Buda, Hungary, not Oberdöbling near Vienna). Döbling is where the asylum was.
- `f-chk-watson-supernature-2` (`f-dreams-bio-watson-supernature-publication`): The Nautilus story is in the body of the book, not in the 1971-dated preface. Caveat: this is the 1973 edition, and a later edition could have changed the preface.
- `f-chk-wiki-gaia-hypothesis-1` (`f-adreno-gaia-proven`): The page calls it a 'предположение' (supposition) from 1970 and says many scientists find it weakly supported or contradicted by evidence. 'Superorganism' appears (lead: 'огромный суперорганизм') but the page says it is one formulation and that the 'single living planetary being' reading is among the …
- `f-chk-wikipedia-links-3` (`f-lucid-dim-vaccines-thiomersal`): Page says thiomersal is an ethylmercury compound, not methylmercury; says ethylmercury 'is eliminated from the body and the brain significantly faster than methylmercury'; says concern was removal from US childhood vaccines from 1999 (so not 'generally' present) and 'scientific consensus that fears about its safety …

**Partly, most material** — on core findings (67 of the 138 partly checks placed on a finding are on core findings; the first 12 by document):

- `f-chk-wiki-adrenochrome-1` (`f-adreno-adrenochrome-produced-in-pineal`): Oxidation part is supported. The words adrenal glands, pineal gland, pharmacies and laboratory synthesis do not appear in the Russian page (searched) and the English page has no 'pineal'. The pineal-gland claim, which the article calls 'most important', is missing; the nearest sentence is that …
- `f-chk-jambonz-docs-3` (`f-call-anatomy-provider-ids-per-leg`): Pages confirm call_sid is the call's unique id. The Dial page says dial creates "one new call, which is bridged to a parent call", so a second call exists, but none of the five pages states that the outbound leg gets its own call_sid, nor …
- `f-chk-lenton-2018-selection-for-gaia-4` (`f-amulets-lenton-two-selections-model`): Source says 'problematic' for global scale only; natural selection is said to work at local and ecosystem scales. '3.5 billion years' does not appear in the text. Also ASRP states the journal is Ecology and Evolution (open, fortnightly); the paper is in Trends in Ecology …
- `f-chk-lenton-latour-2018-gaia-2-2` (`f-amulets-lenton-latour-gaia-2-conclusion`): Strength: the title is a question ('Could humans add some level of self-awareness...'); the text proposes a framework and says there 'is no proof' that such consciousness is more than belated realisation. Not a research 'conclusion'.
- `f-chk-sharf-2022-1` (`f-neuro-organoid-organoids-oscillations`): Supported: functional connectivity and oscillatory (theta) dynamics in organoids. Not supported: 'comparable to that of the cortex'. The paper only says single features 'resemble one facet of functional brain organization' and compares benzodiazepine effects to human cortical EEG; it makes no overall cortex-equivalence claim. The …
- `f-chk-trujillo-2019-1` (`f-neuro-organoid-organoids-oscillations`): Oscillatory network activity is shown, but the paper compares it with preterm infant EEG features, not with the (adult) cortex; it states the activity lacks adult complexity and calls the organoid a model. "Comparable to that of the cortex" and "functional neural networks" overstate the …
- `f-chk-trpc-site-1` (`f-resume-trpc-trpc-definition`): Tagline and procedures-as-functions are on the page ("Procedures are the functions we will use to build your backend"; "without requiring any code generation"). The page does not mention OpenAPI or GraphQL SDL, and does not use the words "TypeScript-first", so those parts are the author …
- `f-chk-kox-2014-pnas-1` (`f-ans-ctrl-kox-pnas-refutes`): Direction is the paper's own conclusion. Strength differs: the paper's evidence is one randomized trial in 12 + 12 healthy young Dutch males, after training, with an experimental endotoxin challenge, and shows an effect of a trained technique, not a general refutation ("NOT THE CASE …
- `f-chk-muzik-2018-neuroimage-1` (`f-ans-ctrl-muzik-cold-brain-glucose`): Brain-region and intercostal-muscle findings are present. But the abstract ties the intercostal glucose uptake to forceful breathing (the Wim Hof Method), not to cold exposure alone, and the subject is a single man. The abstract says the study evoked mild hypothermia; it does not say …
- `f-chk-frohlich-coherence-line-1` (`f-crystal-chakra-frohlich-coherent-vibrations`): Core idea (energy pumping above a threshold excites one collective mode) matches. Not in the abstract: the word 'metabolic' and the analogy to resonant modes of crystals; the abstract compares the effect to Bose-gas condensation. Full text not read, so those two details are unverified, …
- `f-chk-hammerschlag-2015-biofield-physiology-1` (`f-crystal-chakra-biofield-physiology-review-claim`): Strength: the authors 'propose' a descriptor and say the field is 'at an early stage of formation'. 'Recognised' overstates: the paper argues for viability, it does not report recognition. 'Review' is fair (it reviews literature) but it is an advocacy framework by interested authors.
- `f-chk-hammerschlag-2015-biofield-physiology-5` (`f-crystal-chakra-energy-defined-as-measurable-quantities`): The paper gives a definition of biofields and lists EM fields and biophotons; it has zero hits for 'operational' and 'acoust'. It mentions resonance signalling only briefly. 'Operational definition of human biological fields' and 'acousto-electromagnetic modes' are ASRP/article wording, not the paper's.

Open: failed and unverified checks, unplaced checks, and the sources whose readers proposed corrections to kind, year, venue or URL (not ruled on by the verifiers, so not applied) are listed in `runs/run-arcanum12th-documents-1101.yaml`. Opened URLs and the verdict counts per source are in each source's `appraisal`.

Кратко по-русски: источников открыто впервые — 202; проверок атрибуций — 681, из них прошли второго агента — 630: подтверждено 96, частично 145, опровергнуто 12, нет в прочитанном 32, не проверяемо 345. Статусы проверенных выводов не повышены (K13).

<!-- /source-reading -->
