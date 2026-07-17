# Voice AI systems based on Jambonz: from telephony to human-machine dialogue / Voice AI-системы на базе Jambonz: от телефонии к диалогу человека и машины

## EN

Telephony has long ceased to be just voice communication. Today it has become a digital infrastructure where calls can be analyzed, managed programmatically, and connected to artificial intelligence. This turns a regular conversation into a dialogue between a person and a system — alive, personalized, and data-driven.

I graduated **from the Odesa National Academy of Telecommunications named after A. S. Popov**, where I studied signal physics, frequencies, and switching principles. Back then, it seemed like pure engineering — calculations, schematics, and laboratory instruments. But today, the same principles underlie **Voice AI systems**, where voice turns into a stream of data, and the logic of communication — into code.

[Image](images/dhtgbd1tmoe79f903lqbc/metadata.yaml)

In the photo: the building of the Odesa National Academy of Telecommunications

My name is **Mykhailo Kapustin**, I am the Chief Technical Officer (**CTO**) and co-founder **of the transatlantic holding Advanced Scientific Research Projects**. We conduct applied research in the field of artificial intelligence, neurointerfaces (BCI), and cognitive technologies, including dream analysis and modeling human perception.

Today we are approaching the era **neurointerfaces (BCI)**, where communication can occur directly — **from mind to mind**.
I admit that in the future there will be systems of digital telepathy that transmit thoughts directly into the memory of the interlocutor, — either a person will evolve to this ability themselves.

But the essence of communication will not change: it will still be based on **the transmission of meanings and routing of signals between minds**.
Telephony already performs this role today — only instead of neural impulses, it works with **voice, protocols, and code**.

[Image](images/ag1bsvwmsnpljydm3dvlk/metadata.yaml)

Alexander Stepanovich Popov — the inventor of radio and one of the founders of modern communication. In the background — the diagram and the first radio receiver demonstrated **May 7, 1895**.

Before moving on to the practical part and showing how to build a voice agent on AI, let's understand what telephony consists of — what is **PSTN**, **SIP**, **SIP trunks** and why **Jambonz** became a key link between traditional telephony and artificial intelligence.

### Caller (PSTN / SIP): where the voice starts

Any voice call starts with **caller** — the party that initiates the call. This can be **a mobile phone**, **a landline** or **a VoIP client** — a software application that transmits voice over the internet (for example, Zoom, Microsoft Teams, Telegram, or specialized corporate software).

Next, it all depends on whether **what network the signal passes through**:

- **PSTN (Public Switched Telephone Network)** — the classic telephone network through which regular calls are made. It provides a stable connection but is not suitable for direct integration with digital systems.
- **SIP (Session Initiation Protocol)** — a protocol that converts voice into digital format and allows it to be transmitted over the internet (*Voice over IP*). It manages the establishment, routing, and termination of calls.

To connect these two worlds — analog (PSTN) and digital (SIP) —  **SIP trunk**. This is a virtual channel through which calls from the telephone network enter the internet system, for example, into  **Jambonz**. The SIP trunk acts as an interface between the telecom operator and your application: it receives the call, converts it into a SIP session, after which control passes to Jambonz, where the processing logic is already defined programmatically.

Stage

What happens

Technology / Protocol

Result

1. Caller

The user initiates a call from a phone or VoIP client.

PSTN or SIP

The voice signal is sent to the network.

2. SIP trunk

The call comes through a virtual channel from the operator into the digital environment.

SIP

Conversion of the call into a SIP session.

3. Jambonz

Receives the call, creates a session, and sends a webhook to your application.

SIP / HTTP

The call event is sent to the backend service.

4. Your backend

Processes the event and returns JSON with instructions (verbs).

HTTP / WebSocket

The logic of the conversation is defined.

5. Jambonz (execution)

Executes verbs — speech synthesis, audio collection, routing.

STT / TTS / RTP

The user hears the AI's response.

This sequence reflects the entire path of the voice call — from the call initiator to the processing and response from the AI. Below is a diagram showing how these components connect with each other at the protocol and data stream levels:

[Image](images/xbsv3-4bcimyimbfxekz5/metadata.yaml)

**Figure 1.** The voice call stream from the subscriber to the AI response via SIP, Jambonz, and the backend system.

