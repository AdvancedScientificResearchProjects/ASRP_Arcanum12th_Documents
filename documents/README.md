# Documents

Migrated articles are grouped by their source status:

- `active/` - source records with `active: true`.
- `inactive/` - source records with `active: false` and no real deletion timestamp.
- `deleted/` - source records with a real `deletedAt` timestamp.

Each article folder contains:

- `README.md` - article card and navigation.
- `metadata.yaml` - structured source metadata.
- `content.en.md` and/or `content.ru.md` - clean Markdown article bodies.
- `images/<image-slug>/original.*` - locally archived image files.
- `images/<image-slug>/metadata.yaml` - structured image metadata: source URL, source path, caption, alt text, dimensions, checksum, and occurrences.

Only English and Russian content is migrated. Placeholder records and records without meaningful content are skipped.

## Image Assets

Images are stored inside the article that uses them. Markdown article bodies should reference local image files, for example:

```markdown
![Alt text](images/example-image/original.jpeg)
```

Every image folder follows this shape:

```text
images/
└── example-image/
    ├── original.jpeg
    └── metadata.yaml
```

If the source article references a relative image path but the binary is not present in the JSON export and cannot be fetched from the available source, the image folder contains only `metadata.yaml` with `status: missing-source` and `local_file: null`.

## Migrated Articles

