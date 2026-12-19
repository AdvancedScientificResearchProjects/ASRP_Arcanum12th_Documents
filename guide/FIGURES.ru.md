<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. -->

> [Хаб](../README.ru.md) › [Путеводитель](README.ru.md) › Рисунки · [English](FIGURES.md) | Русский

# Рисунки

Рисунки (три для всего хаба и один для серии воспоминаний) рисует `tools/showcase/build_pages.py` витринными SVG-помощниками и палитрой
(`tools/showcase/showcase_svg.py`, перенесены из ASRP Agents Hierarchy) по тем же данным, что и прежние рисунки хаба.
Они в палитре семейства ASRP (`tools/showcase/theme/arcanum12th-night.json`: все цвета, шрифты и кегли темы
`asrp-dark.json` публичного ASRP Research Hub без изменений плюс четыре цвета полок; при расхождении сборка падает).
Где рисунок показывает языки, русский — небесно-голубой, английский — золотой. Рисунки — тёмные
карточки со своим фоном, поэтому одинаково читаются в светлой и тёмной теме GitHub.
Каждый рисунок проверяется SVG-инструментом иерархии (`audit_svg`: рамка, наложения, минимальный размер при 830 px,
контраст, не меньше трёх цветов); все должны давать PASS.

У каждого рисунка есть и вариант для телефона: тот же скрипт рисует его по тем же данным для узкого экрана — ширина
480 единиц, одна колонка, текст не мельче 15 единиц (12 px, когда рисунок показан шириной 390 px). На экранах до
600 px страницы показывают его через `<picture>`, а под рисунком в свёрнутом блоке дают его текстовое описание.
Варианты для телефона проходят тот же инструмент при 390 px. Что посмотреть на настоящем телефоне:
[проверка на телефоне](PHONE_CHECK.ru.md).

- **Баннер.** Файлы: `guide/figures/hero-banner.en.svg · guide/figures/hero-banner.ru.svg`; для телефона:
  `guide/figures/phone/hero-banner-mobile.en.svg · guide/figures/phone/hero-banner-mobile.ru.svg`; рисует
  `tools/showcase/showcase_hero.py` (раскладка баннера хаба, MIT, с собственной картинкой школы: колесо чтения из
  двенадцати делений, пара лучей на текст, синий — русский, золотой — английский, длина — число слов; XII — это
  число, а не символ какого-либо учения). Данные: те же, что у полки, плюс короткие названия
  полок в `guide/data/shelves.yaml`. Иконки раздела «С чего начать» в README: `guide/icons/*.svg`.
- **Полка.** Файлы: `guide/figures/shelf.en.svg · guide/figures/shelf.ru.svg`; для телефона:
  `guide/figures/phone/shelf-mobile.en.svg · guide/figures/phone/shelf-mobile.ru.svg`. Данные: слова и языки каждого
  текста (`documents/*/content.*.md`), полки (`guide/data/shelves.yaml`).
- **Когда тексты были опубликованы.** Файлы: `guide/figures/timeline.en.svg · guide/figures/timeline.ru.svg`; для
  телефона: `guide/figures/phone/timeline-mobile.en.svg · guide/figures/phone/timeline-mobile.ru.svg`. Данные:
  `published_at` и `source` в `documents/*/metadata.yaml`, полки.
- **На что опираются тексты.** Файлы: `guide/figures/evidence.en.svg · guide/figures/evidence.ru.svg`; для телефона:
  `guide/figures/phone/evidence-mobile.en.svg · guide/figures/phone/evidence-mobile.ru.svg`. Данные:
  `knowledge/findings/*.yaml` (tier, уровень доказательности, статус записи), `knowledge/claims.yaml`.
- **Серия воспоминаний.** Файлы: `guide/figures/series-memoir.en.svg · guide/figures/series-memoir.ru.svg`; для телефона:
  `guide/figures/phone/series-memoir-mobile.en.svg · guide/figures/phone/series-memoir-mobile.ru.svg`. Данные:
  `published_at` и `languages` в `documents/*/metadata.yaml`, число слов в `content.*.md`, порядок в
  `guide/data/series.yaml`. Показан на [странице серии](series/how-i-found-my-way-home.ru.md).
- **Изображения статей (сохранены без изменений).** Файлы: `documents/*/images/*`. Данные: `metadata.yaml` каждого
  изображения; уцелевшие при выгрузке файлы — `original.*`.

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/shelf-mobile.ru.svg"><img src="../guide/figures/shelf.ru.svg" alt="Полка: сколько текстов на каждой тематической полке и на каких языках (русский и английский, только русский, только английский). На широком экране — корешок на каждый текст, высота — число слов; на телефоне — одна полоса на полку."></picture>

<details><summary>Описание рисунка</summary>

Каждый текст хаба нарисован как корешок книги на своей тематической полке. Высота корешка — число слов в более длинной языковой версии (тексты короче 2 600 слов нарисованы минимальной высоты). Левая половина корешка — русский текст, правая — английский; закрашенная половина значит, что текст на этом языке есть, пунктирный контур — что его нет. На телефоне те же данные — одна полоса на полку, самые длинные сверху, с делением на тексты на двух языках, только на русском и только на английском.

</details>

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/timeline-mobile.ru.svg"><img src="../guide/figures/timeline.ru.svg" alt="Когда тексты были опубликованы: один квадрат на текст в году первой публикации, цвет — полка, отдельный столбец для текстов без даты."></picture>

<details><summary>Описание рисунка</summary>

Один квадрат на текст в году, когда сайт школы впервые его опубликовал (с 2020 по 2026), и столбец текстов без даты. Цвет — полка; в легенде у каждой полки её число.

</details>

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/evidence-mobile.ru.svg"><img src="../guide/figures/evidence.ru.svg" alt="На что опираются тексты: основные находки по уровню доказательности и полкам, и утверждения о корпусе в целом — заявлены или открыты."></picture>

<details><summary>Описание рисунка</summary>

Уровни доказательности E0–E4 у 618 основных находок по полкам. Шкала у всех полос одна; пустые уровни подписаны нулём. Ниже — 48 утверждений о корпусе в целом: заявлено или открыто.

</details>
