<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. -->
# Хаб документов Arcanum12th

<!-- asrp.memory:passport -->
> **Passport / Паспорт:** `arcanum12th-documents` · status `active` · classification `INTERNAL` · mounted in [asrp.memory](https://github.com/AdvancedScientificResearchProjects/asrp.memory) at `sources/knowledge/arcanum12th-documents` · machine-readable: [`metadata.yaml`](./metadata.yaml)

[English](README.md) | Русский

Бесплатные публичные тексты **школы Arcanum12th (12thArcanum)** в виде обычного Markdown: лекции и фрагменты
курсов, эссе о Магии и кастах, серия воспоминаний «Как я нашёл дорогу домой», а также более поздние инженерные и
исследовательские статьи авторов ASRP. У каждого текста своя папка; текст хранится на том языке или языках, на
которых он был опубликован. Рядом с текстами **уголок знаний** записывает, что говорит каждый текст (с цитатами по
строкам), и на что это опирается.

<picture><source media="(max-width: 600px)" srcset="guide/figures/phone/shelf-mobile.ru.svg"><img src="guide/figures/shelf.ru.svg" alt="Полка: каждый текст хаба как корешок книги на своей тематической полке. Высота корешка — число слов; левая половина — русский текст, правая — английский, пунктирный контур значит, что текста на этом языке нет."></picture>

<details><summary>Описание рисунка</summary>

Каждый текст хаба нарисован как корешок книги на своей тематической полке. Высота корешка — число слов в более длинной языковой версии. Левая половина корешка — русский текст, правая — английский; закрашенная половина значит, что текст на этом языке есть, пунктирный контур — что его нет.

</details>

## С чего начать

| Вам нужно | Откройте |
|---|---|
| прочитать текст на нужную тему на своём языке | [Полки](guide/SHELVES.ru.md): страница на каждую тему, серии по порядку частей |
| увидеть все тексты и когда они вышли | [Тексты по годам](guide/CATALOG.ru.md) |
| понять, что утверждают тексты и на что это опирается | [Уголок знаний в цифрах](guide/KNOWLEDGE.ru.md), затем [виды уголка знаний](knowledge/views/README.ru.md) |
| открыть исходный каталог и страницы тем | [Индекс документов](documents/README.md) и [индекс тем](topics/README.md), в прежнем виде |
| узнать, как сделаны рисунки | [Рисунки](guide/FIGURES.ru.md); весь путеводитель: [guide/](guide/README.ru.md) |
| что-то изменить в репозитории | [CONTRIBUTING.ru.md](CONTRIBUTING.ru.md), а агентам — [AGENTS.md](AGENTS.md) |

## Коротко в цифрах

Основной язык этих текстов — русский: у многих нет английской версии. Каждое число здесь посчитано по файлам
скриптом [`tools/showcase/showcase_facts.py`](tools/showcase/showcase_facts.py); страница ниже сохраняет числа,
набранные вручную, когда она писалась.

| Что | Сколько |
|---|---:|
| Тексты | 68 |
| На русском и английском / только на русском / только на английском | 46 / 21 / 1 |
| Полки путеводителя | 8 |
| Годы первой публикации | 2020–2026; без даты: 14 |
| Слов во всех текстах (более длинная версия каждого) | 243 056 |
| Записи об изображениях / файлы в хабе / утеряно в источнике | 874 / 220 / 654 |
| Уголок знаний: находки / основные / источники | 2 513 / 618 / 799 |
| Утверждения о корпусе в целом: stated / open | 20 / 28 |

## Два слоя во времени

Даты в выгрузке сайта делят полку надвое: сначала идут учебные тексты школы и воспоминания, позже — инженерные и
исследовательские статьи, а у части текстов даты нет вовсе. Подписи под рисунком посчитаны по тем же датам.

<picture><source media="(max-width: 600px)" srcset="guide/figures/phone/timeline-mobile.ru.svg"><img src="guide/figures/timeline.ru.svg" alt="Когда тексты были опубликованы: один квадрат на текст в году первой публикации, цвет — полка, отдельный столбец для текстов без даты."></picture>

<details><summary>Описание рисунка</summary>

Один квадрат на текст в году, когда сайт школы впервые его опубликовал (с 2020 по 2026), и столбец текстов без даты. Цвет — полка; в легенде у каждой полки её число.

</details>

## На что опираются тексты

Это учения, мнения, воспоминания, фрагменты курсов и практические руководства, а не исследования. Уголок знаний в
[`knowledge/`](knowledge/README.md) читает каждый текст и даёт два отдельных ответа: верна ли запись (`proven`
значит только, что текст действительно это говорит) и насколько сильно утверждение (уровни `E0`–`E4`; учение или
мнение остаётся `E0`, как бы оно ни было сформулировано). Подробнее: [guide/KNOWLEDGE.ru.md](guide/KNOWLEDGE.ru.md).

<picture><source media="(max-width: 600px)" srcset="guide/figures/phone/evidence-mobile.ru.svg"><img src="guide/figures/evidence.ru.svg" alt="На что опираются тексты: основные находки по уровню доказательности и полкам, и утверждения о корпусе в целом — заявлены или открыты."></picture>

<details><summary>Описание рисунка</summary>

Уровни доказательности E0–E4 у 618 основных находок по полкам. Шкала у всех полос одна; пустые уровни подписаны нулём. Ниже — 48 утверждение о корпусе в целом: заявлено или открыто.

</details>

## Страница хаба в прежнем виде

Ниже — страница хаба в том виде, в каком она была до этого слоя (базовый тег `pre-showcase-2026-12`), перенесённая целиком;
заголовки стоят на уровень ниже, а неверные строки исправлены: формулировки о патентах (это патентные заявки, поданные
изобретателями как физическими лицами), контактный блок (правообладатель — Advanced Scientific Research Projects LLC,
Флорида), приватный репозиторий, указанный как публичный, и пустая строка об инвестициях. Каждое исправление и его
причина — в [`tools/showcase/waivers.json`](tools/showcase/waivers.json); оригинал байт в байт лежит в архиве
[`archive/README_2026-12-13_pre-showcase.md`](archive/README_2026-12-13_pre-showcase.md). Она двуязычная, как и была написана. Числа в ней набраны вручную в то время; посчитанные числа —
выше.

### ARCANUM12TH DOCUMENTS HUB

### ХАБ ДОКУМЕНТОВ ARCANUM12TH

**Markdown knowledge hub for the active free public materials of the Arcanum12th (12thArcanum) school and related ASRP publications**
**Markdown-хаб публичных бесплатных материалов школы Arcanum12th (12thArcanum) и смежных публикаций ASRP**

---

<div align="center">

| Repository / Репозиторий | Status / Статус |
|---------------------------|-----------------|
| `arcanum12th-documents` | ACTIVE / АКТИВЕН |

**Organization / Организация:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%2FRU-brightgreen)]()
[![Mode](https://img.shields.io/badge/Mode-Hub-informational)]()
[![Status](https://img.shields.io/badge/Status-Active-success)]()

**Part of Advanced Scientific Research Projects (ASRP) Ecosystem**
**Часть Экосистемы Advanced Scientific Research Projects (ASRP)**

</div>

---

<div align="center">

[![💛 Support our work / Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **EN:** **If this work is valuable to you — support us.** 7 patron tiers from Principal Philanthropist to Individual Contributor.
> **RU:** **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Support / Поддержать:** <https://asrp.tech/en/patrons>

</div>

---

### QUICK NAVIGATION / БЫСТРАЯ НАВИГАЦИЯ

| Section / Раздел | Description / Описание | Status / Статус |
|---|---|---|
| [Overview / Обзор](#overview--обзор) | What this hub is and how to read it / Что это за хаб и как его читать | Active / Активен |
| [Documents Index / Индекс документов](documents/README.md) | Complete active article catalog (65 articles) / Полный каталог активных статей (65 статей) | Active / Активен |
| [Topic Index / Индекс тем](topics/README.md) | 7 thematic entry points across all documents / 7 тематических точек входа по всем документам | Active / Активен |
| [Hub Snapshot / Срез хаба](#hub-snapshot--срез-хаба) | Article, language and image counts / Счётчики статей, языков и изображений | Active / Активен |
| [Structure / Структура](#structure--структура) | Repository layout / Структура репозитория | Active / Активен |
| [Security / Безопасность](#security--безопасность) | Data classification tiers / Уровни классификации данных | Active / Активен |
| [ASRP Ecosystem / Экосистема ASRP](#asrp-ecosystem--экосистема-asrp) | Related repos + patent applications of the inventors / Сопутствующие репозитории + патентные заявки изобретателей | Active / Активен |
| [Contact / Контакты](#contact--контакты) | Organization contact block / Контактный блок организации | Active / Активен |

---

### OVERVIEW / ОБЗОР

#### ENGLISH

This repository is a **Markdown knowledge hub** for the active, free, public materials of the **Arcanum12th (12thArcanum) school** and related ASRP publications. It is built for **search, reading, citation, and future indexing**.

Every article lives in its own folder with a short README card, structured YAML metadata, clean Markdown content (`content.<lang>.md`), and per-image metadata. The hub keeps **active public source records only** — placeholder, test, inactive, and deleted records were skipped during migration.

The hub is **navigation-first**: the [Documents Index](documents/README.md) and the [Topic Index](topics/README.md) are the central entry points. Article bodies are preserved for `en` and `ru` source content; per-article bodies are otherwise kept as-is.

#### РУССКИЙ

Этот репозиторий — **Markdown-хаб публичных бесплатных материалов** школы **Arcanum12th (12thArcanum)** и смежных публикаций ASRP. Он создан для **поиска, чтения, цитирования и будущей индексации**.

Каждая статья лежит в собственной папке с краткой карточкой README, структурированными YAML-метаданными, чистым Markdown-контентом (`content.<lang>.md`) и попиксельными метаданными изображений. Хаб хранит **только активные публичные исходные записи** — записи-заглушки, тестовые, неактивные и удалённые были пропущены при миграции.

Хаб **построен вокруг навигации**: [Индекс документов](documents/README.md) и [Индекс тем](topics/README.md) — центральные точки входа. Тела статей сохранены для исходного контента на `en` и `ru`; тела отдельных статей в остальном оставлены без изменений.

---

### DOCUMENTS INDEX / ИНДЕКС ДОКУМЕНТОВ

> **EN:** The complete active article catalog — the primary navigation surface — lives in [`documents/README.md`](documents/README.md). Each row links to an article's own folder (card, metadata, content, images).
>
> **RU:** Полный каталог активных статей — основная навигационная поверхность — находится в [`documents/README.md`](documents/README.md). Каждая строка ведёт в папку статьи (карточка, метаданные, контент, изображения).

| Entry / Вход | Scope / Охват |
|---|---|
| [**Documents Index / Индекс документов**](documents/README.md) | All 65 active articles with languages, type, image counts and topic / Все 65 активных статей с языками, типом, числом изображений и темой |
| [**Topic Index / Индекс тем**](topics/README.md) | 7 curated thematic entry points / 7 курируемых тематических точек входа |

#### Topic entry points / Тематические точки входа

| Topic / Тема | Articles / Статей |
|---|---:|
| [AI & Software Engineering / ИИ и программная инженерия](topics/ai-and-software.md) | 21 |
| [Electronics & Operating Systems / Электроника и ОС](topics/electronics-and-systems.md) | 5 |
| [ASRP Research & Biomedicine / Исследования ASRP и биомедицина](topics/asrp-research.md) | 4 |
| [Dreaming & Consciousness / Сновидения и сознание](topics/dreaming-and-consciousness.md) | 4 |
| [Magic, Artifacts & Esoteric Systems / Магия, артефакты и эзотерические системы](topics/magic-and-artifacts.md) | 15 |
| [Memoir & Reflections / Мемуары и размышления](topics/memoir-and-reflections.md) | 15 |
| [Reference & Miscellaneous / Справочники и разное](topics/reference-and-misc.md) | 3 |

#### Search examples / Примеры поиска

```bash
rg "neurointerface" documents/ topics/
```

```bash
rg --files documents/ -g "content.en.md"
```

```bash
rg "source_document_id|published_at|languages" documents/ -g "metadata.yaml"
```

---

### HUB SNAPSHOT / СРЕЗ ХАБА

| Metric / Метрика | Count / Количество |
|---|---:|
| Active articles / Активных статей | 67 |
| Articles with English and Russian / Статей на EN и RU | 46 |
| Russian-only articles / Статей только на RU | 20 |
| English-only articles / Статей только на EN | 1 |
| Image metadata records / Записей метаданных изображений | 871 |
| Local image binaries / Локальных бинарников изображений | 217 |
| Missing-source image placeholders / Заглушек без исходника | 654 |

---

### STRUCTURE / СТРУКТУРА

```text
.
├── README.md                 # This hub overview / Этот обзор хаба
├── metadata.yaml             # Machine-readable point of truth / Машиночитаемый источник истины
├── .gitignore                # editor/OS noise only / только шум редактора/ОС
├── documents/
│   ├── README.md             # Active article catalog / Каталог активных статей
│   └── <article-slug>/       # card + metadata + content + images / карточка + метаданные + контент + изображения
└── topics/
    ├── README.md             # Topic index / Индекс тем
    └── *.md                  # Per-topic entry pages / Страницы тем
```

> **EN:** Per-article folders contain `README.md` (card), `metadata.yaml`, `content.en.md` and/or `content.ru.md`, and an `images/` tree. Article bodies are kept as-is.
>
> **RU:** В папках статей лежат `README.md` (карточка), `metadata.yaml`, `content.en.md` и/или `content.ru.md`, и дерево `images/`. Тела статей оставлены без изменений.

---

### SECURITY / БЕЗОПАСНОСТЬ

| Level / Уровень | Access / Доступ | Label / Метка |
|---|---|---|
| **PUBLIC / ПУБЛИЧНЫЙ** | Open / Открытый | 🟢 GREEN |
| **RESEARCH / ИССЛЕДОВАТЕЛЬСКИЙ** | Team Only / Только команда | 🟡 YELLOW |
| **RESTRICTED / ОГРАНИЧЕННЫЙ** | Core Team / Основная команда | 🔴 RED |
| **INTERNAL / ВНУТРЕННИЙ** | Director Only / Только руководитель | ⚫ BLACK |

> **EN:** This hub publishes **PUBLIC** material only — active free public articles from the Arcanum12th school. The raw internal CMS export is kept outside this repository entirely (not even a pointer folder is present). No student personal data (contacts, biodata, EEG/genetic/medical records) is published.
>
> **RU:** В этом хабе публикуется **только ПУБЛИЧНЫЙ** материал — активные бесплатные статьи школы Arcanum12th. Сырой экспорт внутренней CMS хранится полностью вне этого репозитория (даже папки-указателя нет). Персональные данные студентов (контакты, биоданные, ЭЭГ/генетические/медицинские записи) не публикуются.

---

### ASRP ECOSYSTEM / ЭКОСИСТЕМА ASRP

#### Related public repositories / Сопутствующие публичные репозитории

| Repository / Репозиторий | Role / Роль |
|---|---|
| [`AdvancedScientificResearchProjects`](https://github.com/AdvancedScientificResearchProjects) | ASRP organization root / Корневая организация ASRP |
| [`ASRP_Research_Hub`](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub) | Public hub of ASRP study protocols and their status / Публичный хаб протоколов исследований ASRP и их статуса |
| [`Hyperbolic_Field_Agricultural_Study`](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) | Public research study (precedent) / Публичное исследование (прецедент) |
| [`OmniVoice-Studio`](https://github.com/AdvancedScientificResearchProjects/OmniVoice-Studio) | Public open-source voice tooling / Публичный open-source голосовой инструментарий |

> **EN:** The broader ASRP ecosystem additionally includes many **private** internal repositories (school platform, courses, research hubs, `asrp.memory` verify-lab). Those are not linked here as they are not part of the public surface.
>
> **RU:** Более широкая экосистема ASRP дополнительно включает множество **приватных** внутренних репозиториев (платформа школы, курсы, исследовательские хабы, верификационная лаборатория `asrp.memory`). Они здесь не указаны, так как не входят в публичную поверхность.

#### Patent applications of the inventors / Патентные заявки изобретателей

> **EN:** This documents hub is **not directly grounded by a specific patent filing** — it is a knowledge/catalog repository for the school's published materials. The patent applications below are listed for context only: they were filed by the inventors as individuals, not by an ASRP company. No patent number is invented for this hub.
>
> **RU:** Этот хаб документов **не опирается напрямую на конкретную патентную заявку** — это репозиторий знаний/каталог опубликованных материалов школы. Патентные заявки ниже приведены только для контекста: их подали изобретатели как физические лица, а не компания ASRP. Никакой номер патента для этого хаба не выдумывается.

| Application / Заявка | Repository / Репозиторий |
|---|---|
| FBHFS KZ 2025/1095.1 (application / заявка) | [`denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent) |
| ASRP.art KZ 2025/0592.1 (application / заявка); PCT/KZ2026/000010 withdrawn 2026-05-12 / PCT-заявка отозвана 2026-05-12 | [`denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent`](https://github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent) |
| ASRP.drift KZ 2026/0347.1 (application / заявка); status after the 2026-08-18 deadline not confirmed / статус после срока 2026-08-18 не подтверждён | [`denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent`](https://github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent) |
| GFS KZ 2025/1096.1 (application / заявка) | [`denisbanchenko/Kazpatent_Global_Forecasting_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent) |
| Biophotonic KZ 2025/1097.1 (application / заявка) | [`denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent) |
| Inspira-X KZ 2025/0914.1 (application / заявка) | [`denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent`](https://github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent) |
| Body Food System: no patent application documented (US copyright TXu002116250) / патентная заявка не задокументирована (авторское право США TXu002116250) | [`denisbanchenko/Kazpatent_Body_Food_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent) |

> **EN:** All numbered items are patent applications, not granted patents; no grant is documented. Their status is not confirmed after mid-2026. A patent application is not evidence that the described effect is real.
> **RU:** Все позиции с номерами — патентные заявки, а не выданные патенты; выдача не задокументирована. Их статус после середины 2026 г. не подтверждён. Патентная заявка не доказывает, что описанный эффект существует.

---

### CONTACT / КОНТАКТЫ

| Field / Поле | Value / Значение |
|---|---|
| **Organization / Организация** | Advanced Scientific Research Projects LLC (Florida, USA / Флорида, США; Sunbiz L17000209665; [ROR 03v7hjb52](https://ror.org/03v7hjb52)) |
| **Country / Страна** | United States (Florida) / США (Флорида) |
| **Patent correspondence only / Только переписка по патентным заявкам** | ТОО «Перспективные Научно-Исследовательские Разработки», Republic of Kazakhstan / Республика Казахстан: the address for the patent applications, not the rights holder / адрес для патентных заявок, а не правообладатель |
| **Website / Сайт** | [`asrp.tech`](https://asrp.tech) |
| **Email / Почта** | [`info@asrp.tech`](mailto:info@asrp.tech) |

> **EN:** Public source references for the school materials: [Arcanum12th](https://arcanum12th.education/), [Arcanum12th free materials](https://arcanum12th.education/en/documents), [About Arcanum12th](https://arcanum12th.education/en/about), [ASRP.media](https://asrp.media/).
>
> **RU:** Публичные источники материалов школы: [Arcanum12th](https://arcanum12th.education/), [бесплатные материалы Arcanum12th](https://arcanum12th.education/en/documents), [о Arcanum12th](https://arcanum12th.education/en/about), [ASRP.media](https://asrp.media/).

---

**Last Updated / Последнее обновление:** July 2026
**Status / Статус:** The hub is active and publishes only public Arcanum12th school materials, with the raw internal export excluded.

---

### NAVIGATION INDEX / НАВИГАЦИОННЫЙ ИНДЕКС

- [Overview / Обзор](#overview--обзор)
- [Documents Index / Индекс документов](documents/README.md)
- [Topic Index / Индекс тем](topics/README.md)
- [Hub Snapshot / Срез хаба](#hub-snapshot--срез-хаба)
- [Structure / Структура](#structure--структура)
- [Security / Безопасность](#security--безопасность)
- [ASRP Ecosystem / Экосистема ASRP](#asrp-ecosystem--экосистема-asrp)
- [Contact / Контакты](#contact--контакты)
