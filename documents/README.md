# Documents Index

This directory contains the migrated article archive. It is the primary catalog for the knowledge hub.

## Status Buckets

- [active/](active/README.md) - source records with `active: true`.
- [inactive/](inactive/README.md) - source records with `active: false` and no real deletion timestamp.
- [deleted/](deleted/README.md) - source records with a real `deletedAt` timestamp, if any appear later.

The legacy source value `1969-12-31T23:00:00.000Z` is treated as "not deleted".

## Article Folder Contract

Every migrated article folder should contain:

- `README.md` - article card, abstract, available translations, and hub navigation.
- `metadata.yaml` - structured source metadata for indexing and validation.
- `content.en.md` and/or `content.ru.md` - clean Markdown article bodies.
- `images/<image-slug>/original.*` - local image binary when available.
- `images/<image-slug>/metadata.yaml` - image source, local file, status, caption, alt text, checksum, and occurrence metadata.

## Current Archive

| Metric | Count |
| --- | ---: |
| Total articles | 85 |
| Active | 66 |
| Inactive | 19 |
| Deleted | 0 |
| Articles | 60 |
| Lessons | 23 |
| Unknown type | 2 |
| Image metadata records | 881 |
| Local image binaries | 220 |
| Missing-source image placeholders | 661 |

## Topic Entry Points

| Topic | Articles |
| --- | ---: |
| [AI & Software Engineering](../topics/ai-and-software.md) | 23 |
| [Electronics & Operating Systems](../topics/electronics-and-systems.md) | 8 |
| [ASRP Research & Biomedicine](../topics/asrp-research.md) | 5 |
| [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) | 8 |
| [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) | 14 |
| [Memoir & Reflections](../topics/memoir-and-reflections.md) | 19 |
| [Reference & Miscellaneous](../topics/reference-and-misc.md) | 8 |

## Migrated Articles

