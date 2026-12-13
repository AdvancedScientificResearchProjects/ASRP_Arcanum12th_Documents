<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. -->

> [Хаб](../README.ru.md) › [Путеводитель](README.ru.md) › Рисунки · [English](FIGURES.md) | Русский

# Рисунки

Три рисунка рисует `tools/showcase/build_pages.py` витринными SVG-помощниками и палитрой
(`tools/showcase/showcase_svg.py`, перенесены из ASRP Agents Hierarchy) по тем же данным, что и прежние рисунки хаба.
Каждый рисунок проверяется SVG-инструментом иерархии (`audit_svg`: рамка, наложения, минимальный размер при 830 px,
контраст, не меньше трёх цветов); все должны давать PASS.

| Рисунок | Файлы | Данные |
|---|---|---|
| Полка | `guide/figures/shelf.en.svg · guide/figures/shelf.ru.svg` | слова и языки каждого текста (`documents/*/content.*.md`), полки (`guide/data/shelves.yaml`) |
| Когда тексты были опубликованы | `guide/figures/timeline.en.svg · guide/figures/timeline.ru.svg` | `published_at` и `source` в `documents/*/metadata.yaml`, полки |
| На что опираются тексты | `guide/figures/evidence.en.svg · guide/figures/evidence.ru.svg` | `knowledge/findings/*.yaml` (tier, уровень доказательности, статус записи), `knowledge/claims.yaml` |
| Изображения статей (сохранены без изменений) | `documents/*/images/*` | `metadata.yaml` каждого изображения; уцелевшие при выгрузке файлы — `original.*` |

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/shelf-mobile.ru.svg"><img src="../guide/figures/shelf.ru.svg" alt="Полка: каждый текст хаба как корешок книги на своей тематической полке. Высота корешка — число слов; левая половина — русский текст, правая — английский, пунктирный контур значит, что текста на этом языке нет."></picture>

<details><summary>Описание рисунка</summary>

Каждый текст хаба нарисован как корешок книги на своей тематической полке. Высота корешка — число слов в более длинной языковой версии. Левая половина корешка — русский текст, правая — английский; закрашенная половина значит, что текст на этом языке есть, пунктирный контур — что его нет.

</details>

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/timeline-mobile.ru.svg"><img src="../guide/figures/timeline.ru.svg" alt="Когда тексты были опубликованы: один квадрат на текст в году первой публикации, цвет — полка, отдельный столбец для текстов без даты."></picture>

<details><summary>Описание рисунка</summary>

Один квадрат на текст в году, когда сайт школы впервые его опубликовал (с 2020 по 2026), и столбец текстов без даты. Цвет — полка; в легенде у каждой полки её число.

</details>

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/evidence-mobile.ru.svg"><img src="../guide/figures/evidence.ru.svg" alt="На что опираются тексты: основные находки по уровню доказательности и полкам, и утверждения о корпусе в целом — stated или open."></picture>

<details><summary>Описание рисунка</summary>

Уровни доказательности E0–E4 у 618 основных находок по полкам. Шкала у всех полос одна; пустые уровни подписаны нулём. Ниже — 51 утверждение о корпусе в целом: stated или open.

</details>
