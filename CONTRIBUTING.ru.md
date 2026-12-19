# Как вносить изменения

[English](CONTRIBUTING.md) | Русский · [Хаб](README.ru.md)

Агенты следуют [AGENTS.md](AGENTS.md); эта страница — то же самое коротко, для людей.

## Добавить текст

1. Создайте папку `documents/<имя-через-дефис>/` с `content.ru.md` и/или `content.en.md`, `metadata.yaml`
   (как минимум `titles`, `descriptions`, `languages`, `license_note`; `source: added-directly`, если текст не с
   сайта школы) и английской карточкой `README.md`, которая начинается со строки `# Название`.
2. Поставьте папку на полку в [`guide/data/shelves.yaml`](guide/data/shelves.yaml).
3. Запустите `python3 tools/showcase/build_pages.py`. Он создаст русскую карточку, каталоги, полки, рисунки и числа в `guide/` и README. Сборка
   остановится, если папка не стоит ни на одной полке или стоит на двух.
4. Запись уголка знаний о новом тексте пишет прогон уголка знаний (пишет один прогон, проверяет другой), затем
   `python3 tools/build_knowledge_views.py`.

## Исправить что-то

- Битая ссылка или проблема приватности в тексте: исправляйте только это, отдельным коммитом, с причиной.
- Не та полка: измените `guide/data/shelves.yaml` (с причиной в `moved`, если полка расходится с записью уголка знаний)
  и пересоберите.
- Число или созданная скриптом страница: никогда руками; исправляйте скрипт.

## Перед pull request

```bash
python3 tools/showcase/build_pages.py --check
python3 tools/build_knowledge_views.py --check
python3 tools/showcase/verify_no_loss.py
python3 -m unittest discover -s tests/showcase -t .
python3 ../asrp.memory/tools/check_knowledge.py .
```

`README.md` и `README.ru.md` создаются скриптом; меняйте скрипт. Слияние в `main` — только владелец.
