# My Personal Exam: How I Built an MVP LLM Agent on Google ADK / Мой личный экзамен: как я создал MVP LLM-агента на Google ADK

## EN

For several years now, I have been working as the CTO of **ASRP**, a company that develops educational projects and explores new approaches in EdTech. One of our focus areas has been testing the capabilities of **Google ADK** in educational scenarios and building a prototype of an intelligent knowledge assessment system. As an engineer and researcher, I am especially inspired by the idea of how artificial intelligence and LLM models can influence and transform education. In this project, my role was to act as the chief architect and engineer — from designing the concept to implementing the system’s key modules.

### Features of Google ADK

To create the agent, I chose **Google ADK (Agent Development Kit)** — a framework specifically designed for building systems with LLM agents. The Google ADK documentation emphasizes that the LlmAgent serves as the “thinking part” of the application: it leverages the power of LLMs for reasoning, natural language understanding, decision-making, and response generation [1].

In addition to `LlmAgent`, Google ADK provides tools for strictly defined execution sequences. For example, the `SequentialAgent` is a workflow agent that executes nested sub-agents in a fixed order [2]. Essentially, it ensures that tasks are carried out step by step, exactly as specified. In my experiments, I first relied on `LlmAgent` with extended instructions and reasoning inside the model, but later shifted to explicit orchestration through code: connecting sub-agents and tools (`AgentTool`) to keep the process under external control.

### Architectural Decisions

In the first version, I tried to fit all the business logic into a single `LlmAgent`: I carefully described the agent’s role, goals, and expectations, and relied on the LLM itself to perform all computations and evaluate the student’s answers. This approach made it possible to quickly produce a working prototype, but its limitations soon became clear: the model became “overloaded” with lengthy instructions and context, token consumption per request grew, and debugging such a “monolithic” solution proved difficult [3].

Gradually, I shifted to a more modular architecture: the system was divided into multiple agents and stages. For example, one `LlmAgent` was responsible for generating questions, another for evaluating and analyzing answers, and a third for producing comments and hints. To connect these stages, I used `SequentialAgent` and `ParallelAgent`: the former ensured that steps were executed in the correct order, while the latter allowed independent tasks to run simultaneously. This multi-agent approach helped reduce the load on each individual agent and made the processes more reliable. Task separation also enabled the creation of more stable processing chains for handling answers and simplified the testing of each module.

[Image](images/rqh9axrzu8ergqthz7vtu/metadata.yaml)

*Evolution of agent architecture: from monolith to modularity*

As the dialogue grew and the session accumulated, the amount of text being passed increased rapidly, leading to higher computational costs. To address this, I implemented **token-level optimization**. Instead of sending the entire chat history at every step, I began actively using memory features. Rather than storing all dialogue in context, I saved key information in ctx.session.state and in ADK’s memory service (for example, `InMemoryMemoryService`). This made it possible to exclude repetitive parts from requests and reduce token usage. Moreover, I split complex tasks into smaller steps and used shorter prompts to avoid overloading the model.

### Technical Challenges and Engineering Hacks

The model sometimes produced unexpected or incomplete responses, so I had to add extra validation. For example, I defined strict format checks in the instructions: after receiving an evaluator agent’s output, the system verified that it matched the expected structure (e.g., valid JSON or a clear schema). If the format was broken, the script “re-asked” the model with clarifying prompts.

I also implemented a feedback mechanism: a dedicated reviewer agent checked the quality of responses before presenting them to the user. This allowed errors to be caught early and significantly improved system reliability.

Another engineering trick was making use of ADK’s built-in tools. I actively used `AgentTool`: essentially turning one agent into a tool for another. This gave us flexibility — the main LlmAgent could dynamically invoke sub-agents depending on the request. This approach allowed us to combine the strengths of different models inside one unified logic.

To optimize generation, I used streaming where appropriate and fine-tuned model parameters (`temperature`, `max_output_tokens`, etc.). In critical steps, I set temperature=0 to enforce deterministic outputs. I also stored key results (`output_key`) within the session so they could be passed from one agent to another without redundant text duplication.

All of these techniques helped save tokens and made debugging easier. It required extensive testing and fine-tuning, but ultimately led to a much more stable system.

### The Evolution of the CTO Role

[Image](images/plpl2exgtir6pe0wttfyr/metadata.yaml)

*Balance Between Code and Strategy*

