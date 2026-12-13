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

![Полка: каждый текст хаба как корешок книги на своей тематической полке. Высота корешка — число слов; левая половина — русский текст, правая — английский, пунктирный контур значит, что текста на этом языке нет.](../guide/figures/shelf.ru.svg)

![Когда тексты были опубликованы: один квадрат на текст в году первой публикации, цвет — полка, отдельный столбец для текстов без даты.](../guide/figures/timeline.ru.svg)

![На что опираются тексты: основные находки по уровню доказательности и полкам, и утверждения о корпусе в целом — stated или open.](../guide/figures/evidence.ru.svg)