### What is Jambonz and why is it needed

After the call passes through the PSTN, SIP, and SIP trunk, control passes to  **Jambonz** — a platform that makes phone calls programmatically controlled.
Jambonz is used to create  **Voice AI applications**, where calls are processed at the code level: they are received, routed, converted to text, voiced through TTS, and interact with external AI models.

The platform is open and flexible: it supports any SIP trunks, STT/TTS services, and LLM providers, allowing you to build your own voice pipelines.
Interaction between Jambonz and the application occurs via **webhooks or WebSocket connections**. The system sends call events, and the application responds **with JSON instructions.** — a sequence of commands that define the conversation logic.

When I first started studying telephony, much of it resembled working with analog measuring instruments. In laboratories, we recorded signals using **millivoltmeters**, analyzed distorted waveforms, and drew switching diagrams on large sheets. Back then, cloud APIs did not exist, but the principles were the same: measure, transmit, process, interpret. Today, the same tasks are solved digitally — only instead of cables and oscilloscopes, we work with **SIP streams, webhooks, and LLM models**.

[Image](images/bb5d2tkpclxdcgg571qsw/metadata.yaml)

Photo: laboratory millivoltmeter B3-38A, Odessa Academy of Communications

[Image](images/dkeds6ludvgkwjuuzu3r3/metadata.yaml)

Photo: drawings of circuit diagrams — a traditional practice of engineering signal analysis

And yet the principles remain the same — only now instead of analog circuits we manage data streams. Jambonz allows describing these processes not at the schematic level, but using declarative commands called *verbs*. They determine the behavior of the voice call: when to answer, what to say, and how to connect AI to the conversation.

### Key commands (verbs) in Jambonz

Each verb describes a specific action: answer the call, play speech, recognize voice, connect participants, or end the conversation. By combining verbs in a JSON scenario, the developer shapes the call behavior from start to finish.

Category

Examples of verbs

Purpose

Call management

`answer`, `hangup`, `redirect`, `pause`

Receiving, ending, or redirecting a call.

Working with speech and audio

`say`, `play`, `gather`, `listen`, `transcribe`, `synthesizer`

Speech synthesis, sound playback, collection and recognition of speech.

Integration with AI and NLP

`LLM`, `Dialogflow`, `Rasa`

Connecting external AI models and dialogue platforms.

Managing connections

`dial`, `conference`, `enqueue`, `dequeue`, `leave`

Connecting participants, organizing conferences and queues.

Working with SIP

`sip-decline`, `sip-refer`, `sip-request`

Managing low-level SIP sessions.

Service commands

`tag`, `config`, `alert`

Adding tags, configuring parameters, notifications.

This set of commands allows describing voice logic completely declaratively — from simple IVR to complex AI dialogues.

### Creating an application with AI and telephony

Now that we have figured out how the telephony architecture works and what role Jambonz plays in it, we can move on to the most interesting part — **practical integration of AI into voice calls** Below is a basic scenario on which most Voice AI applications are built.

#### 1. Incoming call and event processing

When a user makes a call, Jambonz receives it via SIP and calls your backend, sending **webhook** with call information: number, time, session identifier (`call_sid`) and call direction. The backend responds **with a JSON scenario** indicating what to do next. The simplest example is to greet the user and start listening to speech:

```

app.post('/webhooks/call', (req, res) => {
  res.json([
    { verb: 'say', text: 'Hello. Describe your dream.' },
    { verb: 'gather', input: ['speech'], actionHook: '/webhooks/gather' }
  ]);
});
```

- `say` — synthesizes speech via TTS;
- `gather` — includes speech recognition (STT) and waits for user response.

#### 2. Speech processing and AI connection

When the user speaks, Jambonz sends the recognized text to your backend via  `actionHook`. You can then use any LLM model (e.g., GPT or Gemini) to generate a response:

```
app.post('/webhooks/gather', async (req, res) => {
  const userInput = req.body.speech.transcript;
  const reply = await ai.generate(userInput); // Call LLM API
  res.json([
    { verb: 'say', text: reply },
    { verb: 'gather', input: ['speech'], actionHook: '/webhooks/gather' }
  ]);
});
```