During development, my role expanded significantly. At first, I was mostly focused on engineering tasks: designing the architecture, writing code, and experimenting with models. But as the project quickly grew, I had to shift toward management. I found myself not only designing systems but also building a development team, delegating tasks, and overseeing execution. I increasingly took part in project planning, aligning timelines with partners, managing the budget, and training colleagues to work with new tools.

Each new stage of the project became an exam for me personally. When integrating new APIs or scaling the system on Kubernetes, my responsibilities went far beyond “just code” — I had to mentor the team, distribute roles, handle documentation, and coordinate with the business side. I realized that being a CTO meant not only being a “technical architect,” but also a “team leader” and a “bridge” between developers and business. At times, I had to act as a mentor and coach, and at other times as an inspector, ensuring quality. These new “exams” in project and people management became an essential part of my role.

### Philosophical Reflections

[Image](images/7rugl-acvvwxa1ggudslg/metadata.yaml)

*Exam as a Metaphor: A Dialogue Between Human and LLM Agent*

Creating such an “exam” made me reflect on the broader meaning of work. Every project in IT feels like an exam: a test of logic, creativity, and the ability to keep learning. Working with LLM agents becomes more like a partnership: they don’t just execute commands but enter into dialogue, suggest ideas, or ask clarifying questions. More and more, I see them not just as tools but as colleagues — it’s important to give them clear tasks, yet also leave room for the model’s own “thought process.”

I look to the future of EdTech with optimism. These systems will undoubtedly transform education: personal tutors, instant feedback, adaptive courses. Learning becomes personalized — and that changes the game. This is why at ASRP we bring the lessons learned from prototypes into our own products, including the **Arcanum12th** platform. There, LLM agents already support students with assignments, tests, and interactive dialogues. The experience with ADK became a foundation: modularity, memory, and dialogue scenarios have all been integrated into Arcanum12th.

Still, it’s important to remember that the human remains at the center of the process. An exam is always a test of knowledge and skills, and agents are only assistants. They expand possibilities, but responsibility for the result still rests with us.

### 10 Lessons of a CTO from an AI Exam

Analyzing my experience, I distilled the following lessons as a CTO from my own “AI exam.”.

[Image](images/zqtmawnrghg-bnzjr7hzg/metadata.yaml)

*10 Lessons of a CTO from an AI Exam*

2. **Delegate tasks through agents.**Don’t try to pack all logic into one “super-agent” — such systems often collapse under their own weight due to overloaded instructions. A team of specialized agents provides better accuracy and scalability. Break the project into stages and wrap separate functionalities into individual agents.

4. **Design architecture with tokens in mind.**Limit the size of requests and responses (configure `max_output_tokens`), and use session state and memory services to avoid sending redundant context to the model. This reduces computational costs and speeds up the system.

6. **Leverage ADK’s strengths.**Beyond `LlmAgent`, learn to use `SequentialAgent` and other workflow agents — they add reliability and predictability to processes. Transform agents into AgentTools for flexible interaction, so the main agent can call the right “specialist” at the right time.

8. **Parallelize independent tasks.**If a chain has steps that don’t depend on each other, run them in parallel. ADK offers `ParallelAgent` for this. For example, searching for information and checking answers can be done simultaneously, saving time without compromising quality.

10. **Track session and state.**Store essential data (temporary results, counters, output keys) in `ctx.session.state`. This makes implementation more transparent and helps agents switch context. Clearly define output\_key to pass data between agents without unnecessary duplication.

12. **Add feedback and validation.**A good agent double-checks its work: I created a separate reviewer agent that ensures quality before delivering the final result. This allows errors to be caught early and enables iterative improvement (e.g., returning “failure” and requesting refinement).

14. **Log and analyze.**Implement callbacks and logging (e.g., **AgentOps**, **Phoenix**, or custom solutions). Understanding how agents interact and how many resources are consumed is crucial for optimization and system stability.

16. **Embrace experimentation.**Working with AI is a continuous experiment. Models can surprise you, so patience and adaptability are essential. Even failed attempts teach us something new.

18. **Collaboration with AI is the new standard.**Learn to treat LLMs as “colleagues”: give clear tasks, verify results, and combine ideas. This shifts the culture of development from purely human-driven to a hybrid “human + AI” approach.

20. **The future belongs to learning.**From a philosophical perspective: invest in knowledge and knowledge-sharing. The exam as a project is not just a lesson for students, but also for developers. Continuous learning, readiness to adapt, and the ability to teach others are what will keep us in step with technology.

