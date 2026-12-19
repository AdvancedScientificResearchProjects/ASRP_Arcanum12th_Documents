<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. Источник: metadata.yaml папки текста, запись уголка знаний и guide/data/notices.yaml. -->

# Voice AI агент, который не владеет телефонным звонком: четыре канала, честные ограничения и агент, который звонит сам себе

> **Техническая статья, без даты.** Инженерный текст; сверяйте версии и даты.

> [Хаб](../../README.ru.md) › [Тексты по годам](../CATALOG.ru.md) › [Телефония и голосовой ИИ](../shelves/telephony.ru.md) · [English](the-voice-ai-agent-that-doesnt-own-the-call.md) | Русский
>
> **Запись уголка знаний:** [the-voice-ai-agent-that-doesnt-own-the-call.yaml](../../knowledge/documents/the-voice-ai-agent-that-doesnt-own-the-call.yaml) · [находок: 46](../../knowledge/findings/the-voice-ai-agent-that-doesnt-own-the-call.yaml), основных: 12, ни одна не выше E1.
>
> **Серия:** [Production Telephony Systems](../series/production-telephony-systems.ru.md), часть 4 из 4 · [← часть 3: Почему production-телефония ломается не на API, а на согласовании состояния](why-production-telephony-breaks-not-on-the-api-but-on-state-reconciliation.ru.md)
> **Тезис, как он записан** (что говорит текст, а не верно ли это): Voice AI агент в реальном колл-центре работает благодаря архитектуре вокруг него, а не хорошей модели: шлюз владеет звонком, модель — диалогом, бэкенд — состоянием и политикой, по четырём каналам, разделённым по назначению; когда зона одного агента растёт и качество падает, помогает декомпозиция, а единственный надёжный тест — строгое самотестирование на сбоях реальных звонков.

**Описание с сайта школы, как опубликовано** (слова автора, ASRP их не проверяла): Часть 4 серии Production Telephony Systems: четырёхканальная архитектура voice AI агента внутри call-центра, почему один большой агент был декомпозирован на узкие, четыре реальные production-проблемы и цикл самотестирования, где агент звонит сам себе.

| Поле | Значение |
|---|---|
| Полка | [Телефония и голосовой ИИ](../shelves/telephony.ru.md) |
| Серия | Production Telephony Systems, часть 4 |
| Жанр | Техническая статья (в записи уголка знаний: практическое руководство) |
| Пометки | — |
| Тип в выгрузке сайта | `article` |
| Опубликован | дата не указана |
| Языки | русский и английский |
| Изображения | записей: 1, файлов в хабе: 1, утеряно в источнике: 0 |
| Слов в тексте | 2 826 |
| Происхождение | добавлен автором напрямую, не из выгрузки сайта школы |

## Читать

- [Текст на русском](../../documents/the-voice-ai-agent-that-doesnt-own-the-call/content.ru.md)
- [Текст на английском](../../documents/the-voice-ai-agent-that-doesnt-own-the-call/content.en.md)

## Файлы

- [Запись из выгрузки сайта](../../documents/the-voice-ai-agent-that-doesnt-own-the-call/metadata.yaml)
- [Изображения](../../documents/the-voice-ai-agent-that-doesnt-own-the-call/images/)
- [Прежняя карточка (сохранена как была, без жанра и предупреждений)](../../documents/the-voice-ai-agent-that-doesnt-own-the-call/README.md)