| Status | Article | Languages |
| --- | --- | --- |
| active | [How I found my way home or events that change us forever—part eight](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-eight/) | `en`, `ru` |
| active | [Know Your “Caste”](active/know-your-caste/) | `ru` |
| active | ['Psychokinesis', 'Psionics' are myths and charlatan fabrications?](active/psychokinesis-psionics-are-myths-and-charlatan-fabrications/) | `en`, `ru` |
| active | [Why would an eagle need binoculars if it won't even look at a hummingbird, or how official science has approached…](active/why-would-an-eagle-need-binoculars-if-it-wont-even-look-at-a-hummingbird/) | `en`, `ru` |
| active | [Few realize that all citizens of the USSR are well aware of a real spell, it always sounded from the blue screens of televisions.](active/secret-spell-known-to-all-ussr-citizens-from-tv-screens/) | `en`, `ru` |
| active | [How to become a successful person or what am I doing wrong](active/how-to-become-a-successful-person-or-what-am-i-doing-wrong/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part ten](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-ten/) | `en`, `ru` |
| active | [“For the chosen ones” or does “Magic” really exist — part two](active/for-the-chosen-ones-or-does-magic-really-exist-part-two/) | `ru` |
| active | [Philosophy and the secret meaning - 'Donation'](active/philosophy-and-the-secret-meaning-donation/) | `ru` |
| active | [What is 'Cocoon'— a fragment of the course—'The Art of Dreaming'—'The First Gate' (second lecture, second cycle—part one)—'The Concept of “Cocoon” in “Magic”'](active/what-is-cocoon-the-art-of-dreaming-first-gate/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part three](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-three/) | `en`, `ru` |
| active | [Liberate Yourself](active/liberate-yourself/) | `en`, `ru` |
| active | [When everything fell into place](active/when-everything-fell-into-place/) | `ru` |
| active | [How I found my way home or events that change us forever—part seven](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-seven/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part five](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-five/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part four](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-four/) | `ru` |
| active | [How I found my way home or events that change us forever—part six](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-six/) | `en`, `ru` |
| active | [“I See You” is an ancient greeting among one of the African peoples, namely the Zulus.](active/i-see-you-is-an-ancient-greeting-among-one-of-the-african-peoples-namely-the-zulus/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part two](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-two/) | `en`, `ru` |
| active | [Magical technologies—part one](active/magical-technologies-part-one/) | `ru` |
| active | [Точка Сборки — фрагмент курса 'Искусство Сновидений' — 'Первые врата' (вторая лекция второго цикла — часть вторая) — 'Место, где собирается восприятие'](active/tochka-sborki-fragment-kursa-iskusstvo-snovideniy-pervye-vrata-vtoraya-lektsiya-vtorogo-tsikla-chast-vtoraya-m/) | `ru` |
| active | [The seductive mummy, or there would be no happiness, if not for happiness helped](active/the-seductive-mummy-or-there-would-be-no-happiness-if-not-for-happiness-helped/) | `en`, `ru` |
| active | [Motivation and value scale or the continuation of the story with "Castes"](active/motivation-and-value-scale-or-the-continuation-of-the-story-with-castes/) | `ru` |
| active | [Why am I so complicated](active/why-am-i-so-complicated/) | `en`, `ru` |
| active | [Eleven or all twelve dimensions of your consciousness—fragment of the course 'The Art of Lucid Dreaming—The First Gate'](active/eleven-or-all-twelve-dimensions-of-your-consciousness-fragment-of-the-course-the-art-of-lucid-dreaming-the-fir/) | `en`, `ru` |
| active | [Artifacts | Amulets—manufacturing and usage technologies—course fragment](active/artifacts-amulets-manufacturing-and-usage-technologies-course-fragment/) | `ru` |
| active | [The power of attraction or the 6th systemic channel of 'The Genius of Planet Earth' and the layout in the 'Tarot System' reflecting its work](active/the-power-of-attraction-or-the-6th-systemic-channel-of-the-genius-of-planet-earth-and-the-layout-in-the-tarot-/) | `en`, `ru` |
| active | [What Covid-19 taught me or how Magic and creating courses helped me survive at the height of the pandemic](active/what-covid-19-taught-me-or-how-magic-and-creating-courses-helped-me-survive-at-the-height-of-the-pandemic/) | `en`, `ru` |
| active | [Hard in learning, easy in space](active/hard-in-learning-easy-in-space/) | `ru` |
| active | [The Society of 'Magi'—a fragment of the 'Artifacts' course](active/the-society-of-magi-a-fragment-of-the-artifacts-course/) | `en`, `ru` |
| active | [How to Call the “Other Side”, or About the Phenomenon of Electronic Voice](active/how-to-call-the-other-side-or-about-the-phenomenon-of-electronic-voice/) | `en`, `ru` |
| active | [You Have the Right](active/you-have-the-right/) | `ru` |
| active | [Does Magic Exist](active/does-magic-exist/) | `en`, `ru` |
| active | [“For the Chosen Ones” or does “Magic” really exist — Part One](active/for-the-chosen-ones-or-does-magic-really-exist-part-one/) | `ru` |
| active | [How I found my way home or events that change us forever—part one](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-one/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part ten](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-ten-2/) | `en`, `ru` |
| active | [Totem or “Magical Animal of Power”](active/totem-or-magical-animal-of-power/) | `en`, `ru` |
| active | [“Consciousness access to the subconscious and direct control of the body”—“Autonomous nervous system”— course fragment—“The Art of Dreaming”—“The First Gate”](active/consciousness-access-to-the-subconscious-and-direct-control-of-the-body-autonomous-nervous-system-course-fragm/) | `en`, `ru` |
| active | [“What Are Dreams”—a fragment of the course—“The Art of Dreaming”—“First Gates” (first lecture, first cycle—part one)—“Biological Communication Systems”](active/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/) | `ru` |
| active | [Adrenochrome, or how to become a superhuman—fragment of the course "The Art of Dreaming—The First Gate"](active/adrenochrome-or-how-to-become-a-superhuman-fragment-of-the-course-the-art-of-dreaming-the-first-gate/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—Part ten Part II](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-ten-part-ii/) | `en`, `ru` |
| active | [How I found my way home or events that change us forever—part nine](active/how-i-found-my-way-home-or-events-that-change-us-forever-part-nine/) | `en`, `ru` |
| active | [Market of Magical forms, objects, and technologies.](active/market-of-magical-forms-objects-and-technologies/) | `en`, `ru` |
| active | [The Path to the Spirit or the Warrior's Way](active/the-path-to-the-spirit-or-the-warrior-s-way/) | `en`, `ru` |
| active | [Electronics and Microelectronics](active/electronics-and-microelectronics/) | `ru` |
| active | [Bits and Bytes Demystified: Understanding How Digital Information Forms](active/bits-and-bytes-demystified-understanding-how-digital-information-forms/) | `ru` |
| active | [Communication Protocols: The Language of Electronic Devices](active/communication-protocols-the-language-of-electronic-devices/) | `ru` |
| active | [Understanding the I²C Bus: Principles, Wiring, and Communication Basics](active/understanding-the-i-c-bus-principles-wiring-and-communication-basics/) | `ru` |
| active | [RS Latch Explained: How the Simplest Memory Element Works](active/rs-latch-explained-how-the-simplest-memory-element-works/) | `ru` |
| active | [Profiling Autopilot Systems on QNX with Intel SEAPI: QNX – Remarkable Present or Brilliant Future?](active/profiling-autopilot-systems-on-qnx-with-intel-seapi-qnx-remarkable-present-or-brilliant-future/) | `en`, `ru` |
| active | [Crystals and Their Possible Interaction with the So-Called Human Energy Centers (Chakras): An Attempt at Scientific Justification and Perspectives](active/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/) | `en`, `ru` |
| active | [How to Integrate Google ADK with a Custom Interface: A Step-by-Step Guide with Examples](active/how-to-integrate-google-adk-with-a-custom-interface-a-step-by-step-guide-with-examples/) | `en`, `ru` |
| active | [Docling in Working with Texts, Languages, and Knowledge](active/docling-in-working-with-texts-languages-and-knowledge/) | `en`, `ru` |
| active | [My Personal Exam: How I Built an MVP LLM Agent on Google ADK](active/my-personal-exam-how-i-built-an-mvp-llm-agent-on-google-adk/) | `en`, `ru` |
| active | [Building a Resume Matcher with tRPC, NLP, and Vertex AI](active/building-a-resume-matcher-with-trpc-nlp-and-vertex-ai/) | `en`, `ru` |
| active | [Google ADK and “Startup Technical Guide: AI Agents”: how Google is redefining the way AI agents are built](active/google-adk-and-startup-technical-guide-ai-agents/) | `en`, `ru` |
| active | [Building an App Store Review Analysis Pipeline with Python NLP & Data Visualization](active/building-an-app-store-review-analysis-pipeline-with-python-nlp-and-data-visualization/) | `en`, `ru` |
| active | [Biologically harmonized neurointerfaces: from invasive electrodes to autologous organoids](active/biologically-harmonized-neurointerfaces-from-invasive-electrodes-to-autologous-organoids/) | `en`, `ru` |
| active | [Voice AI systems based on Jambonz: from telephony to human-machine dialogue](active/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/) | `en`, `ru` |
| active | [Построение инфраструктуры AI-агентов: три пути от хаоса к масштабируемым системам](active/postroenie-infrastruktury-ai-agentov-tri-puti-ot-haosa-k-masshtabiruemym-sistemam/) | `ru` |
| active | [TRON - Япония, 1980‑е: рождение ОС, опередившей своё время](active/tron-yaponiya-1980-e-rozhdenie-os-operedivshey-svoe-vremya/) | `ru` |
| active | [The Relationship Between Crystalline Structures and Biological Systems: The Ovsyannikova–Banchenko Hypothesis. Part I](active/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p/) | `en`, `ru` |
| active | [The Relationship Between Crystalline Structures and Biological Systems: The Ovsyannikova–Banchenko Hypothesis. Part II](active/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/) | `en`, `ru` |
| active | [Time as Medicine: Prospective ASRP Research in Biomedicine](active/time-as-medicine-prospective-asrp-research-in-biomedicine/) | `en`, `ru` |
| active | [How to Run LLMs Locally with LM Studio: Complete Guide 2026](active/how-to-run-llms-locally-with-lm-studio-complete-guide-2026/) | `en` |
| active | [Как запускать LLM локально с LM Studio: Полное руководство 2026](active/kak-zapuskat-llm-lokalno-s-lm-studio-polnoe-rukovodstvo-2026/) | `en`, `ru` |
| inactive | [The Great Pyramid of Giza](inactive/the-great-pyramid-of-giza/) | `en`, `ru` |
| inactive | [How I found my way home or events that change us forever—part eleven II](inactive/how-i-found-my-way-home-or-events-that-change-us-forever-part-eleven-ii/) | `en`, `ru` |
| inactive | [Career layout system (article under revision)](inactive/career-layout-system-article-under-revision/) | `ru` |
| inactive | [Lucid Dreaming — The Question's History or Dreams as an Art](inactive/lucid-dreaming-the-question-s-history-or-dreams-as-an-art/) | `en`, `ru` |
| inactive | [The cost issue or the question of price](inactive/the-cost-issue-or-the-question-of-price/) | `en`, `ru` |
| inactive | [RTOS - ОС БВК (Операционная Система Бортового Вычислительного Комплекса) (БИСЕР-4) и ДРАКОН (Дружественный Русский Алгоритмический язык, Который Обеспечивает Наглядность): связка котороя за всю историю человечества имело чило ошибок раное 0.](inactive/rtos-os-bvk-operatsionnaya-sistema-bortovogo-vychislitelnogo-kompleksa-biser-4-i-drakon-druzhestvennyy-russkiy/) | `ru` |
| inactive | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami/) | `en` |
| inactive | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-2/) | `en` |
| inactive | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-3/) | `en` |
| inactive | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-4/) | `en` |
| inactive | [Локальные LLM и OpenRouter: Единый API для работы с моделями](inactive/lokalnye-llm-i-openrouter-edinyy-api-dlya-raboty-s-modelyami-5/) | `ru` |
| inactive | [ИИ-агент помощник в написании статей: как я построил систему на Cursor + Obsidian](inactive/ii-agent-pomoschnik-v-napisanii-statey-kak-ya-postroil-sistemu-na-cursor-obsidian/) | `ru` |
| inactive | [Cursor CLI и как меняется разработка с появлением ИИ](inactive/cursor-cli-i-kak-menyaetsya-razrabotka-s-poyavleniem-ii/) | `en` |
| inactive | [Cursor CLI и как меняется разработка с появлением ИИ](inactive/cursor-cli-i-kak-menyaetsya-razrabotka-s-poyavleniem-ii-2/) | `en`, `ru` |
| inactive | [Obsidian для управления знаниями: как организовать персональную базу знаний](inactive/obsidian-dlya-upravleniya-znaniyami-kak-organizovat-personalnuyu-bazu-znaniy/) | `ru` |
| inactive | [IT-AI-org: Фреймворк для оркестрации мульти-агентной разработки](inactive/it-ai-org-freymvork-dlya-orkestratsii-multi-agentnoy-razrabotki/) | `en` |
| inactive | [ИИ агент для создания отчетов в PDF: автоматизация генерации красивых документов](inactive/ii-agent-dlya-sozdaniya-otchetov-v-pdf-avtomatizatsiya-generatsii-krasivyh-dokumentov/) | `en` |
| inactive | [Алгоритм автоматической обработки заказов и загрузки в Business Central](inactive/algoritm-avtomaticheskoy-obrabotki-zakazov-i-zagruzki-v-business-central/) | `en` |
| inactive | [ИИ-агент помощник в написании статей: как я построил систему на Cursor + Obsidian](inactive/ai-agent-assistant-in-writing-articles-cursor-obsidian/) | `en`, `ru` |