I invite everyone interested in creating LLM agents to join my author’s [course](https://arcanum12th.education/en/courses/8ca42d7c-962e-40bb-98ae-00bc8cb34ea1). In it, I share practical development experience, explain the capabilities of Google ADK, and demonstrate how to apply the techniques described here in practice. Together, we will learn how to build reliable systems!

### Sources

2. Agent Development Kit — LLM agents — [link](https://medium.com/google-cloud/agent-patterns-with-adk-1-agent-5-ways-58bff801c2d6).

4. Agent Development Kit — Sequential agents — [link](https://medium.com/google-cloud/agent-patterns-with-adk-1-agent-5-ways-58bff801c2d6).

6. Agent Patterns with ADK (1 Agent, 5 Ways!) — [link](https://medium.com/google-cloud/agent-patterns-with-adk-1-agent-5-ways-58bff801c2d6).

## RU

На протяжении нескольких лет я работаю в качестве технического директора в **ASRP**, компании, которая разрабатывает образовательные проекты и исследует новые подходы в EdTech. Одной из наших ключевых областей стало тестирование возможностей **Google ADK** в образовательных сценариях и создание прототипа интеллектуальной системы оценки знаний. В этом проекте моя роль заключалась в том, чтобы выступать в качестве главного архитектора и инженера — от проектирования концепции до реализации ключевых модулей системы.

### Особенности Google ADK

Для создания агента я выбрал **Google ADK (Agent Development Kit)** — рамку, специально разработанную для создания систем с агентами LLM. Документация Google ADK подчеркивает, что LlmAgent служит «мыслящей частью» приложения: он использует мощь LLM для рассуждений, понимания естественного языка, принятия решений и генерации ответов [1].

В дополнение к `LlmAgent`, Google ADK предоставляет инструменты для строго определенных последовательностей выполнения. Например, `SequentialAgent` является агентом рабочего процесса, который выполняет вложенные подагенты в фиксированном порядке [2]. По сути, он обеспечивает выполнение задач шаг за шагом, точно так, как указано. В своих экспериментах я сначала полагался на `LlmAgent` с расширенными инструкциями и рассуждениями внутри модели, но позже перешел к явной оркестрации через код: подключение подагентов и инструментов (`AgentTool`) для поддержания процесса под внешним контролем.

### Архитектурные решения

В первой версии я пытался уместить всю бизнес-логику в один `LlmAgent`: я тщательно описал роль агента, цели и ожидания и полагался на саму LLM для выполнения всех вычислений и оценки ответов студентов. Этот подход позволил быстро создать рабочий прототип, но его ограничения вскоре стали очевидны: модель стала «перегруженной» длинными инструкциями и контекстом, потребление токенов на запрос возросло, и отладка такого «монолитного» решения оказалась сложной [3].

Постепенно я перешел к более модульной архитектуре: система была разделена на несколько агентов и этапов. Например, один `LlmAgent` отвечал за генерацию вопросов, другой за оценку и анализ ответов, а третий за создание комментариев и подсказок. Для соединения этих этапов я использовал `ПоследовательныйАгент` и `ПараллельныйАгент`: первый обеспечивал выполнение шагов в правильном порядке, в то время как второй позволял независимым задачам выполняться одновременно. Этот многопользовательский подход помог снизить нагрузку на каждого отдельного агента и сделал процессы более надежными. Разделение задач также позволило создать более стабильные цепочки обработки для обработки ответов и упростило тестирование каждого модуля.

[Эволюция архитектуры агентов: от монолита к модульности](images/rqh9axrzu8ergqthz7vtu/metadata.yaml)

*Эволюция архитектуры агентов: от монолита к модульности*

По мере роста диалога и накопления сессии объем передаваемого текста быстро увеличивался, что приводило к росту вычислительных затрат. Чтобы решить эту проблему, я реализовал **оптимизацию на уровне токенов**. Вместо того чтобы отправлять всю историю чата на каждом шаге, я начал активно использовать функции памяти. Вместо того чтобы хранить весь диалог в контексте, я сохранял ключевую информацию в ctx.session.state и в сервисе памяти ADK (например, `InMemoryMemoryService`). Это сделало возможным исключение повторяющихся частей из запросов и сокращение использования токенов. Более того, я разбивал сложные задачи на более мелкие шаги и использовал более короткие подсказки, чтобы избежать перегрузки модели.

### Технические проблемы и инженерные уловки

Модель иногда выдавала неожиданные или неполные ответы, поэтому мне пришлось добавить дополнительную валидацию. Например, я определил строгие проверки формата в инструкциях: после получения вывода агента-оценщика система проверяла, соответствовал ли он ожидаемой структуре (например, действительный JSON или четкая схема). Если формат был нарушен, скрипт "переспрашивал" модель с уточняющими подсказками.

Я также реализовал механизм обратной связи: специальный агент-ревьюер проверял качество ответов перед их представлением пользователю. Это позволяло выявлять ошибки на ранних стадиях и значительно улучшало надежность системы.

Еще одной инженерной уловкой было использование встроенных инструментов ADK. Я активно использовал `AgentTool`: по сути, превращая одного агента в инструмент для другого. Это дало нам гибкость — основной LlmAgent мог динамически вызывать подагентов в зависимости от запроса. Этот подход позволил нам объединить сильные стороны различных моделей внутри одной единой логики.

Чтобы оптимизировать генерацию, я использовал потоковую передачу, где это было уместно, и тонко настраивал параметры модели (`temperature`, `max_output_tokens`, и т.д.). На критических этапах я устанавливал temperature=0, чтобы обеспечить детерминированные выходные данные. Я также хранил ключевые результаты (`output_key`) в сессии, чтобы их можно было передавать от одного агента к другому без избыточного дублирования текста.

Все эти техники помогли сэкономить токены и упростили отладку. Это потребовало обширного тестирования и тонкой настройки, но в конечном итоге привело к гораздо более стабильной системе.

### Эволюция роли CTO

[Баланс между кодом и&nbsp;стратегией](images/plpl2exgtir6pe0wttfyr/metadata.yaml)

*Баланс между кодом и&nbsp;стратегией*

Во время разработки моя роль значительно расширилась. Сначала я в основном сосредоточился на инженерных задачах: проектировании архитектуры, написании кода и экспериментах с моделями. Но по мере быстрого роста проекта мне пришлось переключиться на управление. Я обнаружил, что не только проектирую системы, но и создаю команду разработчиков, делегирую задачи и контролирую выполнение. Я все больше участвовал в планировании проекта, согласовывая сроки с партнерами, управляя бюджетом и обучая коллег работать с новыми инструментами.

Каждый новый этап проекта стал для меня личным экзаменом. При интеграции новых API или масштабировании системы на Kubernetes мои обязанности выходили далеко за рамки «просто кода» — мне приходилось наставлять команду, распределять роли, заниматься документацией и координировать с бизнес-стороной. Я понял, что быть CTO значит не только быть «техническим архитектором», но и «лидером команды» и «мостом» между разработчиками и бизнесом. Порой мне приходилось выступать в роли наставника и тренера, а в другие моменты — инспектора, обеспечивая качество. Эти новые «экзамены» в управлении проектами и людьми стали неотъемлемой частью моей роли.

### Философские размышления

[Экзамен как метафора: диалог между человеком и LLM&nbsp;агентом](images/7rugl-acvvwxa1ggudslg/metadata.yaml)

*Экзамен как метафора: диалог между человеком и LLM&nbsp;агентом*

Создание такого «экзамена» заставило меня задуматься о более широком значении работы. Каждый проект в ИТ ощущается как экзамен: тест на логику, креативность и способность продолжать учиться. Работа с LLM-агентами становится больше похожей на партнерство: они не просто выполняют команды, но вступают в диалог, предлагают идеи или задают уточняющие вопросы. Все больше я вижу их не просто как инструменты, а как коллег — важно давать им четкие задачи, но также оставлять место для собственного «мыслительного процесса» модели.

Я смотрю в будущее EdTech с оптимизмом. Эти системы, безусловно, преобразят образование: личные репетиторы, мгновенная обратная связь, адаптивные курсы. Обучение становится персонализированным — и это меняет правила игры. Вот почему в ASRP мы переносим уроки, извлеченные из прототипов, в наши собственные продукты, включая **Arcanum12th** платформу. Там LLM-агенты уже поддерживают студентов с заданиями, тестами и интерактивными диалогами. Опыт с ADK стал основой: модульность, память и сценарии диалога были интегрированы в Arcanum12th.

Тем не менее, важно помнить, что человек остается в центре процесса. Экзамен всегда является тестом знаний и навыков, а агенты лишь помощники. Они расширяют возможности, но ответственность за результат по-прежнему лежит на нас.

### 10 уроков CTO из AI экзамена

Анализируя свой опыт, я выделил следующие уроки как CTO из моего собственного «AI экзамена».

[10 уроков CTO из AI&nbsp;экзамена](images/zqtmawnrghg-bnzjr7hzg/metadata.yaml)

*10 уроков CTO из AI&nbsp;экзамена*

1. **Делегируйте задачи через агентов.** Не пытайтесь упаковать всю логику в одного «суперагента» — такие системы часто рушатся под собственным весом из-за перегруженных инструкций. Команда специализированных агентов обеспечивает лучшую точность и масштабируемость. Разбейте проект на этапы и заверните отдельные функциональности в индивидуальные агенты.
2. **Проектируйте архитектуру с учетом токенов.** Ограничьте размер запросов и ответов (настройте `max_output_tokens`), и используйте состояние сессии и сервисы памяти, чтобы избежать отправки избыточного контекста модели. Это снижает вычислительные затраты и ускоряет систему.
3. **Используйте сильные стороны ADK.** Помимо `LlmAgent`, научитесь использовать `SequentialAgent` и других агентов рабочего процесса — они добавляют надежность и предсказуемость процессам. Преобразуйте агентов в AgentTools для гибкого взаимодействия, чтобы основной агент мог вызвать нужного «специалиста» в нужное время.
4. **Параллелизуйте независимые задачи.** Если цепочка имеет шаги, которые не зависят друг от друга, выполняйте их параллельно. ADK предлагает `ParallelAgent` для этого. Например, поиск информации и проверка ответов могут выполняться одновременно, экономя время без ущерба для качества.
5. **Отслеживайте сессию и состояние.** Храните важные данные (временные результаты, счетчики, ключи вывода) в `ctx.session.state`. Это делает реализацию более прозрачной и помогает агентам переключать контекст. Четко определите output\_key для передачи данных между агентами без ненужного дублирования.
6. **Добавьте обратную связь и валидацию.** Хороший агент дважды проверяет свою работу: я создал отдельного агента-рецензента, который обеспечивает качество перед доставкой окончательного результата. Это позволяет выявлять ошибки на ранней стадии и способствует итеративному улучшению (например, возвращая "неудачу" и запрашивая доработку).
7. **Логируйте и анализируйте.** Реализуйте обратные вызовы и логирование (например, **AgentOps**, **Phoenix**, или пользовательские решения). Понимание того, как агенты взаимодействуют и сколько ресурсов потребляется, имеет решающее значение для оптимизации и стабильности системы.
8. **Примите эксперименты.** Работа с ИИ — это непрерывный эксперимент. Модели могут удивлять вас, поэтому терпение и адаптивность имеют решающее значение. Даже неудачные попытки учат нас чему-то новому.
9. **Сотрудничество с ИИ — это новый стандарт.** Научитесь рассматривать LLM как "коллег": ставьте четкие задачи, проверяйте результаты и объединяйте идеи. Это меняет культуру разработки с чисто человеческой на гибридный подход "человек + ИИ".
10. **Будущее принадлежит обучению.** С философской точки зрения: инвестируйте в знания и обмен знаниями. Экзамен как проект — это не только урок для студентов, но и для разработчиков. Непрерывное обучение, готовность адаптироваться и способность обучать других — это то, что позволит нам идти в ногу с технологиями.

Я приглашаю всех, кто заинтересован в создании LLM-агентов, присоединиться к моему авторскому курсу. В нем я делюсь практическим опытом разработки, объясняю возможности Google ADK и демонстрирую, как применять описанные здесь техники на практике. Вместе мы научимся строить надежные системы!

### Источники

1. Набор инструментов для разработки агентов — агенты LLM — [ссылка](https://medium.com/google-cloud/agent-patterns-with-adk-1-agent-5-ways-58bff801c2d6).
2. Набор инструментов для разработки агентов — Последовательные агенты — [ссылка](https://medium.com/google-cloud/agent-patterns-with-adk-1-agent-5-ways-58bff801c2d6).
3. Шаблоны агентов с ADK (1 агент, 5 способов!) — [ссылка](https://medium.com/google-cloud/agent-patterns-with-adk-1-agent-5-ways-58bff801c2d6).
