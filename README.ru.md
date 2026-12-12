# Хаб документов Arcanum12th

<!-- asrp.memory:passport -->
> **Passport / Паспорт:** `arcanum12th-documents` · status `active` · classification `INTERNAL` · mounted in [asrp.memory](https://github.com/AdvancedScientificResearchProjects/asrp.memory) at `sources/knowledge/arcanum12th-documents` · machine-readable: [`metadata.yaml`](./metadata.yaml)

[English](README.md) | Русский

Бесплатные публичные тексты **школы Arcanum12th (12thArcanum)** в виде обычного Markdown: лекции и фрагменты
курсов, эссе о Магии и кастах, серия воспоминаний «Как я нашёл дорогу домой», а также более поздние инженерные и
исследовательские статьи авторов ASRP. У каждого текста своя папка; текст хранится на том языке или языках, на
которых он был опубликован. Рядом с текстами **уголок знаний** записывает, что говорит каждый текст (с цитатами по
строкам), и на что это опирается.

![Полка: каждый текст хаба как корешок книги на своей тематической полке. Высота корешка — число слов; левая половина — русский текст, правая — английский, контур значит, что текста на этом языке нет.](docs/visuals/shelf.ru.svg)

## С чего начать

| Вам нужно | Откройте |
|---|---|
| прочитать текст на нужную тему на своём языке | [Полки](topics/README.ru.md): страница на каждую тему, серии по порядку частей |
| увидеть все тексты и когда они вышли | [Тексты по годам](documents/README.ru.md) |
| понять, что утверждают тексты и на что это опирается | [На что опираются тексты](#на-что-опираются-тексты), затем [виды уголка знаний](knowledge/views/README.ru.md) |
| что-то изменить в репозитории | [CONTRIBUTING.md](CONTRIBUTING.md), а агентам — [AGENTS.md](AGENTS.md) |

## Коротко в цифрах

Основной язык этих текстов — русский: у многих нет английской версии. Каждое число здесь посчитано по файлам
скриптом [`tools/build_hub.py`](tools/build_hub.py).

<!-- build_hub:glance -->
<!-- tools/build_hub.py: do not edit inside -->
| Что | Сколько |
|---|---:|
| Тексты | 68 ([по годам](documents/README.ru.md)) |
| Полки | 7 ([полки](topics/README.ru.md)) |
| На русском и английском / только на русском / только на английском | 47 / 20 / 1 |
| Годы первой публикации | 2020–2026; без даты: 14 |
| Слов во всех текстах (более длинная версия каждого) | 243 067 |
| Записи об изображениях / файлы в хабе / утеряно в источнике | 874 / 220 / 654 |
| Уголок знаний: находки / основные / источники | 2 504 / 618 / 799 |
| Утверждения о корпусе в целом: stated / open | 22 / 29 |
<!-- /build_hub:glance -->

## Полки

<!-- build_hub:shelves -->
<!-- tools/build_hub.py: do not edit inside -->
- **[ИИ и программная инженерия](topics/ai-and-software.ru.md)** · 13 текстов. ИИ-агенты, локальные языковые модели, инструменты разработчика, NLP-конвейеры и голосовые системы в телефонии. Серии: «Production Telephony Systems».
- **[Электроника и операционные системы](topics/electronics-and-systems.ru.md)** · 7 текстов. Основы электроники, шины и протоколы, элементы памяти, операционные и встроенные системы.
- **[Исследования ASRP и биомедицина](topics/asrp-research.ru.md)** · 5 текстов. Эссе и обзоры в научном регистре о кристаллах, биологических системах, нейроинтерфейсах и гипотезах о времени.
- **[Сновидения и сознание](topics/dreaming-and-consciousness.ru.md)** · 6 текстов. Фрагменты курса «Искусство сновидений» и близкие лекции о восприятии, точке сборки и теле. Серии: «Искусство сновидений: первые врата».
- **[Магия, артефакты и эзотерические системы](topics/magic-and-artifacts.ru.md)** · 17 текстов. Тексты о Магии, артефактах и амулетах, Таро, кастах, магических технологиях и тотеме. Серии: «Для избранных»; «Магические технологии».
- **[Воспоминания и размышления](topics/memoir-and-reflections.ru.md)** · 18 текстов. Серия «Как я нашёл дорогу домой», личные истории и эссе о собственном пути. Серии: «Как я нашёл дорогу домой».
- **[Справка и прочее](topics/reference-and-misc.ru.md)** · 2 текста. Тексты, которые не подходят ни к одной другой полке.
<!-- /build_hub:shelves -->

## Два слоя во времени

Даты из выгрузки сайта делят полку на две части: сначала идут учебные тексты школы и воспоминания, позже —
инженерные и исследовательские статьи, а у части текстов даты нет вовсе. Подписи под рисунком посчитаны по тем же
датам.

![Когда тексты были опубликованы: один квадрат на текст в году первой публикации, цвет — полка, отдельный столбец для текстов без даты.](docs/visuals/timeline.ru.svg)

## На что опираются тексты

Это учения, мнения, воспоминания, фрагменты курсов и практические руководства, а не исследования. Уголок знаний в
[`knowledge/`](knowledge/README.md) читает каждый текст и даёт два отдельных ответа:

- **Верна ли запись?** `proven` значит только, что текст действительно это говорит, и это подтвердил второй
  читатель, который запись не писал. Это никогда не значит, что утверждение истинно.
- **Насколько сильно утверждение?** Уровни от `E0` до `E4`. Учение или мнение остаётся на `E0`, как бы оно ни было
  сформулировано.

![На что опираются тексты: основные находки по уровню доказательности и полкам, и утверждения о корпусе в целом — stated или open.](docs/visuals/evidence.ru.svg)

Виды, построенные из уголка, на английском и русском — в [`knowledge/views/`](knowledge/views/README.ru.md): карта
доказательности по текстам, утверждения о корпусе в целом (открытые — с причиной, почему не прошли проверку), тезисы,
которые опираются на отклонённые записи, источники, на которые тексты опираются чаще всего, связи с исследованиями
ASRP и бриф о том, что можно честно сказать вовне. Эссе в научном регистре (кристаллы, гипотеза
Овсянниковой–Банченко, «Время как лекарство») — гипотезы по их собственным словам; виды показывают, где они говорят
сильнее, чем исследования, на которые ссылаются.

## Поиск

```bash
rg "neurointerface" documents/ topics/
```

```bash
rg --files documents/ -g "content.en.md"
```

```bash
rg "source_document_id|published_at|languages" documents/ -g "metadata.yaml"
```

## Как ведётся репозиторий

- Тексты хранятся в опубликованном виде. Правки в текстах — только битые ссылки и приватность (см.
  `git log -- documents/`).
- Страницы навигации, русские карточки, числа и рисунки создаются скриптом: `python3 tools/build_hub.py`. Виды
  уголка знаний: `python3 tools/build_knowledge_views.py`. У обоих есть `--check`; `python3 -m pytest tests`
  запускает их вместе с проверкой ссылок и рисунков. Полка каждого текста задаётся в
  [`topics/topics.yaml`](topics/topics.yaml).
- Сырой выгрузки сайта школы в репозитории нет, даже папки-указателя.

```text
.
├── README.md, README.ru.md       эта страница на английском и русском
├── AGENTS.md, CONTRIBUTING.md    как менять хаб (агентам, людям)
├── SECURITY.md                   что здесь публикуется и как сообщить о проблеме
├── metadata.yaml                 машиночитаемый паспорт; блок hub_snapshot создаётся скриптом
├── .asrp/                        связи с экосистемой ASRP и переключатель видимости видов знаний
├── documents/<папка>/            один текст: карточки, content.ru.md / content.en.md, metadata.yaml, images/
├── topics/                       полки (их задаёт topics.yaml; страницы создаются скриптом)
├── knowledge/                    уголок знаний: записи, находки, источники, утверждения; views/ создаётся скриптом
├── docs/visuals/                 рисунки, созданные скриптом (английские и русские)
├── tools/                        build_hub.py, build_knowledge_views.py
└── tests/                        проверки, что созданные файлы актуальны и все ссылки ведут куда надо
```

## Права

В `metadata.yaml` каждого текста есть `license_note`: тексты — бесплатный публичный материал, права принадлежат их
авторам или правообладателям. В репозитории нет файла лицензии, и он не даёт своей лицензии.

## Поддержка

<div align="center">

[![💛 Support our work / Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Поддержать:** <https://asrp.tech/en/patrons>
> **Инвестиционные запросы:** _в ожидании — добавляется при предоставлении_

</div>

## Экосистема ASRP

| Репозиторий | Роль |
|---|---|
| [`AdvancedScientificResearchProjects`](https://github.com/AdvancedScientificResearchProjects) | Корневая организация ASRP |
| [`asrp-portfolio-public`](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public) | Публичный инженерный портфель |
| [`Hyperbolic_Field_Agricultural_Study`](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) | Публичное исследование (прецедент) |
| [`OmniVoice-Studio`](https://github.com/AdvancedScientificResearchProjects/OmniVoice-Studio) | Публичный open-source голосовой инструментарий |

В более широкой экосистеме ASRP есть и приватные репозитории (платформа школы, курсы, исследовательские хабы,
верификационная лаборатория `asrp.memory`); здесь они не указаны. Машиночитаемые связи:
[`.asrp/project.yaml`](.asrp/project.yaml).

### Патентные заявки (только для контекста)

Этот хаб — библиотека текстов и не опирается ни на одну патентную заявку; номер для него не выдумывается. Заявки
ASRP ниже приведены для контекста. Каждую следует читать как заявку, если в её собственном репозитории не указано,
что патент выдан; ни одна из них не является патентом этого хаба или компании.

| Заявка | Репозиторий |
|---|---|
| FBHFS KZ 2025/1095.1 | [`denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent) |
| ASRP.art KZ 2025/0592.1 + PCT | [`denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent`](https://github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent) |
| ASRP.drift KZ 413554 | [`denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent`](https://github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent) |
| GFS KZ 2025/1096.1 | [`denisbanchenko/Kazpatent_Global_Forecasting_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent) |
| Biophotonic KZ 2025/1097.1 | [`denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent) |
| Inspira-X KZ 2025/0914.1 | [`denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent`](https://github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent) |
| Body Food System | [`denisbanchenko/Kazpatent_Body_Food_System_Patent`](https://github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent) |

## Контакты

| | |
|---|---|
| Организация | ТОО «Перспективные Научно-Исследовательские Разработки» |
| Страна | Республика Казахстан |
| Сайт | [`asrp.tech`](https://asrp.tech) |
| Почта | [`info@asrp.tech`](mailto:info@asrp.tech) |

Публичные источники текстов школы: [Arcanum12th](https://arcanum12th.education/),
[бесплатные материалы Arcanum12th](https://arcanum12th.education/en/documents),
[о Arcanum12th](https://arcanum12th.education/en/about), [ASRP.media](https://asrp.media/).

Статус: хаб активен и публикует только публичные материалы школы Arcanum12th; сырая внутренняя выгрузка исключена.
Безопасность и приватность: [SECURITY.md](SECURITY.md).
