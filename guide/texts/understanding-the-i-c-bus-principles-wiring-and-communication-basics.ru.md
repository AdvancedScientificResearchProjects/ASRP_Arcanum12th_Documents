<!-- Создано скриптом `tools/showcase/build_pages.py` из файлов этого репозитория. Не править руками: менять скрипт или его входные данные и запускать заново. Источник: metadata.yaml папки текста, запись уголка знаний и guide/data/notices.yaml. -->

# Понимание шины I²C: принципы, подключение и основы обмена данными

> **Техническая статья, 2025.** Инженерный текст; сверяйте версии и даты.
>
> ⚠ **Примечание редактора.** Текст автора не изменён. Проверка фактов нашла такие ошибки:
> - Шина обозначается I²C или IIC, а не «ITC».

> [Хаб](../../README.ru.md) › [Тексты по годам](../CATALOG.ru.md) › [Электроника и операционные системы](../shelves/electronics-and-systems.ru.md) · [English](understanding-the-i-c-bus-principles-wiring-and-communication-basics.md) | Русский
>
> **Запись уголка знаний:** [understanding-the-i-c-bus-principles-wiring-and-communication-basics.yaml](../../knowledge/documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics.yaml) · [находок: 15](../../knowledge/findings/understanding-the-i-c-bus-principles-wiring-and-communication-basics.yaml), основных: 8, ни одна не выше E1.
> **Тезис, как он записан** (что говорит текст, а не верно ли это): I2C — простая двухпроводная (SDA — данные, SCL — такт) шина «ведущий–ведомый» с подтягивающими резисторами для соединения интегральных устройств на малой скорости; её практические пределы — около 100 кбит/с в стандартном режиме, семибитная адресация, потолок ёмкости 400 пФ и около одного метра длины.

**Описание с сайта школы, как опубликовано** (слова автора, ASRP их не проверяла): Вводный урок по шине I²C (Inter-Integrated Circuit): объяснение двухпроводного протокола (SDA и SCL), архитектуры ведущий-ведомый, роли подтягивающих резисторов, а также ключевых параметров: скорость передачи, адресация и ограничения шины.

| Поле | Значение |
|---|---|
| Полка | [Электроника и операционные системы](../shelves/electronics-and-systems.ru.md) |
| Жанр | Техническая статья (в записи уголка знаний: фрагмент курса) |
| Пометки | — |
| Тип в выгрузке сайта | `lesson` |
| Опубликован | 2025-08-10 |
| Языки | только русский |
| Изображения | записей: 0, файлов в хабе: 0, утеряно в источнике: 0 |
| Слов в тексте | 546 |

## Читать

- [Текст на русском](../../documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics/content.ru.md)
- [Обе версии на одной странице](../../documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics/index.md)

## Файлы

- [Запись из выгрузки сайта](../../documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics/metadata.yaml)
- [Прежняя карточка (сохранена как была, без жанра и предупреждений)](../../documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics/README.md)