Thus,   is created**a dialog cycle** where Jambonz responds with voice, and AI manages the content of the conversation.

#### 3. Call termination

When the conversation is over, the application can return final commands:

```
res.json([
  { verb: 'say', text: 'Thank you for the conversation. Goodbye.' },
  { verb: 'hangup' }
]);
```
#### 4. Components and Protocols

- **SIP / RTP** — transmit signal and audio;
- **HTTP / WebSocket** — provide communication between Jambonz and the application;
- **STT / TTS** — convert speech to text and back;
- **LLM API** — is responsible for the semantic part of the dialogue.

Thanks to this architecture, all the behavior of the call can be described in code, and the logic of communication can be adapted to specific tasks: consultations, customer support, interviews, research sessions.

### Output

Today we manage calls just as engineers once managed radio signals — only now the scheme is in a JSON file, and instead of an antenna, an LLM model works.

There is something symbolic in this: every communication technology — from radio to neural interfaces — solves the same problem — to be heard and to be understood.
Jambonz shows how old principles can be translated into a new context, where *voice becomes code* and code becomes part of a live conversation.

## RU

Телефония уже давно перестала быть просто голосовой связью. Сегодня она стала цифровой инфраструктурой, где звонки можно анализировать, управлять ими программно и подключать искусственный интеллект. Это превращает обычный разговор в диалог между человеком и системой — живой, персонализированный и управляемый данными.

Я окончил **Одесскую национальную академию связи имени А. С. Попова**, где изучал физику сигнала, частоты и принципы коммутации. Тогда казалось, что это чистая инженерия — расчёты, схемы и лабораторные приборы. Но сегодня те же принципы лежат в основе **Voice AI-систем**, где голос превращается в поток данных, а логика коммуникации — в код.

[Image](images/dhtgbd1tmoe79f903lqbc/metadata.yaml)

На фото: здание Одесской национальной академии связи

Меня зовут **Mykhailo Kapustin**, я — технический директор (**CTO**) и сооснователь **трансатлантического холдинга Advanced Scientific Research Projects**. Мы проводим прикладные исследования в области искусственного интеллекта, нейроинтерфейсов (BCI) и когнитивных технологий, включая анализ сновидений и моделирование человеческого восприятия.

Сегодня мы приближаемся к эпохе **нейроинтерфейсов (BCI)**, где общение может происходить напрямую — **от сознания к сознанию**.
Я допускаю, что в будущем появятся системы цифровой телепатии, передающие мысли напрямую в память собеседника, — либо человек сам эволюционирует к этой способности.

Но суть связи не изменится: она по-прежнему будет строиться на **передаче смыслов и маршрутизации сигналов между умами**.
Телефония уже сегодня выполняет эту роль — только вместо нейронных импульсов в ней работают **голос, протоколы и код**.

[Image](images/ag1bsvwmsnpljydm3dvlk/metadata.yaml)

Александр Степанович Попов — изобретатель радио и один из основоположников современной связи. На фоне — схема и первый радиоприёмник, продемонстрированный **7 мая 1895 года**.

Прежде чем перейти к практической части и показать, как построить голосового агента на AI, разберёмся, из чего состоит телефония — что такое **PSTN**, **SIP**, **SIP-транки** и почему **Jambonz** стал ключевым связующим звеном между классической связью и искусственным интеллектом.

### Caller (PSTN / SIP): откуда начинается голос

Любой голосовой вызов начинается с **caller** — стороны, которая инициирует звонок. Это может быть **мобильный телефон**, **стационарная линия** или **VoIP-клиент** — программное приложение, которое передаёт голос через интернет (например, Zoom, Microsoft Teams, Telegram или специальный корпоративный софт).

Далее всё зависит от того, **по какой сети проходит сигнал**:

  **PSTN (Public Switched Telephone Network)** — классическая телефонная сеть, через которую проходят обычные звонки. Она обеспечивает стабильное соединение, но не подходит для прямой интеграции с цифровыми системами.

  **SIP (Session Initiation Protocol)** — протокол, который переводит голос в цифровой формат и позволяет передавать его через интернет (*Voice over IP*). Он управляет установлением, маршрутизацией и завершением вызовов.

