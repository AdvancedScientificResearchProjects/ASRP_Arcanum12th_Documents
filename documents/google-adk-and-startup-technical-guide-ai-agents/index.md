# Google ADK and “Startup Technical Guide: AI Agents”: how Google is redefining the way AI agents are built / Google ADK и «Startup Technical Guide: AI Agents»: как Google переопределяет способ создания AI-агентов

## EN

# Google ADK and “Startup Technical Guide: AI Agents”: how Google is redefining the way AI agents are built

When Google Cloud rolls out the *Startup Technical Guide: AI Agents*, it’s not just another piece of documentation — it’s a milestone. Why? Because while everyone’s buzzing about AI agents, there hasn’t really been a **coherent technical playbook**. Earlier this year, I’d already explored the topic and even wrote a Medium article about [**Google ADK** and integrating an AI agent into a custom UI](https://medium.com/@kapustinomm/how-to-integrate-google-adk-with-a-custom-interface-a-step-by-step-guide-with-examples-04f01ab501ca). But this new guide is a different beast — **64 pages** covering the journey from idea to production.

So, what sets it apart?\
First — **scope and depth**. Google clearly poured its internal expertise into describing everything — from architecture to **AgentOps** (operations and lifecycle management of agents in production).\
Second — **a focus on real-world reliability**: it walks you step by step through turning a prototype into a robust, monitored, and secure system.\
Third — **the ecosystem approach**: it shows how to combine **Vertex AI**, **Gemini**, **Agent Development Kit (ADK)**, and other tools into one cohesive workflow.

And the best part? These principles go beyond Google Cloud. They’re valuable for **any developer building LLM-based agents**, no matter which stack you use.

After reading the entire guide, I came away with **five key insights** — and that’s what this article is about.

#### Insight 1: AI Agents Aren’t Chatbots — They’re a New Paradigm of Working with AI

The main idea the guide hammers home from the very beginning is simple but profound: the *“ask–get an answer”*approach is fading away. AI agents represent the next step — we no longer give the model a question but a **complex goal**. The agent plans and executes multi-step actions on its own, using tools, APIs, and external data. Thomas Kurian, CEO of Google Cloud, aptly called the agentic workflow *“the next frontier,”* where AI can *“plan a product launch or resolve a supply-chain issue”* by autonomously completing all required steps.

![](images/new-paradigm-of-working-with-ai/original.png)

*New Paradigm of Working with AI*

That’s a massive shift from traditional narrow assistants. An agent isn’t a chatbot — it’s an **autonomous co-worker**capable of reasoning, making decisions, and taking action.

As a developer, I find that distinction crucial. Too often, we call any GPT script connected to an API an “AI agent.” But Google sets a higher bar: an agent should **adaptively pursue goals**, not just generate template responses. It’s genuinely a **paradigm shift**.

The guide literally calls this moment a *“turning point in software engineering,”* opening the door to automating tasks we couldn’t even approach before. And honestly, I felt that myself. The first time I built a basic agent that could search the web, calculate results, and write its own report, I realized I was building something far beyond a chatbot.

Now we have official confirmation — **agents are a new class of systems**. And they demand a new way of thinking.

#### **Insight 2: One LLM won’t cut it — you need the full stack of infrastructure and tools**

Google makes it clear: you can’t build a serious AI agent just by picking a large language model. You need **scalable infrastructure, data integration, and a well-structured architecture**. The guide even spells it out — building a production-grade agent takes far more than selecting an LLM. It then lays out the **core components** of any working agent: the model, a set of **tools** for actions, orchestration logic (like the ReAct pattern), contextual memory, and session storage mechanisms.

![](images/the-full-stack-of-infrastructure-and-tools/original.png)

*the full stack of infrastructure and tools*

As I was reading that section, I found myself nodding. I’ve been there. The first few attempts to build an “agent” often look like: *“let’s grab GPT-4, wire up a couple of APIs, done.”* But without solid architecture, it collapses fast. No memory? The agent forgets the context. No orchestration layer? It falls apart on complex multi-step tasks. Google’s ADK tries to fix this. It offers a framework with **context management, tool registration, containerized deployment, and built-in testing and monitoring**. In other words, it gives you a backbone so you don’t have to reinvent it.

One phrase really stuck with me: *“Automate workflows, not just conversations.”* It’s a subtle but powerful distinction. For a startup, a talking head isn’t enough. What matters is **workflow automation** — connecting to your APIs, operating on your data, and actually doing work that saves people time. The guide suggests building a *“secure product”* — an agent integrated into internal systems, which becomes your **competitive moat**. Competitors can copy your prompts, but not your infrastructure or proprietary data.

From a CTO’s perspective, that’s gold. Tie your agent to what makes your service unique — and it turns from a demo into an asset.

So here’s the takeaway: **the LLM is the brain**, but to function in the real world, it needs a **body**. Infrastructure, tools, orchestration — without those, your agent will either stay a prototype or crumble under the first real load.

#### **Insight 3: Grounding — teaching the agent to rely on knowledge, not imagination**

One of the favorite topics among LLM developers is how to deal with **hallucinations** and the model’s limited grasp of reality. Google’s answer: **Grounding**. The guide draws a clear line — *“Fine-tuning is not grounding.”* Training a model for a specific task doesn’t guarantee factual accuracy or up-to-date information. Grounding, on the other hand, *“connects the model to reliable, current data sources so that its responses remain factually correct.”* In other words, you anchor the agent to sources of truth.

In practice, that means **Retrieval-Augmented Generation (RAG)** — before generating a response, the agent performs a search or queries a knowledge base to retrieve relevant facts. The guide calls RAG the *first step toward bringing the agent down to Earth.* Then Google describes the evolution: from standard RAG → to **GraphRAG** (where relationships between data are represented as a knowledge graph) → and further to **Agentic RAG**, where the agent *actively seeks out information* rather than passively receiving context.

![](images/grounding-teaching-the-agent-to-rely-on-knowledge-not-imagination/original.png)

*Grounding — teaching the agent to rely on knowledge, not imagination*

A practical example: integrating with **Google Search**, where the model not only reads search results but also decides *when* a search step is needed and *how* to use what it finds.

That really struck me — Google is essentially moving toward agents as **proactive researchers**. They don’t blindly trust their inner “world model”; they test hypotheses, verify facts, and refine understanding. I remember our own experience: we once deployed a support agent, and without RAG, it started fabricating answers — enough to make the whole team facepalm. The takeaway? Even the smartest LLM needs to be grounded.

The guide reinforces that message and gives developers confidence that the best setup is a **combination of LLM + external knowledge index**. Google already offers tools for that — for instance, **Vertex AI includes a Check Grounding API** that measures how fact-based a response is.

The guide also touches on **multimodality** — supporting not only text but also images, tables, and audio. Google’s new **Gemini** model is fully multimodal, and in **Agentspace** (their low-code agent platform), they even mention *“synthesis of text, images, charts, and video.”*

That’s part of grounding, too: the ability to perceive the real world through multiple channels. My takeaway here — the next generation of agents will pull information from everywhere — documents, the web, even sensors — anything to avoid operating in the vacuum of their own “knowledge.”

#### **Insight 4: AgentOps — testing and monitoring instead of “let’s hope it works”**

The section on **AgentOps** hit me the hardest — it’s basically **MLOps for agents**. Google states it bluntly: most agents fail in production *not* because of bad models, but because no one does the “boring” operational work. The guide proposes a **four-layer evaluation framework**:

1.  **Component testing** — each tool and function is validated in isolation.
2.  **Reasoning trajectory review** — every step of the agent’s thought process is checked.
3.  **Outcome validation** — ensuring the final answers are correct and relevant.
4.  **Production monitoring** — continuous tracking once the agent is deployed.

I’ll admit, that part stung a little. Too often, we run a couple of manual tests, see it “kinda works,” and move on. But that’s no longer acceptable once your agent becomes part of a real product.

![](images/agentops-workflow-diagram/original.png)

*AgentOps workflow diagram*

Google puts it bluntly: moving from improvised **“vibe-testing”** to **systematic, automated, and reproducible evaluation**isn’t just good practice — it’s a **competitive advantage**. One line from the guide stood out to me:

> “Adopting a systematic evaluation framework is not just a best practice — it’s a competitive advantage.”

*Honestly, that quote deserves to hang above every startup desk building anything with AI.*

So what does this mean in practice? As an engineer, it means **rethinking how we build agents**. Adding more micro-tests — making sure the context is parsed correctly, functions are called as expected, nothing breaks when the model updates. It means **instrumenting the agent’s chain of thought**: the guide recommends logging every reasoning step and even running automated test scenarios to catch where the agent goes off track.

Thankfully, ADK already helps with that. It includes **step-level tracing and quality evaluation tools** (for instance, fact-consistency checks).

Another neat point — Google’s **Agent Starter Pack**. It’s a bundle of **Terraform templates, CI/CD configs, and scripts**that come preloaded with monitoring, testing, and deployment workflows. In short, Google is telling startups: stop reinventing the wheel. Use a framework where each new agent build automatically runs tests, validates responses, and enforces safety rules.

Someone on Reddit called it *“the opposite of move fast and break things.”* And they’re right. But honestly, after working with enterprise clients, I get it — it’s far better to bake in checks and sandboxes from day one than to explain later why your AI bot just broke something critical in production.

#### **Insight 5: Security and ethics — now a requirement, not an option**

The guide leaves no room for ambiguity: if you’re building a powerful AI agent, you’re also taking on **full responsibility for its safety, data protection, and ethical behavior**.

> “When you develop an agent, you bear the non-negotiable responsibility to make it safe, secure, and ethically aligned.”

That’s not just PR talk. The document lays out, in concrete terms, the kinds of risks you’ll face — from models generating toxic content to data leaks and prompt-injection attacks — and what you should do about them.

![](images/security-and-ethics-now-mandatory-not-optional/original.png)

*Security and ethics: now mandatory, not optional*

Reading this section, I couldn’t help but think: they’re right. We’re effectively releasing **autonomous systems into the wild**. And we’ve all seen what can happen — jailbreak attempts on ChatGPT, bots behaving unpredictably, or users exploiting loopholes. That might fly in a research sandbox, but not in production.

Google’s proposed approach is **defense-in-depth**, or multilayered security:

1.  **Design with guardrails** — build safety into the agent itself: contextual filters, tool-use restrictions, and the principle of least privilege.
2.  **Infrastructure isolation** — run agents in controlled environments, apply IAM roles, and make sure a compromised agent can’t harm systems beyond its sandbox.
3.  **Monitoring and auditing** — log everything (ADK provides detailed step tracing), store logs in BigQuery, and configure alerts.
4.  **Guardrails at runtime** — automatically screen inputs and outputs for unsafe content or injection attempts.

What impressed me most was how far Google went with **automation**. The guide mentions that the **Agent Starter Pack**integrates **injection-attack tests directly into the CI/CD pipeline**. Every time you push an update, it automatically scans for new vulnerabilities or regressions in safety. That’s a mindset shift — security not as an afterthought but as part of the build.

This “secure-by-design” attitude is new territory for many developers working on agentic systems. But you can feel Google trying to **set a standard** here. And honestly, as an engineer, I’m all for it. Fewer horror stories, fewer “we meant well” AI launches that accidentally leak data or behave in ethically questionable ways.

The guide also references **Google’s Secure AI Framework (SAIF)** — an internal policy for building AI responsibly. That’s a strong signal: the big players are codifying safety practices, and it’s on the rest of us to follow suit.

There was a time when we could say, *“Let’s just ship the agent and see what happens.”*\
That time’s over. Security, privacy, and compliance aren’t optional anymore — they’re the **checklist you start with**, not the one you add later.

**Conclusion**

After reading the guide carefully, I couldn’t shake the feeling that I was holding an attempt to **set a new industry standard**. Google has done an impressive job of structuring what the past few years of experimentation have taught us — moving from early agent prototypes to mature, managed systems. The message I took away was this: *“The path from prototype to production is disciplined engineering.”* Spontaneous experiments are great for demos, but the future belongs to **structured design** — clear architecture, continuous grounding with real data, automated testing of each reasoning step, and rigorous attention to safety.

Why is this guide more than just documentation? Because it **establishes a shared language and framework** for everyone building AI agents. Remember when “DevOps” first appeared, along with a set of practices that are now inseparable from serious software development? It feels like we’re witnessing the birth of something similar for agents — call it **AgentOps**. And it’s quite possible that a year or two from now, questions like *“Did you check your agent for hallucinations?”* or *“Do you log its reasoning chain?”* will become as routine as asking for test coverage in a code review.

Personally, I plan to treat this guide as both a **checklist and a field manual**. Some parts confirmed what I already suspected (like the importance of RAG and memory), while others saved me from painful lessons (for instance, setting up CI for agents and limiting tool permissions from day one).

We still have a long road ahead to refine these new norms — but it’s great to have a **starting point from Google itself**. A disciplined approach to building agents might well become the edge that allows startups to stand out — and, more importantly, the reason users can finally trust AI systems.

The new standard is here — the rest is up to us.

**P.S.** If you want to dig deeper, I highly recommend reading the original document — it’s freely available and packed with diagrams, examples, and practical insights: [Startup Technical Guide: AI Agents (Google Cloud)](https://services.google.com/fh/files/misc/startup_technical_guide_ai_agents_final.pdf)

It’s a *must-read* for anyone who wants to build something **reliable and scalable**, not just play around with GPT.\
Good luck — and may your agents bring value, not trouble!

## RU

# Google ADK и «Startup Technical Guide: AI Agents»: как Google переопределяет способ создания AI-агентов

Когда Google Cloud запускает *Техническое руководство для стартапов: ИИ-агенты* это не просто еще один документ — это веха. Почему? Потому что, пока все обсуждают ИИ-агентов, на самом деле не было **согласованной технической методологии**. В начале этого года я уже исследовал эту тему и даже написал статью на Medium о [**Google ADK** и интеграция ИИ-агента в пользовательский интерфейс](https://medium.com/@kapustinomm/how-to-integrate-google-adk-with-a-custom-interface-a-step-by-step-guide-with-examples-04f01ab501ca) Но это новое руководство — это совершенно другой зверь — **64 страницы** охватывающие путь от идеи до производства.

Итак, чем оно отличается?\
Во-первых — **объем и глубина**. Google явно вложил свои внутренние знания в описание всего — от архитектуры до **AgentOps** (операции и управление жизненным циклом агентов в производстве).\
Во-вторых — **акцент на надежности в реальном мире**: оно шаг за шагом проводит вас через превращение прототипа в надежную, контролируемую и безопасную систему.\
В-третьих — **экосистемный подход**: оно показывает, как объединить **Vertex AI**, **Gemini**, **Набор инструментов для разработки агентов (ADK)**, и другие инструменты в один целостный рабочий процесс.

И лучшая часть? Эти принципы выходят за рамки Google Cloud. Они ценны для **любого разработчика, создающего агентов на основе LLM**, независимо от того, какой стек вы используете.

После прочтения всего руководства я пришел к **пяти ключевым выводам** — и именно об этом эта статья.

#### Вывод 1: AI-агенты не являются чат-ботами — это новая парадигма работы с AI

Основная идея, которую руководство подчеркивает с самого начала, проста, но глубока: *подход*«спросить — получить ответ» **исчезает. AI-агенты представляют собой следующий шаг — мы больше не задаем модели вопрос, а ставим** сложную цель *. Агент планирует и выполняет многоступенчатые действия самостоятельно, используя инструменты, API и внешние данные. Томас Курьян, генеральный директор Google Cloud, метко назвал агентский рабочий процесс* «следующей границей», *где AI может* «планировать запуск продукта или решать проблемы с цепочкой поставок»

![](images/new-paradigm-of-working-with-ai/original.png)

*автономно выполняя все необходимые шаги.*

Новая парадигма работы с AI **Это огромный сдвиг от традиционных узких помощников. Агент не является чат-ботом — это** автономный сотрудник

способный рассуждать, принимать решения и действовать. **Как разработчик, я считаю это различие важным. Слишком часто мы называем любой скрипт GPT, подключенный к API, «AI-агентом». Но Google устанавливает более высокую планку: агент должен** адаптивно преследовать цели **, а не просто генерировать шаблонные ответы. Это действительно является**.

Гид буквально называет этот момент *«переломным моментом в программной инженерии»,* открывающим двери для автоматизации задач, к которым мы даже не могли подойти раньше. И честно говоря, я сам это почувствовал. В первый раз, когда я создал базового агента, который мог искать в интернете, вычислять результаты и писать свой собственный отчет, я понял, что создаю нечто гораздо большее, чем чат-бот.

Теперь у нас есть официальное подтверждение — **агенты являются новым классом систем** И они требуют нового подхода к мышлению.

#### **Инсайт 2: Один LLM не справится — вам нужен полный стек инфраструктуры и инструментов**

Google ясно дает понять: вы не можете построить серьезного AI-агента, просто выбрав большую языковую модель. Вам нужны **масштабируемая инфраструктура, интеграция данных и хорошо структурированная архитектура** Гид даже разъясняет это — создание агента производственного уровня требует гораздо больше, чем выбор LLM. Затем он излагает **основные компоненты** любого работающего агента: модель, набор **инструментов** для действий, логика оркестрации (например, паттерн ReAct), контекстная память и механизмы хранения сессий.

![](images/the-full-stack-of-infrastructure-and-tools/original.png)

*полный стек инфраструктуры и инструментов*

Когда я читал этот раздел, я кивал головой. Я был там. Первые несколько попыток создать «агента» часто выглядят так: *«давайте возьмем GPT-4, подключим пару API, готово».* Но без надежной архитектуры это быстро рушится. Нет памяти? Агент забывает контекст. Нет слоя оркестрации? Он разваливается на сложных многошаговых задачах. ADK Google пытается это исправить. Он предлагает структуру с **управлением контекстом, регистрацией инструментов, контейнеризированным развертыванием и встроенным тестированием и мониторингом** Другими словами, он дает вам основу, чтобы вам не пришлось изобретать ее заново.

Одна фраза действительно запомнилась мне: *«Автоматизируйте рабочие процессы, а не только разговоры».* Это тонкое, но мощное различие. Для стартапа говорящая голова недостаточна. Важно **автоматизация рабочих процессов** — подключение к вашим API, работа с вашими данными и фактическое выполнение работы, которая экономит время людям. Гид предлагает построить *“безопасный продукт”* — агент, интегрированный во внутренние системы, который становится вашим **конкурентным преимуществом**. Конкуренты могут копировать ваши подсказки, но не вашу инфраструктуру или собственные данные.

С точки зрения технического директора, это золото. Привяжите вашего агента к тому, что делает вашу услугу уникальной — и он превратится из демонстрации в актив.

Итак, вот вывод: **LLM — это мозг**, но для функционирования в реальном мире ему нужно **тело**. Инфраструктура, инструменты, оркестрация — без них ваш агент останется прототипом или рухнет под первым реальным нагрузкой.

#### **Инсайт 3: Привязка — обучение агента полагаться на знания, а не на воображение**

Одна из любимых тем среди разработчиков LLM — это как справляться с **галлюцинациями** и ограниченным пониманием реальности моделью. Ответ Google: **Привязка**. Руководство проводит четкую границу — *“Тонкая настройка не является привязкой.”* Обучение модели для конкретной задачи не гарантирует фактической точности или актуальной информации. Привязка, с другой стороны, *“соединяет модель с надежными, актуальными источниками данных, чтобы ее ответы оставались фактически правильными.”* Другими словами, вы привязываете агента к источникам истины.

На практике это означает **Генерация с дополнением извлечения (RAG)** — перед тем как сгенерировать ответ, агент выполняет поиск или запрашивает базу знаний для извлечения соответствующих фактов. Руководство называет RAG *первым шагом к тому, чтобы привести агента на Землю.* Затем Google описывает эволюцию: от стандартного RAG → к **GraphRAG** (где отношения между данными представлены в виде графа знаний) → и далее к **Agentic RAG** где агент *активно ищет информацию* вместо того, чтобы пассивно получать контекст.

![](images/grounding-teaching-the-agent-to-rely-on-knowledge-not-imagination/original.png)

*Граундирование — обучение агента полагаться на знания, а не на воображение*

Практический пример: интеграция с **Google Search** где модель не только читает результаты поиска, но и решает *когда* необходим шаг поиска и *как* использовать то, что она находит.

Это действительно поразило меня — Google по сути движется к агентам как **проактивным исследователям**. Они не слепо доверяют своей внутренней “модели мира”; они тестируют гипотезы, проверяют факты и уточняют понимание. Я помню наш собственный опыт: мы однажды развернули агент поддержки, и без RAG он начал фабриковать ответы — достаточно, чтобы вся команда facepalm. Вывод? Даже самый умный LLM должен быть основан на фактах.

Руководство подчеркивает это сообщение и дает разработчикам уверенность в том, что лучшая настройка — это **комбинация LLM + внешний индекс знаний**. Google уже предлагает инструменты для этого — например, **Vertex AI включает API проверки граундирования** который измеряет, насколько основанным на фактах является ответ.

Руководство также касается **мультимодальности** — поддержки не только текста, но и изображений, таблиц и аудио. Новый Google **Близнецы** модель полностью мультимодальна, и в **Агентское пространство** (их платформа для агентов с низким кодом), они даже упоминают *“синтез текста, изображений, графиков и видео.”*

Это тоже часть обоснования: способность воспринимать реальный мир через несколько каналов. Мой вывод здесь — поколение агентов следующего поколения будет извлекать информацию отовсюду — документы, веб, даже датчики — всё, чтобы избежать работы в вакууме собственного “знания.”

#### **Инсайт 4: AgentOps — тестирование и мониторинг вместо “давайте надеяться, что это сработает”**

Раздел о **AgentOps** ударил меня сильнее всего — это в основном **MLOps для агентов**. Google говорит это прямо: большинство агентов терпят неудачу в производстве *не* из-за плохих моделей, а потому что никто не выполняет “скучную” операционную работу. Руководство предлагает **четырехуровневую оценочную структуру**:

1.  **Тестирование компонентов** — каждый инструмент и функция проверяются в изоляции.
2.  **Обзор траектории рассуждений** — каждый шаг мыслительного процесса агента проверяется.
3.  **Валидация результатов** — обеспечение того, чтобы окончательные ответы были правильными и актуальными.
4.  **Мониторинг производства** — непрерывное отслеживание после развертывания агента.

Признаюсь, эта часть немного задела. Слишком часто мы проводим пару ручных тестов, видим, что “вроде работает,” и продолжаем. Но это больше не приемлемо, как только ваш агент становится частью реального продукта.

![](images/agentops-workflow-diagram/original.png)

*Диаграмма рабочего процесса AgentOps*

Google говорит прямо: переход от импровизированного **“тестирования атмосферы”** к **систематической, автоматизированной и воспроизводимой оценке**— это не просто хорошая практика — это **конкурентное преимущество**. Одна строка из руководства выделялась для меня:

> “Принятие систематической оценки не просто лучшая практика — это конкурентное преимущество.”

*Честно говоря, эта цитата заслуживает того, чтобы висеть над каждым столом стартапа, который строит что-то с ИИ.*

Так что это значит на практике? Как инженеру, это значит **переосмыслить, как мы строим агентов**. Добавление большего количества микро-тестов — убедиться, что контекст правильно анализируется, функции вызываются как ожидалось, ничего не ломается, когда модель обновляется. Это значит **инструментировать цепочку размышлений агента**: руководство рекомендует записывать каждый шаг рассуждения и даже запускать автоматизированные тестовые сценарии, чтобы поймать, где агент сбивается с пути.

К счастью, ADK уже помогает с этим. Он включает **инструменты трассировки на уровне шагов и оценки качества** (например, проверки фактической согласованности).

Еще один интересный момент — “Пакет стартера агента” Google. **Это набор** шаблонов Terraform, конфигураций CI/CD и скриптов **которые поставляются с предустановленными рабочими процессами мониторинга, тестирования и развертывания. Короче говоря, Google говорит стартапам: перестаньте изобретать колесо. Используйте фреймворк, где каждое новое создание агента автоматически запускает тесты, проверяет ответы и обеспечивает соблюдение правил безопасности.** Кто-то на Reddit назвал это

“противоположностью движению быстро и ломать вещи.” *И они правы. Но честно говоря, после работы с корпоративными клиентами, я понимаю это — гораздо лучше встроить проверки и песочницы с первого дня, чем объяснять позже, почему ваш ИИ-бот только что сломал что-то критически важное в производстве.*

#### **Инсайт 5: Безопасность и этика — теперь требование, а не вариант**

Руководство не оставляет места для двусмысленности: если вы создаете мощного ИИ-агента, вы также берете на себя **полную ответственность за его безопасность, защиту данных и этическое поведение**.

> «Когда вы разрабатываете агента, вы несете не подлежащую обсуждению ответственность за то, чтобы сделать его безопасным, защищенным и этически согласованным.»

Это не просто PR-слова. Документ излагает, в конкретных терминах, виды рисков, с которыми вы столкнетесь — от моделей, генерирующих токсичный контент, до утечек данных и атак с инъекциями команд — и что вы должны с этим делать.

![](images/security-and-ethics-now-mandatory-not-optional/original.png)

*Безопасность и этика: теперь обязательно, а не опционально*

Читая этот раздел, я не мог не подумать: они правы. Мы фактически выпускаем **автономные системы в дикой природе**. И мы все видели, что может произойти — попытки взлома ChatGPT, боты, ведающие себя непредсказуемо, или пользователи, использующие лазейки. Это может сработать в исследовательском песочнице, но не в производстве.

Предложенный Google подход это **защита в глубину**, или многослойная безопасность:

1.  **Проектируйте с ограничениями** — встраивайте безопасность в самого агента: контекстные фильтры, ограничения на использование инструментов и принцип наименьших привилегий.
2.  **Изоляция инфраструктуры** — запускайте агентов в контролируемых средах, применяйте роли IAM и убедитесь, что скомпрометированный агент не может нанести вред системам за пределами своего песочницы.
3.  **Мониторинг и аудит** — логируйте все (ADK предоставляет подробное отслеживание шагов), храните логи в BigQuery и настраивайте оповещения.
4.  **Ограничения во время выполнения** — автоматически проверяйте входные и выходные данные на наличие небезопасного контента или попыток инъекций.

Больше всего меня впечатлило, насколько далеко Google зашел с **автоматизацией**. Руководство упоминает, что **Пакет для старта агента** интегрирует **тесты на атаки с инъекциями непосредственно в CI/CD пайплайн** Каждый раз, когда вы отправляете обновление, он автоматически сканирует на наличие новых уязвимостей или регрессий в безопасности. Это изменение мышления — безопасность не как второстепенный вопрос, а как часть сборки.

Это отношение «безопасность по дизайну» является новой территорией для многих разработчиков, работающих над агентными системами. Но вы можете почувствовать, как Google пытается **установить стандарт** здесь. И честно говоря, как инженер, я за это. Меньше ужасных историй, меньше «мы имели в виду хорошее» запусков ИИ, которые случайно утечка данных или ведут себя сомнительным образом с этической точки зрения.

Руководство также ссылается на **Безопасную ИИ-рамку Google (SAIF)** — внутренняя политика по ответственному созданию ИИ. Это сильный сигнал: крупные игроки кодифицируют практики безопасности, и на нас остальных следовать их примеру.

Было время, когда мы могли сказать, *«Давайте просто выпустим агента и посмотрим, что произойдет.»*\
Это время прошло. Безопасность, конфиденциальность и соблюдение норм больше не являются необязательными — это **контрольный список, с которого вы начинаете**, а не тот, который вы добавляете позже.

**Заключение**

После внимательного прочтения руководства, я не мог избавиться от чувства, что держу в руках попытку **установить новый отраслевой стандарт**. Google проделал впечатляющую работу по структурированию того, чему нас научили последние несколько лет экспериментов — переход от ранних прототипов агентов к зрелым, управляемым системам. Сообщение, которое я вынес, было таким: *«Путь от прототипа к производству — это дисциплинированная инженерия.»* Спонтанные эксперименты хороши для демонстраций, но будущее принадлежит **структурированному дизайну** — четкая архитектура, непрерывная привязка к реальным данным, автоматизированное тестирование каждого шага рассуждения и строгая внимательность к безопасности.

Почему это руководство больше, чем просто документация? Потому что оно **устанавливает общий язык и рамки** для всех, кто создает ИИ-агентов. Помните, когда «DevOps» впервые появился, вместе с набором практик, которые теперь неотделимы от серьезной разработки программного обеспечения? Кажется, мы становимся свидетелями рождения чего-то подобного для агентов — назовите это **AgentOps**. И вполне возможно, что через год или два вопросы вроде *“Проверяли ли вы своего агента на галлюцинации?”* или *“Записываете ли вы его цепочку рассуждений?”* станут такими же обычными, как запрос на покрытие тестами при ревью кода.

Лично я планирую рассматривать этот гид как и **контрольный список, и полевой справочник**. Некоторые части подтвердили то, что я уже подозревал (например, важность RAG и памяти), в то время как другие избавили меня от болезненных уроков (например, настройка CI для агентов и ограничение разрешений инструментов с первого дня).

У нас все еще долгий путь вперед, чтобы уточнить эти новые нормы — но здорово иметь **отправную точку от самого Google**. Дисциплинированный подход к созданию агентов может стать тем самым преимуществом, которое позволит стартапам выделиться — и, что более важно, причиной, по которой пользователи наконец смогут доверять системам ИИ.

Новый стандарт здесь — остальное зависит от нас.

**P.S.** Если вы хотите углубиться, я настоятельно рекомендую прочитать оригинальный документ — он доступен бесплатно и полон диаграмм, примеров и практических идей: [Технический гид для стартапов: ИИ-агенты (Google Cloud)](https://services.google.com/fh/files/misc/startup_technical_guide_ai_agents_final.pdf)

Это *обязательное чтение* для всех, кто хочет создать что-то **надежное и масштабируемое**, а не просто играть с GPT.\
Удачи — и пусть ваши агенты приносят ценность, а не проблемы!
