<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. Источник: metadata.yaml папки текста, запись уголка знаний и guide/data/notices.yaml. -->

# Voice AI-системы на базе Jambonz: от телефонии к диалогу человека и машины

> **Техническая статья, 2025.** Инженерный текст; сверяйте версии и даты.
>
> ⚠ **Примечание редактора.** Текст автора не изменён. Проверка фактов нашла такие ошибки:
> - SIP устанавливает вызов (сигнализация); сам звук идёт по RTP, как статья говорит дальше.

> [Хаб](../../README.ru.md) › [Тексты по годам](../CATALOG.ru.md) › [Телефония и голосовой ИИ](../shelves/telephony.ru.md) · [English](voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue.md) | Русский
>
> **Запись уголка знаний:** [voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue.yaml](../../knowledge/documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue.yaml) · [находок: 39](../../knowledge/findings/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue.yaml), основных: 8, ни одна не выше E1.
>
> **Серия:** [Production Telephony Systems](../series/production-telephony-systems.ru.md), часть 1 из 4 · [часть 2: Как устроен звонок в программируемой телефонии: inbound, outbound, Leg A и Leg B →](anatomy-of-a-phone-call.ru.md)
> **Тезис, как он записан** (что говорит текст, а не верно ли это): Телефония теперь — программируемая инфраструктура: звонок идёт от абонента через PSTN/SIP и SIP-транк в Jambonz, который шлёт вебхук приложению и исполняет возвращённые JSON-глаголы, так что LLM может вести голосовой диалог; автор, инженер с телекоммуникационным образованием, видит в этом всё ту же инженерию сигналов в новой форме.

**Описание с сайта школы, как опубликовано** (слова автора, ASRP их не проверяла): От экспериментов Попова с радиосвязью до AI-звонков — как телефония стала основой умных коммуникаций

| Поле | Значение |
|---|---|
| Полка | [Телефония и голосовой ИИ](../shelves/telephony.ru.md) |
| Серия | Production Telephony Systems, часть 1 |
| Жанр | Техническая статья (в записи уголка знаний: объяснение) |
| Пометки | — |
| Тип в выгрузке сайта | `article` |
| Опубликован | 2025-10-21 |
| Языки | русский и английский |
| Изображения | записей: 5, файлов в хабе: 0, утеряно в источнике: 5 |
| Слов в тексте | 1 562 |

## Читать

- [Текст на русском](../../documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/content.ru.md)
- [Текст на английском](../../documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/content.en.md)
- [Обе версии на одной странице](../../documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/index.md)

## Файлы

- [Запись из выгрузки сайта](../../documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/metadata.yaml)
- [Изображения](../../documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/images/)
- [Прежняя карточка (сохранена как была, без жанра и предупреждений)](../../documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/README.md)