| Status | Index | Article | Languages | Type | Images | Topic |
| --- | --- | --- | --- | --- | --- | --- |
| active | 2 | [How I found my way home or events that change us forever—part eight](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-eight/README.md) | `en`, `ru` | `article` | 10 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 3 | [Know Your “Caste”](active/know-your-caste/README.md) | `ru` | `article` | 4 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 4 | ['Psychokinesis', 'Psionics' are myths and charlatan fabrications?](active/psychokinesis-psionics-are-myths-and-charlatan-fabrications/README.md) | `en`, `ru` | `article` | 36 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 5 | [Why would an eagle need binoculars if it won't even look at a hummingbird, or how official science has approached…](active/why-would-an-eagle-need-binoculars-if-it-wont-even-look-at-a-hummingbird/README.md) | `en`, `ru` | `article` | 17 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| active | 6 | [Few realize that all citizens of the USSR are well aware of a real spell, it always sounded from the blue screens of televisions.](active/secret-spell-known-to-all-ussr-citizens-from-tv-screens/README.md) | `en`, `ru` | `article` | 67 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 7 | [How to become a successful person or what am I doing wrong](active/how-to-become-a-successful-person-or-what-am-i-doing-wrong/README.md) | `en`, `ru` | `article` | 17 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 8 | [How I found my way home or events that change us forever—part ten](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-ten/README.md) | `en`, `ru` | `article` | 6 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 9 | [“For the chosen ones” or does “Magic” really exist — part two](active/for-the-chosen-ones-or-does-magic-really-exist-part-two/README.md) | `ru` | `article` | 6 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 10 | [Philosophy and the secret meaning - 'Donation'](active/philosophy-and-the-secret-meaning-donation/README.md) | `ru` | `article` | 28 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 11 | [What is 'Cocoon'— a fragment of the course—'The Art of Dreaming'—'The First Gate' (second lecture, second cycle—part one)—'The Concept of “Cocoon” in “Magic”'](active/what-is-cocoon-the-art-of-dreaming-first-gate/README.md) | `en`, `ru` | `lesson` | 10 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 12 | [How I found my way home or events that change us forever—part three](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-three/README.md) | `en`, `ru` | `article` | 4 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 13 | [Liberate Yourself](active/liberate-yourself/README.md) | `en`, `ru` | `article` | 3 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 14 | [When everything fell into place](active/when-everything-fell-into-place/README.md) | `ru` | `article` | 20 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 16 | [How I found my way home or events that change us forever—part seven](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-seven/README.md) | `en`, `ru` | `article` | 5 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 17 | [How I found my way home or events that change us forever—part five](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-five/README.md) | `en`, `ru` | `article` | 7 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 18 | [How I found my way home or events that change us forever—part four](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-four/README.md) | `ru` | `article` | 9 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 19 | [How I found my way home or events that change us forever—part six](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-six/README.md) | `en`, `ru` | `article` | 16 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 21 | [“I See You” is an ancient greeting among one of the African peoples, namely the Zulus.](active/i-see-you-is-an-ancient-greeting-among-one-of-the-african-peoples-namely-the-zulus/README.md) | `en`, `ru` | `article` | 25 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| active | 22 | [How I found my way home or events that change us forever—part two](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-two/README.md) | `en`, `ru` | `article` | 6 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 23 | [Magical technologies—part one](active/magical-technologies-part-one/README.md) | `ru` | `lesson` | 25 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 24 | [Точка Сборки — фрагмент курса 'Искусство Сновидений' — 'Первые врата' (вторая лекция второго цикла — часть вторая) — 'Место, где собирается восприятие'](active/tochka-sborki-fragment-kursa-iskusstvo-snovideniy-pervye-vrata-vtoraya-lektsiya-vtorogo-tsikla-chast-vtoraya-m/README.md) | `ru` | `lesson` | 0 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 25 | [The seductive mummy, or there would be no happiness, if not for happiness helped](active/the-seductive-mummy-or-there-would-be-no-happiness-if-not-for-happiness-helped/README.md) | `en`, `ru` | `article` | 12 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| active | 26 | [Motivation and value scale or the continuation of the story with "Castes"](active/motivation-and-value-scale-or-the-continuation-of-the-story-with-castes/README.md) | `ru` | `article` | 21 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 27 | [Why am I so complicated](active/why-am-i-so-complicated/README.md) | `en`, `ru` | `article` | 18 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 28 | [Eleven or all twelve dimensions of your consciousness—fragment of the course 'The Art of Lucid Dreaming—The First Gate'](active/eleven-or-all-twelve-dimensions-of-your-consciousness-fragment-of-the-course-the-art-of-lucid-dreaming-the-fir/README.md) | `en`, `ru` | `lesson` | 110 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 29 | [Artifacts | Amulets—manufacturing and usage technologies—course fragment](active/artifacts-amulets-manufacturing-and-usage-technologies-course-fragment/README.md) | `ru` | `lesson` | 41 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 30 | [The power of attraction or the 6th systemic channel of 'The Genius of Planet Earth' and the layout in the 'Tarot System' reflecting its work](active/the-power-of-attraction-or-the-6th-systemic-channel-of-the-genius-of-planet-earth-and-the-layout-in-the-tarot-/README.md) | `en`, `ru` | `lesson` | 32 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 31 | [What Covid-19 taught me or how Magic and creating courses helped me survive at the height of the pandemic](active/what-covid-19-taught-me-or-how-magic-and-creating-courses-helped-me-survive-at-the-height-of-the-pandemic/README.md) | `en`, `ru` | `article` | 7 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 32 | [Hard in learning, easy in space](active/hard-in-learning-easy-in-space/README.md) | `ru` | `article` | 0 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| active | 33 | [The Society of 'Magi'—a fragment of the 'Artifacts' course](active/the-society-of-magi-a-fragment-of-the-artifacts-course/README.md) | `en`, `ru` | `lesson` | 11 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 34 | [How to Call the “Other Side”, or About the Phenomenon of Electronic Voice](active/how-to-call-the-other-side-or-about-the-phenomenon-of-electronic-voice/README.md) | `en`, `ru` | `article` | 62 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 35 | [You Have the Right](active/you-have-the-right/README.md) | `ru` | `article` | 8 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| active | 36 | [Does Magic Exist](active/does-magic-exist/README.md) | `en`, `ru` | `article` | 19 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 37 | [“For the Chosen Ones” or does “Magic” really exist — Part One](active/for-the-chosen-ones-or-does-magic-really-exist-part-one/README.md) | `ru` | `article` | 17 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 38 | [How I found my way home or events that change us forever—part one](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-one/README.md) | `en`, `ru` | `article` | 12 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 39 | [How I found my way home or events that change us forever—part ten](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-ten-2/README.md) | `en`, `ru` | `article` | 0 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 41 | [Totem or “Magical Animal of Power”](active/totem-or-magical-animal-of-power/README.md) | `en`, `ru` | `lesson` | 18 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 42 | [“Consciousness access to the subconscious and direct control of the body”—“Autonomous nervous system”— course fragment—“The Art of Dreaming”—“The First Gate”](active/consciousness-access-to-the-subconscious-and-direct-control-of-the-body-autonomous-nervous-system-course-fragm/README.md) | `en`, `ru` | `lesson` | 27 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 43 | [“What Are Dreams”—a fragment of the course—“The Art of Dreaming”—“First Gates” (first lecture, first cycle—part one)—“Biological Communication Systems”](active/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/README.md) | `ru` | `lesson` | 17 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 44 | [Adrenochrome, or how to become a superhuman—fragment of the course "The Art of Dreaming—The First Gate"](active/adrenochrome-or-how-to-become-a-superhuman-fragment-of-the-course-the-art-of-dreaming-the-first-gate/README.md) | `en`, `ru` | `lesson` | 25 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| active | 46 | [How I found my way home or events that change us forever—Part ten Part II](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-ten-part-ii/README.md) | `en`, `ru` | `article` | 4 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 47 | [How I found my way home or events that change us forever—part nine](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-nine/README.md) | `en`, `ru` | `article` | 6 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 48 | [Market of Magical forms, objects, and technologies.](active/market-of-magical-forms-objects-and-technologies/README.md) | `en`, `ru` | `lesson` | 30 | [Magic, Artifacts & Esoteric Systems](../topics/magic-and-artifacts.md) |
| active | 49 | [The Path to the Spirit or the Warrior's Way](active/the-path-to-the-spirit-or-the-warrior-s-way/README.md) | `en`, `ru` | `article` | 0 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| active | 52 | [Electronics and Microelectronics](active/electronics-and-microelectronics/README.md) | `ru` | `unknown` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 53 | [Bits and Bytes Demystified: Understanding How Digital Information Forms](active/bits-and-bytes-demystified-understanding-how-digital-information-forms/README.md) | `ru` | `lesson` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 54 | [Communication Protocols: The Language of Electronic Devices](active/communication-protocols-the-language-of-electronic-devices/README.md) | `ru` | `lesson` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 55 | [Understanding the I²C Bus: Principles, Wiring, and Communication Basics](active/understanding-the-i-c-bus-principles-wiring-and-communication-basics/README.md) | `ru` | `lesson` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 56 | [RS Latch Explained: How the Simplest Memory Element Works](active/rs-latch-explained-how-the-simplest-memory-element-works/README.md) | `ru` | `lesson` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 57 | [Profiling Autopilot Systems on QNX with Intel SEAPI: QNX – Remarkable Present or Brilliant Future?](active/profiling-autopilot-systems-on-qnx-with-intel-seapi-qnx-remarkable-present-or-brilliant-future/README.md) | `en`, `ru` | `lesson` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 58 | [Crystals and Their Possible Interaction with the So-Called Human Energy Centers (Chakras): An Attempt at Scientific Justification and Perspectives](active/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/README.md) | `en`, `ru` | `lesson` | 0 | [ASRP Research & Biomedicine](../topics/asrp-research.md) |
| active | 59 | [How to Integrate Google ADK with a Custom Interface: A Step-by-Step Guide with Examples](active/how-to-integrate-google-adk-with-a-custom-interface-a-step-by-step-guide-with-examples/README.md) | `en`, `ru` | `lesson` | 5 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 60 | [Docling in Working with Texts, Languages, and Knowledge](active/docling-in-working-with-texts-languages-and-knowledge/README.md) | `en`, `ru` | `lesson` | 1 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 61 | [My Personal Exam: How I Built an MVP LLM Agent on Google ADK](active/my-personal-exam-how-i-built-an-mvp-llm-agent-on-google-adk/README.md) | `en`, `ru` | `article` | 4 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 62 | [Building a Resume Matcher with tRPC, NLP, and Vertex AI](active/building-a-resume-matcher-with-trpc-nlp-and-vertex-ai/README.md) | `en`, `ru` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 63 | [Google ADK and “Startup Technical Guide: AI Agents”: how Google is redefining the way AI agents are built](active/google-adk-and-startup-technical-guide-ai-agents/README.md) | `en`, `ru` | `unknown` | 6 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 64 | [Building an App Store Review Analysis Pipeline with Python NLP & Data Visualization](active/building-an-app-store-review-analysis-pipeline-with-python-nlp-and-data-visualization/README.md) | `en`, `ru` | `lesson` | 7 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 65 | [Biologically harmonized neurointerfaces: from invasive electrodes to autologous organoids](active/biologically-harmonized-neurointerfaces-from-invasive-electrodes-to-autologous-organoids/README.md) | `en`, `ru` | `article` | 1 | [ASRP Research & Biomedicine](../topics/asrp-research.md) |
| active | 66 | [Voice AI systems based on Jambonz: from telephony to human-machine dialogue](active/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/README.md) | `en`, `ru` | `article` | 5 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 67 | [Построение инфраструктуры AI-агентов: три пути от хаоса к масштабируемым системам](active/postroenie-infrastruktury-ai-agentov-tri-puti-ot-haosa-k-masshtabiruemym-sistemam/README.md) | `ru` | `article` | 6 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 68 | [TRON - Япония, 1980‑е: рождение ОС, опередившей своё время](active/tron-yaponiya-1980-e-rozhdenie-os-operedivshey-svoe-vremya/README.md) | `ru` | `article` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| active | 79 | [The Relationship Between Crystalline Structures and Biological Systems: The Ovsyannikova–Banchenko Hypothesis. Part I](active/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p/README.md) | `en`, `ru` | `article` | 0 | [ASRP Research & Biomedicine](../topics/asrp-research.md) |
| active | 80 | [The Relationship Between Crystalline Structures and Biological Systems: The Ovsyannikova–Banchenko Hypothesis. Part II](active/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/README.md) | `en`, `ru` | `article` | 0 | [ASRP Research & Biomedicine](../topics/asrp-research.md) |
| active | 82 | [Time as Medicine: Prospective ASRP Research in Biomedicine](active/time-as-medicine-prospective-asrp-research-in-biomedicine/README.md) | `en`, `ru` | `article` | 8 | [ASRP Research & Biomedicine](../topics/asrp-research.md) |
| active | 102 | [How to Run LLMs Locally with LM Studio: Complete Guide 2026](active/how-to-run-llms-locally-with-lm-studio-complete-guide-2026/README.md) | `en` | `article` | 5 | [AI & Software Engineering](../topics/ai-and-software.md) |
| active | 103 | [Как запускать LLM локально с LM Studio: Полное руководство 2026](active/kak-zapuskat-llm-lokalno-s-lm-studio-polnoe-rukovodstvo-2026/README.md) | `en`, `ru` | `article` | 5 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 1 | [The Great Pyramid of Giza](inactive/the-great-pyramid-of-giza/README.md) | `en`, `ru` | `article` | 1 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| inactive | 15 | [How I found my way home or events that change us forever—part eleven II](inactive/how-i-found-my-way-home-or-events-that-change-us-forever-part-eleven-ii/README.md) | `en`, `ru` | `article` | 1 | [Memoir & Reflections](../topics/memoir-and-reflections.md) |
| inactive | 20 | [Career layout system (article under revision)](inactive/career-layout-system-article-under-revision/README.md) | `ru` | `lesson` | 6 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| inactive | 40 | [Lucid Dreaming — The Question's History or Dreams as an Art](inactive/lucid-dreaming-the-question-s-history-or-dreams-as-an-art/README.md) | `en`, `ru` | `lesson` | 0 | [Dreaming & Consciousness](../topics/dreaming-and-consciousness.md) |
| inactive | 45 | [The cost issue or the question of price](inactive/the-cost-issue-or-the-question-of-price/README.md) | `en`, `ru` | `article` | 1 | [Reference & Miscellaneous](../topics/reference-and-misc.md) |
| inactive | 69 | [RTOS - ОС БВК (Операционная Система Бортового Вычислительного Комплекса) (БИСЕР-4) и ДРАКОН (Дружественный Русский Алгоритмический язык, Который Обеспечивает Наглядность): связка котороя за всю историю человечества имело чило ошибок раное 0.](inactive/rtos-os-bvk-operatsionnaya-sistema-bortovogo-vychislitelnogo-kompleksa-biser-4-i-drakon-druzhestvennyy-russkiy/README.md) | `ru` | `article` | 0 | [Electronics & Operating Systems](../topics/electronics-and-systems.md) |
| inactive | 84 | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 85 | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-2/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 86 | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-3/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 87 | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-4/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 88 | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-5/README.md) | `ru` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 89 | [ИИ-агент помощник в написании статей: как я построил систему на Cursor + Obsidian](inactive/ii-agent-pomoschnik-v-napisanii-statey-kak-ya-postroil-sistemu-na-cursor-obsidian/README.md) | `ru` | `article` | 1 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 90 | [Cursor CLI и как меняется разработка с появлением ИИ](inactive/cursor-cli-i-kak-menyaetsya-razrabotka-s-poyavleniem-ii/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 91 | [Cursor CLI и как меняется разработка с появлением ИИ](inactive/cursor-cli-i-kak-menyaetsya-razrabotka-s-poyavleniem-ii-2/README.md) | `en`, `ru` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 92 | [Obsidian для управления знаниями: как организовать персональную базу знаний](inactive/obsidian-dlya-upravleniya-znaniyami-kak-organizovat-personalnuyu-bazu-znaniy/README.md) | `ru` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 93 | [IT-AI-org: Фреймворк для оркестрации мульти-агентной разработки](inactive/it-ai-org-freymvork-dlya-orkestratsii-multi-agentnoy-razrabotki/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 94 | [ИИ агент для создания отчетов в PDF: автоматизация генерации красивых документов](inactive/ii-agent-dlya-sozdaniya-otchetov-v-pdf-avtomatizatsiya-generatsii-krasivyh-dokumentov/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 95 | [Алгоритм автоматической обработки заказов и загрузки в Business Central](inactive/algoritm-avtomaticheskoy-obrabotki-zakazov-i-zagruzki-v-business-central/README.md) | `en` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
| inactive | 96 | [ИИ-агент помощник в написании статей: как я построил систему на Cursor + Obsidian](inactive/ai-agent-assistant-in-writing-articles-cursor-obsidian/README.md) | `en`, `ru` | `article` | 0 | [AI & Software Engineering](../topics/ai-and-software.md) |
