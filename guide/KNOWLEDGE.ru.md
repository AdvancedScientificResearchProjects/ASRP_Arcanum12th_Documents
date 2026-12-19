<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. -->

> [Хаб](../README.ru.md) › [Путеводитель](README.ru.md) › Уголок знаний · [English](KNOWLEDGE.md) | Русский

# Уголок знаний в цифрах

Посчитано по файлам [`knowledge/`](../knowledge/README.md) (README самого уголка хранит числа, набранные при его сборке).

| Что | Сколько |
|---|---|
| Записи о документах (`knowledge/documents/`) | 68 |
| Находки (`knowledge/findings/`) | 2 513: основных 618, сырых 1895 |
| Статус записи | proven 919 · stated 1 399 · open 195 |
| Основание | study-text 1 458 · own-text 1 040 · own-data 15 |
| Источники (`knowledge/sources.yaml`) | 799: probable 330 · unresolved 257 · resolved 212 |
| Утверждения о корпусе в целом (`knowledge/claims.yaml`) | 48: stated 20 · open 28 |
| Прогоны (`knowledge/runs/`) | 67 |

## Виды

Собраны из уголка скриптом `tools/build_knowledge_views.py`, на английском и русском: [`knowledge/views/`](../knowledge/views/README.ru.md) (карта доказательств по текстам, утверждения, слабые опоры, источники, круговые ссылки, связи с исследованиями, изменения, устаревшие записи, краткая сводка для внешнего читателя).

<picture><source media="(max-width: 600px)" srcset="../guide/figures/phone/evidence-mobile.ru.svg"><img src="../guide/figures/evidence.ru.svg" alt="На что опираются тексты: основные находки по уровню доказательности и полкам, и утверждения о корпусе в целом — stated или open."></picture>

<details><summary>Описание рисунка</summary>

Уровни доказательности E0–E4 у 618 основных находок по полкам. Шкала у всех полос одна; пустые уровни подписаны нулём. Ниже — 48 утверждение о корпусе в целом: stated или open.

</details>
