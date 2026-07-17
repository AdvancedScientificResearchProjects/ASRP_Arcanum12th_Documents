# RS Latch Explained: How the Simplest Memory Element Works / RS-триггер: как работает простейший элемент памяти

## EN

_Machine translation (GLM) from the Russian original. / Перевод (машинный, GLM) с русского оригинала._

An RS latch, or RS flip-flop, is one of the most fundamental memory elements in digital electronics. It stores a single bit of information and serves as the foundation for the more complex flip-flops and latches used in modern devices.

## Overview of the RS Latch

### Purpose

The RS latch is designed to store a single binary value — 0 or 1. It has two inputs:

- **S (Set):** sets output Q to 1.

- **R (Reset):** resets output Q to 0.

There are also two outputs: the main **Q** and the inverted **Q̅**.

## Why It Can Store Information

### Positive Feedback

The RS latch's ability to “remember” its state is provided by **positive feedback**. The cross-connections inside the circuit feed the output signal back to the input, holding the state even after the control signal disappears.

### Level Sensitivity

The RS latch responds to *voltage levels* rather than to how the signal changes over time. This means that a constant level at the input is interpreted as a command, not merely as a change in level.

## Logical Representation

### Characteristic Equation

The new state of the output is determined by the current inputs (S and R) and the previous state of Q. This relationship is formalized in the **characteristic equation** of the RS latch.

### Asynchronous Operation

An **asynchronous RS latch** reacts to input changes immediately, without a clock signal. However, if signals S and R are applied simultaneously, or if they are switched too quickly, the circuit can end up in a **forbidden state**.

## Implementation

### NAND-Gate RS Latch

It uses active-low signaling: a logic 0 at input S or R causes a change of state.

### NOR-Gate RS Latch

It uses active-high signaling: a logic 1 at input S or R causes a change of state.

## Evolution Into Other Flip-Flops

### D Flip-Flop

It appeared after an inverter was added to the RS latch, which made it possible to avoid forbidden input combinations.

### JK Flip-Flop

An improved version capable of toggling its state when both inputs are active.

### T Flip-Flop

A simplified version of the JK flip-flop, frequently used for counting.

## Conclusion

### The Ancestor of All Digital Memory

Nearly all modern flip-flops descend from the simple RS latch. Understanding how it works is an important step in the study of digital memory circuits.

## RU

RS-триггер, или RS-защелка, — это один из самых фундаментальных элементов памяти в цифровой электронике. Он хранит один бит информации и является основой для более сложных триггеров и защёлок, используемых в современных устройствах.

## Обзор RS-триггера

### Назначение

RS-триггер предназначен для хранения одного двоичного значения — 0 или 1. У него два входа:

- **S (Set):** устанавливает выход Q в 1.

- **R (Reset):** сбрасывает выход Q в 0.

Также есть два выхода: основной **Q** и инверсный **Q̅**.

## Почему он может хранить информацию

### Положительная обратная связь

Способность RS-триггера «запоминать» своё состояние обеспечивается **положительной обратной связью**. Перекрёстные соединения внутри схемы возвращают сигнал с выхода на вход, удерживая состояние даже после исчезновения управляющего сигнала.

### Чувствительность к уровню

RS-триггер реагирует на *уровни напряжения*, а не на изменение сигнала во времени. Это значит, что постоянный уровень на входе воспринимается как команда, а не только изменение уровня.

## Логическое представление

### Характеристическое уравнение

Новое состояние выхода определяется текущими входами (S и R) и предыдущим состоянием Q. Эта зависимость формализуется в **характеристическом уравнении** RS-триггера.

### Асинхронная работа

**Асинхронный RS-триггер** реагирует на изменение входов сразу, без тактового сигнала. Однако, если одновременно подать сигналы S и R или переключать их слишком быстро, можно попасть в **запрещённое состояние**.

## Реализация

### RS-триггер на элементах NAND

Использует активный ноль: логический 0 на входе S или R вызывает изменение состояния.

### RS-триггер на элементах NOR

Использует активную единицу: логическая 1 на входе S или R вызывает изменение состояния.

## Эволюция в другие триггеры

### D-триггер

Появился после добавления инвертора к RS-триггеру, что позволило избежать запрещённых комбинаций входов.

### JK-триггер

Улучшенная версия, способная переключать состояние при активных обоих входах.

### T-триггер

Упрощённая версия JK-триггера, часто используемая для счёта.

## Заключение

### Предок всей цифровой памяти

Почти все современные триггеры происходят от простого RS-триггера. Понимание его работы — важный шаг в изучении цифровых схем памяти.