Чтобы соединить эти два мира — аналоговый (PSTN) и цифровой (SIP) — используется **SIP-транк**. Это виртуальный канал, через который звонки из телефонной сети поступают в интернет-систему, например, в **Jambonz**. SIP-транк выполняет роль интерфейса между оператором связи и вашим приложением: принимает вызов, переводит его в SIP-сессию, после чего управление переходит к Jambonz, где логика обработки уже задаётся программно.

|

Этап
 |

Что происходит
 |

Технология / Протокол
 |

Результат
 |

|

1. Caller
 |

Пользователь инициирует звонок с телефона или VoIP-клиента.
 |

PSTN или SIP
 |

Голосовой сигнал отправляется в сеть.
 |

|

2. SIP-транк
 |

Звонок поступает через виртуальный канал от оператора в цифровую среду.
 |

SIP
 |

Конвертация вызова в SIP-сессию.
 |

|

3. Jambonz
 |

Принимает вызов, создаёт сессию и отправляет webhook вашему приложению.
 |

SIP / HTTP
 |

Событие вызова передано backend-сервису.
 |

|

4. Ваш backend
 |

Обрабатывает событие и возвращает JSON с инструкциями (verbs).
 |

HTTP / WebSocket
 |

Определяется логика разговора.
 |

|

5. Jambonz (execution)
 |

Выполняет verbs — синтез речи, сбор аудио, маршрутизация.
 |

STT / TTS / RTP
 |

Пользователь слышит ответ AI.
 |

Эта последовательность отражает весь путь голосового вызова — от инициатора звонка до обработки и ответа со стороны AI. Ниже представлена схема, показывающая, как эти компоненты соединяются между собой на уровне протоколов и потоков данных:

[Image](images/xbsv3-4bcimyimbfxekz5/metadata.yaml)

**Рисунок 1.** Поток голосового вызова от абонента до AI-ответа через SIP, Jambonz и backend-систему.

### Что такое Jambonz и зачем он нужен

После того как звонок проходит через PSTN, SIP и SIP-транк, управление переходит к **Jambonz** — платформе, которая делает телефонные вызовы программно управляемыми.
Jambonz используется для создания **Voice AI-приложений**, где звонки обрабатываются на уровне кода: принимаются, маршрутизируются, преобразуются в текст, озвучиваются через TTS и взаимодействуют с внешними AI-моделями.

Платформа открытая и гибкая: она поддерживает любые SIP-транки, STT/TTS-сервисы и LLM-провайдеров, позволяя строить собственные голосовые пайплайны.
Взаимодействие между Jambonz и приложением происходит через **вебхуки или WebSocket-соединения**. Система отправляет события вызова, а приложение отвечает **JSON-инструкциями** — последовательностью команд, которые определяют логику разговора.

Когда я впервые начал изучать телефонию, многое напоминало работу с аналоговыми измерительными приборами.В лабораториях мы фиксировали сигналы с помощью **милливольтметров**, анализировали искажённые формы волн и чертили схемы коммутации на ватманах.Тогда не существовало облачных API, но принципы были теми же: измерить, передать, обработать, интерпретировать.Сегодня те же задачи решаются в цифровом виде — только вместо кабелей и осциллографов работают **SIP-потоки, вебхуки и LLM-модели**.

[Image](images/bb5d2tkpclxdcgg571qsw/metadata.yaml)

Фото: лабораторный милливольтметр В3-38А, Одесская академия связи

[Image](images/dkeds6ludvgkwjuuzu3r3/metadata.yaml)

Фото: чертежи принципиальных схем — традиционная практика инженерного анализа сигналов

И всё же принципы остались теми же — только теперь вместо аналоговых цепей мы управляем потоками данных. Jambonz позволяет описывать эти процессы не на уровне схем, а с помощью декларативных команд, называемых *verbs*. Именно они задают поведение голосового вызова: когда ответить, что сказать и как подключить AI к разговору.

### Ключевые команды (verbs) в Jambonz

Каждый verb описывает конкретное действие: ответить на вызов, воспроизвести речь, распознать голос, соединить участников или завершить разговор. Комбинируя verbs в JSON-сценарий, разработчик формирует поведение вызова от начала до конца.

|

Категория
 |

