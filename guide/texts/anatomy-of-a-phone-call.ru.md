<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. Источник: metadata.yaml папки текста, запись уголка знаний и guide/data/notices.yaml. -->

# Как устроен звонок в программируемой телефонии: inbound, outbound, Leg A и Leg B

> **Техническая статья, без даты.** Инженерный текст; сверяйте версии и даты.

> [Хаб](../../README.ru.md) › [Тексты по годам](../CATALOG.ru.md) › [Телефония и голосовой ИИ](../shelves/telephony.ru.md) · [English](anatomy-of-a-phone-call.md) | Русский
>
> **Запись уголка знаний:** [anatomy-of-a-phone-call.yaml](../../knowledge/documents/anatomy-of-a-phone-call.yaml) · [находок: 27](../../knowledge/findings/anatomy-of-a-phone-call.yaml), основных: 10, ни одна не выше E1.
>
> **Серия:** [Production Telephony Systems](../series/production-telephony-systems.ru.md), часть 2 из 4 · [← часть 1: Voice AI-системы на базе Jambonz: от телефонии к диалогу человека и машины](voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue.ru.md) · [часть 3: Почему production-телефония ломается не на API, а на согласовании состояния →](why-production-telephony-breaks-not-on-the-api-but-on-state-reconciliation.ru.md)
> **Тезис, как он записан** (что говорит текст, а не верно ли это): Звонок, который пользователь воспринимает как один разговор, в бэкенде нужно моделировать как минимум как два звонка — Leg A (входящий) и Leg B (исходящий), соединённые бриджем, каждый со своими метками времени, provider id и жизненным циклом.

**Описание с сайта школы, как опубликовано** (слова автора, ASRP их не проверяла): Часть 2 серии Production Telephony Systems: основа одного звонка — inbound и outbound ноги (legs), Leg A/Leg B, бридж, действия управления звонком, метки времени, идентификаторы провайдера и состояние backend, которое должна хранить запись звонка.

| Поле | Значение |
|---|---|
| Полка | [Телефония и голосовой ИИ](../shelves/telephony.ru.md) |
| Серия | Production Telephony Systems, часть 2 |
| Жанр | Техническая статья (в записи уголка знаний: практическое руководство) |
| Пометки | — |
| Тип в выгрузке сайта | `article` |
| Опубликован | дата не указана |
| Языки | русский и английский |
| Изображения | записей: 1, файлов в хабе: 1, утеряно в источнике: 0 |
| Слов в тексте | 2 211 |
| Происхождение | добавлен автором напрямую, не из выгрузки сайта школы |

## Читать

- [Текст на русском](../../documents/anatomy-of-a-phone-call/content.ru.md)
- [Текст на английском](../../documents/anatomy-of-a-phone-call/content.en.md)

## Файлы

- [Запись из выгрузки сайта](../../documents/anatomy-of-a-phone-call/metadata.yaml)
- [Изображения](../../documents/anatomy-of-a-phone-call/images/)
- [Прежняя карточка (сохранена как была, без жанра и предупреждений)](../../documents/anatomy-of-a-phone-call/README.md)