Примеры verbs
 |

Назначение
 |

|

Управление вызовом
 |

 `answer`, `hangup`, `redirect`, `pause`
 |

Приём, завершение или перенаправление вызова.
 |

|

Работа с речью и аудио
 |

 `say`, `play`, `gather`, `listen`, `transcribe`, `synthesizer`
 |

Синтез речи, проигрывание звука, сбор и распознавание речи.
 |

|

Интеграция с AI и NLP
 |

 `LLM`, `Dialogflow`, `Rasa`
 |

Подключение внешних AI-моделей и диалоговых платформ.
 |

|

Управление соединениями
 |

 `dial`, `conference`, `enqueue`, `dequeue`, `leave`
 |

Соединение участников, организация конференций и очередей.
 |

|

Работа с SIP
 |

 `sip-decline`, `sip-refer`, `sip-request`
 |

Управление низкоуровневыми SIP-сессиями.
 |

|

Сервисные команды
 |

 `tag`, `config`, `alert`
 |

Добавление меток, настройка параметров, уведомления.
 |

Такой набор команд позволяет описывать голосовую логику полностью декларативно — от простого IVR до сложных AI-диалогов.

### Создание приложения с AI и телефонией

Теперь, когда мы разобрались, как устроена архитектура телефонии и какую роль в ней играет Jambonz, можно перейти к самому интересному — **практической интеграции AI в голосовой вызов**. Ниже описан базовый сценарий, на котором строятся большинство Voice AI-приложений.

#### 1. Входящий вызов и обработка события

Когда пользователь совершает звонок, Jambonz принимает его через SIP и вызывает ваш backend, отправляя **webhook** с информацией о вызове: номер, время, идентификатор сессии (`call_sid`) и направление вызова. Backend отвечает **JSON-сценарием**, где указывает, что нужно сделать дальше. Простейший пример — поприветствовать пользователя и начать слушать речь:

```

app.post('/webhooks/call', (req, res) => {
  res.json([
    { verb: 'say', text: 'Здравствуйте. Опишите ваш сон.' },
    { verb: 'gather', input: ['speech'], actionHook: '/webhooks/gather' }
  ]);
});
```

  `say` — синтезирует речь через TTS;

  `gather` — включает распознавание речи (STT) и ждёт ответ пользователя.

#### 2. Обработка речи и подключение AI

Когда пользователь говорит, Jambonz передаёт распознанный текст в ваш backend через `actionHook`. Далее можно использовать любую LLM-модель (например, GPT или Gemini), чтобы сгенерировать ответ:

```
app.post('/webhooks/gather', async (req, res) => {
  const userInput = req.body.speech.transcript;
  const reply = await ai.generate(userInput); // Вызов LLM API
  res.json([
    { verb: 'say', text: reply },
    { verb: 'gather', input: ['speech'], actionHook: '/webhooks/gather' }
  ]);
});
```

Таким образом создаётся **диалоговый цикл**, где Jambonz отвечает голосом, а AI управляет содержанием разговора.

#### 3. Завершение вызова

Когда разговор окончен, приложение может вернуть финальные команды:

```
res.json([
  { verb: 'say', text: 'Спасибо за разговор. До свидания.' },
  { verb: 'hangup' }
]);
```

#### 4. Компоненты и протоколы

  **SIP / RTP** — передают сигнал и аудио;

  **HTTP / WebSocket** — обеспечивают обмен между Jambonz и приложением;

  **STT / TTS** — преобразуют речь в текст и обратно;

  **LLM API** — отвечает за смысловую часть диалога.

Благодаря такой архитектуре, всё поведение звонка можно описывать кодом, а логику общения — адаптировать под конкретные задачи: консультации, поддержка клиентов, интервью, исследовательские сессии.

### Вывод

Сегодня мы управляем звонками так же, как когда-то инженеры управляли радиосигналами — только теперь схема находится в JSON-файле, а вместо антенны работает LLM-модель.

В этом есть что-то символичное: каждая технология связи — от радио до нейроинтерфейсов — решает одну и ту же задачу — услышать и быть понятым.
Jambonz показывает, как старые принципы можно перевести в новый контекст, где *голос становится кодом*, а код — частью живого разговора.
