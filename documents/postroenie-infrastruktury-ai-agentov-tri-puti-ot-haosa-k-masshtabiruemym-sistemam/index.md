# Building AI Agent Infrastructure: Three Paths from Chaos to Scalable Systems / Построение инфраструктуры AI-агентов: три пути от хаоса к масштабируемым системам

## EN

_Machine translation (Sonnet) from the Russian original. / Перевод (машинный, Sonnet) с русского оригинала._

Hello everyone! My name is **Mykhailo Kapustin**, I am Co-Founder & CTO of the transatlantic holding **ASRP** (Advanced Scientific Research Projects), an AI & Blockchain enthusiast. Work on this article was assisted by **Kyryl Zmiienko, Senior Artificial Intelligence Engineer (AI/ML), ASRP**, whose advice and technical vision played an important role in shaping the proposed solutions.

Recently ASRP was approached by a client who, over years of working in the German market, had developed an extensive set of internal tools — from libraries for processing **PDFs**, images, and data, to automation and analysis systems. Now their team is actively implementing **agentic technologies** and striving to make these tools available to agents — so that agents can use them as modules, combine them with one another, and independently build new chains of actions without developer involvement.

For a quick start, the client created one large **monorepository**, in which both agents and tools were placed. This approach allowed for quickly deploying an environment in which agents could **communicate with each other locally** and use the necessary tools directly from neighboring folders. When creating a new agent, the client simply copied the necessary tools into its directory, adapting the configuration to the task.

[Image](images/fkmqats3zf4hr8p6-av8g/metadata.yaml)

*Fig. 1. Original system architecture: agents and tools in a single monorepository*

For partners, the company installed this software **locally**, but a large-scale SaaS platform with a custom interface and centralized agent management was in the plans.

Over time it became clear that this approach does not scale.

2.

   There was no **single standard or registry of tools** where one could see which tools had already been implemented and which of them were worth connecting to an agent.

4.

   There was no **list of available agents** — each one lived in isolation.

6.

   The process of creating new agents required **constant copying of code**, which cluttered the repository.

8.

   There was no **version control for the tools**, which made it difficult to develop and maintain them further.

[Image](images/vh9ihfovaauih8q06cnnm/metadata.yaml)

*Fig. 2. Target architecture: centralized management of agents and tools*

After a detailed analysis of the source data and the structure of the project, I formulated a number of **recommendations for the further maintenance and scaling of the system**, and also identified three strategic lines of development. When choosing an architecture, it was important to take into account the specifics of the client's business — the need for local installations at partners, the future transition to a SaaS model, and ease of maintenance without dependencies between agents. The main goal was to create an infrastructure in which **agents and tools could be managed centrally**, while preserving **flexibility, versioning, and speed of implementation**.

**Three architectural lines of development for the project:**

2.

   **AgentOps-level infrastructure (MCP & A2A)** — agents become a distributed network of services interacting with one another via protocols, with centralized monitoring, versioning, and secure orchestration. This is a strategic enterprise solution for companies aiming for scale and long-term integration.

4.

   **A package manager and ecosystem of modular tools** — a system for managing dependencies and versions that ensures flexibility and cleanliness of the architecture without the need to transition to a distributed network. Suitable for companies that need order and control without a heavy DevOps stack.

6.

   **A local file-based solution with lazy loading (lazy import)** — a light and fast path toward stabilizing an existing monorepository. An automatic tool index and the presence of a manual manifest allow updates to be implemented quickly and prepare the system for further growth.

Now that the structure of possible solutions has been defined, we can move on to **analyzing their practical value**: what benefits each of the models gives to the business, what trade-offs it entails, and how to choose the optimal scenario for a particular level of product maturity.

#### AgentOps-level infrastructure (MCP & A2A)

If we consider the development of agentic systems strategically, then the highest level of maturity is the transition to **AgentOps-class infrastructure**, where agents work not as modules within a single monolith, but as **autonomous services that communicate with one another, connect tools, and develop independently**.

Such a transition is based on two key technologies: **MCP (Model Context Protocol)** and **A2A (Agent-to-Agent communication)**.

**MCP (Model Context Protocol)** is an open standard that allows language models (LLMs) and agents to connect to external data sources, tools, and APIs. It sets a unified format for communication between the agent and the tool: the agent knows which functions are available, how to call them, and how to receive the result.

For example, an agent responsible for analyzing PDF documents can, via MCP, call a tool for extracting text, pass the result to an agent engaged in semantic analysis, and then to an agent that creates a visualization — all without manual links between modules and without developer intervention.

**A2A (Agent-to-Agent communication)** is the next level.

If MCP allows an agent to use tools, then A2A gives **agents the ability to interact and collaborate with one another**. This means that one agent can delegate a task to another, build joint chains of actions, and even reach out to agents written on other frameworks.

Thanks to A2A, **integration between companies and systems** becomes possible — your agent can use, for example, an external financial agent from another organization or a third-party image-analysis module, simply by specifying a link and an interaction protocol.

For the client, this opens up entirely new possibilities:

  **There is no longer a need to store everything in one monolith.** The repository can be split into independent components — agents, tools, libraries. This reduces the risk of conflicts, simplifies updates, and makes the codebase transparent.

  **Separate teams can be hired** for specific agents or business directions. The team working on documents does not interfere with the team developing the analytical agent or integration modules. Each part of the product develops autonomously, yet remains connected by a common architecture.

  **It becomes easier to implement versioning of models and tools.** Now it is possible to record which model version is used in each agent, roll back to stable builds, and perform planned updates without the risk of "breaking" neighboring modules.

  **Readiness for scaling.** The system moves closer to a microservices architecture, where agents can be deployed independently, load can be balanced, and new components can be connected without stopping others.

[Image](images/yyzvvzajiu0azag7hwkck/metadata.yaml)

*AgentOps infrastructure unites agents and tools: agents connect to the MCP Registry for access to tools and interact with one another through A2A protocols, creating a living ecosystem.*

Yes, this solution requires investment: implementing DevOps practices, CI/CD processes, containerization, and orchestration systems.

But **AgentOps is an investment in resilience and manageability**, which allows a company to build not just a set of agents, but an **internal intelligent ecosystem**, where every agent knows who it is, with whom it can communicate, and which tools are available within the organization.

In the long-term perspective this means:

  transparent scaling without dependency on a monolith;

  easy integration with external services and other companies' agents;

  independent development of teams and directions without technical debt.

Thus, the **AgentOps**-level approach makes it possible to turn a set of disparate agents and tools into a manageable ecosystem, where every component interacts with others through the open MCP and A2A standards.

This is an architecture that provides scalability, team isolation, and version control — but requires a well-thought-out infrastructure and more time to implement.

For companies that are not yet ready to move to a fully distributed model, there is a lighter and more flexible option — creating a **package manager and modular ecosystem of tools**, where order, versioning, and structure are achieved without the need to move everything out into separate services.

More on that below.

#### Package manager and modular tools ecosystem

When a company has dozens of agents and hundreds of tools internally, simple file copying turns into a systemic pain point.
Every new agent requires its own set of tools — someone works with PDFs, someone with APIs or images — and eventually everyone starts duplicating the same modules, manually updating versions, and making sure nothing breaks. The repository gradually grows, and any edit to one tool drags along a cascade of problems for other agents.

To move from chaos to order, tools need to stop being seen as "files inside the repository" and start being treated as **packages** — independent modules with their own version, documentation, and lifecycle.
Instead of endless copying, tools can be moved out into separate **domain packages**, for example `pdf-toolset`, `image-processing`, `data-analysis`, and connected to agents through a corporate package manager — following the same principle developers use with `npm` or `PyPI`.

A configuration file appears next to each agent — `package.json` or `requirements.txt` — specifying all the project's dependencies: the necessary tools, SDKs, modules, and their versions.
Now, upon initialization, the agent pulls in the necessary components from the company's internal package registry. The agent's code remains clean — dependencies do not end up in Git, and the list is always transparent: any developer can see exactly which versions and tools are being used.

[Image](images/yvfdm-hzyjgfjo-cih0bp/metadata.yaml)

*A modular tools ecosystem provides each agent with its own list of dependencies and version control through an internal package manager.*

In practice, such a transition requires real engineering work.
Tools need to be moved out of the monorepository, grouped by domain, an internal package registry needs to be deployed, and the update process needs to be automated.
In addition, the agents themselves need to be adapted — **taught to correctly work with tools that are now connected as external packages**.
This will require updating configurations, environments, and CI/CD processes so that when the project starts, dependencies are pulled in automatically and in the required versions.
This is not a "cosmetic optimization," but an **architectural change** that requires attention to integration, testing, and documentation.

But the result is a qualitative step forward.
Agents become **independent and predictable**, tools gain version control, and the repository gains a clean, manageable structure.
From this point on, the monolith stops being a rigid constraint: agents are kept together only organizationally, but technically can already be moved out into separate repositories or even deployed as services in an A2A network.
This is a natural transitional stage from a monolith to a distributed architecture — more accessible and cheaper than full-fledged AgentOps, but at the same time creating all the necessary prerequisites for it.

For the business this means:

  the end of duplication and manual code updates;

  transparency of dependencies and version control;

  reduced risk of unpredictable breakage;

  and, most importantly — **architectural flexibility**, allowing the project to develop in stages, without stopping development or losing stability.

However, not every business needs such a deep restructuring right now.
Sometimes what matters is **quickly bringing order to an existing monolith**, without moving code out into external packages.

#### Global file registry and "lazy" tool loading

If the goal is to **simplify the structure and maintain the system's working state until the next architectural step**, the project can be temporarily stabilized using a **built-in file registry**.

This is not a full-fledged infrastructure, but rather a **neat way of organizing chaos**, which allows agents to interact with tools without copying and manual importing.

The essence of the approach: all tools are stored centrally in a single folder (for example, library/tools), and upon startup the system automatically scans this directory and builds an index (for example, tools_index.json) describing the available tools — their paths, versions, and types.

Agents refer to this index and load only the tools they actually need, which makes the system light and predictable.

[Image](images/lsoekofiv3tsduhocxjhx/metadata.yaml)

*A file registry is a quick, temporary solution that centralizes tools locally but does not provide full version control.*

This approach does not require CI/CD, a private registry, or a complex environment — everything works "out of the box" and is ideally suited for **local installations, pilot projects, and isolated environments**, where dozens of agents can coexist within a single project.

However, it has limitations:

2.

   Version control is minimal: updating a tool instantly affects all agents, and rollback is possible only manually.

4.

   For small systems this is not critical, but as the project grows it becomes increasingly difficult to maintain stability.

A filesystem registry is a **mature compromise**: a fast, transparent, and understandable way to centralize tools, which allows you to buy time and bring order to the code.

In the future, such a layer can easily transform into a full-fledged package registry or AgentOps infrastructure — without abrupt migrations or loss of stability.

#### Conclusion

Any agent ecosystem passes through three stages:

2.

   **Simplified chaos** — everything works, but on enthusiasm.

4.

   **Controlled order** — registries, versions, and dependencies appear.

6.

   **Intelligent infrastructure (AgentOps)** — where agents become services capable of interacting, scaling, and learning.

AgentOps is not a buzzword, but the natural culmination of a system's maturity.
It is the point at which architecture stops being a constraint and becomes an advantage.
Companies that move to this level gain not just manageable code — they create the foundation for an **AI ecosystem**, where agents grow together with the business.

[Image](images/vp5mselwmsh-zz6psrjrf/metadata.yaml)

*Pictured: Mykhailo Kapustin and Kyryl Zmiienko, the ASRP team. Berlin, Museum Island, Berlin Cathedral, August 23, 2025.*

## RU

Всем здравствуйте! Меня зовут **Mykhailo Kapustin**, я Co-Founder & CTO трансатлантического холдинга компаний **ASRP** (Advanced Scientific Research Projects), AI & Blockchain энтузиаст. В работе над этой статьёй мне помогал **Kyryl Zmiienko, Senior Artificial Intelligence Engineer (AI/ML) ASRP**, чьи советы и техническое видение сыграли важную роль при формировании предложенных решений.

Недавно к ASRP обратился клиент, который за годы работы на немецком рынке разработал обширный набор внутренних инструментов — от библиотек для обработки **PDF**, изображений и данных до систем автоматизации и анализа. Сейчас его команда активно внедряет **агентные технологии** и стремится сделать эти инструменты доступными для агентов — чтобы те могли использовать их как модули, комбинировать между собой и самостоятельно строить новые цепочки действий без участия разработчиков.

Для оперативного старта клиент создал один большой **монорепозиторий**, в котором разместил и агентов, и инструменты. Такой подход позволял быстро развернуть среду, где агенты могли **общаться между собой локально** и использовать нужные тулзы прямо из соседних папок. При создании нового агента клиент просто копировал нужные инструменты в его директорию, адаптируя конфигурацию под задачу.

[Image](images/fkmqats3zf4hr8p6-av8g/metadata.yaml)

*Рис. 1. Исходная архитектура системы: агенты и инструменты в одном монорепозитории*

Для партнёров компания устанавливала этот софт **локально**, но в планах была масштабная SaaS-платформа с кастомным интерфейсом и централизованным управлением агентами.

Со временем стало ясно, что такой подход не масштабируется.

2.

   Не существовало **единого стандарта или реестра инструментов**, где можно было бы увидеть, какие инструменты уже реализованы и какие из них стоит подключить агенту.

4.

   Не было **списка доступных агентов** — каждый жил изолированно.

6.

   Процесс создания новых агентов требовал **постоянного копирования кода**, что засоряло репозиторий.

8.

   Отсутствовал **контроль версий инструментов**, из-за чего сложно было развивать и поддерживать их дальше.

[Image](images/vh9ihfovaauih8q06cnnm/metadata.yaml)

*Рис. 2. Целевая архитектура: централизованное управление агентами и инструментами*

После детального анализа исходных данных и структуры проекта я сформировал ряд **рекомендаций по дальнейшему сопровождению и масштабированию системы**, а также выделил три стратегические линии развития. При выборе архитектуры важно было учитывать специфику бизнеса клиента — необходимость локальных установок у партнёров, будущий переход к SaaS-модели и простоту поддержки без зависимости между агентами. Основная цель заключалась в том, чтобы создать такую инфраструктуру, где **агенты и инструменты могли бы управляться централизованно**, сохранив при этом **гибкость, версионность и скорость внедрения**.

**Три архитектурные линии развития проекта:**

2.

   **Инфраструктура уровня AgentOps (MCP & A2A)** — агенты становятся распределённой сетью сервисов, взаимодействующих между собой по протоколам, с централизованным мониторингом, версионированием и безопасной оркестрацией. Это стратегическое enterprise-решение для компаний, нацеленных на масштаб и долгосрочную интеграцию.

4.

   **Пакетный менеджер и экосистема модульных тулзов** — система управления зависимостями и версиями, которая обеспечивает гибкость и чистоту архитектуры без необходимости перехода к распределённой сети. Подходит компаниям, которым нужен порядок и контроль без тяжёлого DevOps-стека.

6.

   **Локальное файловое решение с ленивой загрузкой (lazy import)** — лёгкий и быстрый путь к стабилизации существующего монорепозитория. Автоматический индекс инструментов и наличие ручного манифеста позволяют быстро внедрять обновления и подготовить систему к дальнейшему росту.

Теперь, когда структура возможных решений определена, можно перейти к **анализу их практической ценности**: какие выгоды каждая из моделей даёт бизнесу, какие компромиссы она влечёт, и как выбрать оптимальный сценарий под конкретный уровень зрелости продукта.

#### Инфраструктура уровня AgentOps (MCP & A2A)

Если рассматривать развитие агентных систем стратегически, то наивысший уровень зрелости — это переход к **инфраструктуре класса AgentOps,** где агенты работают не как модули внутри одного монолита, а как **автономные сервисы, которые общаются между собой, подключают инструменты и развиваются независимо**.

Такой переход основан на двух ключевых технологиях: **MCP (Model Context Protocol)** и **A2A (Agent-to-Agent communication)**.

**MCP (Model Context Protocol)** — это открытый стандарт, который позволяет языковым моделям (LLMs) и агентам подключаться к внешним источникам данных, инструментам и API. Он задаёт единый формат общения между агентом и инструментом: агент знает, какие функции доступны, как их вызывать и как получать результат.

Например, агент, отвечающий за анализ PDF-документов, может через MCP вызвать инструмент для извлечения текста, передать результат агенту, занимающемуся семантическим анализом, и далее агенту, который создаёт визуализацию — всё без ручных связей между модулями и без вмешательства разработчика.

**A2A (Agent-to-Agent communication)** — следующий уровень.

Если MCP позволяет агенту использовать инструменты, то A2A даёт возможность **агентам взаимодействовать и сотрудничать друг с другом**. Это значит, что один агент может делегировать задачу другому, выстраивать совместные цепочки действий и даже обращаться к агентам, написанным на других фреймворках.

Благодаря A2A становится возможна **интеграция между компаниями и системами** — ваш агент может использовать, например, внешнего финансового агента другой организации или сторонний модуль анализа изображений, просто указав ссылку и протокол взаимодействия.

Для клиента это открывает совершенно новые возможности:

  **Больше нет необходимости хранить всё в одном монолите.** Репозиторий можно разделить на независимые компоненты — агенты, инструменты, библиотеки. Это уменьшает риск конфликтов, упрощает обновления и делает кодовую базу прозрачной.

  **Можно нанимать отдельные команды** под конкретных агентов или направления бизнеса. Команда по работе с документами не мешает команде, развивающей аналитического агента или модули интеграции. Каждая часть продукта развивается автономно, но остаётся связанной общей архитектурой.

  **Легче внедрять версионность моделей и инструментов.** Теперь можно фиксировать, какая версия модели используется в каждом агенте, откатываться на стабильные сборки и планово обновлять без риска “сломать” соседние модули.

  **Готовность к масштабированию.** Система становится ближе к архитектуре микросервисов, где агенты можно разворачивать независимо, балансировать нагрузку и подключать новые компоненты без остановки других.

[Image](images/yyzvvzajiu0azag7hwkck/metadata.yaml)

*AgentOps-инфраструктура объединяет агентов и инструменты: агенты подключают MCP Registry для доступа к тулзам и взаимодействуют друг с другом через A2A-протоколы, создавая живую экосистему.*

Да, это решение требует инвестиций: внедрение DevOps-практик, CI/CD-процессов, контейнеризации и систем оркестрации.

Но **AgentOps — это инвестиция в устойчивость и управляемость**, которая позволяет компании выстраивать не просто набор агентов, а **внутреннюю интеллектуальную экосистему**, где каждый агент знает, кто он, с кем может общаться и какие инструменты доступны в организации.

В долгосрочной перспективе это означает:

  прозрачное масштабирование без зависимости от монолита;

  лёгкую интеграцию с внешними сервисами и агентами других компаний;

  независимое развитие команд и направлений без технического долга.

Таким образом, подход уровня **AgentOps** позволяет превратить набор разрозненных агентов и инструментов в управляемую экосистему, где каждый компонент взаимодействует с другими через открытые стандарты MCP и A2A.

Это архитектура, которая обеспечивает масштабируемость, изоляцию команд и контроль версий — но требует продуманной инфраструктуры и большего времени на внедрение.

Для компаний, которые пока не готовы переходить к полностью распределённой модели, существует более лёгкий и гибкий вариант — создание **пакетного менеджера и модульной экосистемы тулзов**, где порядок, версия и структура достигаются без необходимости выносить всё в отдельные сервисы.

О нём — далее.

#### Пакетный менеджер и модульная экосистема тулзов

Когда внутри компании десятки агентов и сотни инструментов, простое копирование файлов превращается в системную боль.
Каждый новый агент требует свой набор тулзов — кто-то работает с PDF, кто-то с API или изображениями — и в итоге все начинают дублировать одни и те же модули, вручную обновлять версии и следить, чтобы ничего не сломалось. Репозиторий постепенно разрастается, а любая правка в одном инструменте тянет за собой каскад проблем у других агентов.

Чтобы из хаоса перейти к порядку, инструменты нужно перестать рассматривать как «файлы внутри репозитория» и начать относиться к ним как к **пакетам** — самостоятельным модулям со своей версией, документацией и жизненным циклом.
Вместо бесконечного копирования можно вынести тулзы в отдельные **доменные пакеты**, например `pdf-toolset`, `image-processing`, `data-analysis`, и подключать их к агентам через корпоративный пакетный менеджер — по тому же принципу, как это делают разработчики с `npm` или `PyPI`.

Рядом с каждым агентом появляется конфигурационный файл — `package.json` или `requirements.txt`, — где указаны все зависимости проекта: нужные инструменты, SDK, модули и их версии.
Теперь агент при инициализации подтягивает нужные компоненты из внутреннего реестра пакетов компании. Код агента остаётся чистым — зависимости не попадают в Git, а список всегда прозрачен: любой разработчик видит, какие именно версии и инструменты используются.

[Image](images/yvfdm-hzyjgfjo-cih0bp/metadata.yaml)

*Модульная экосистема инструментов предоставляет каждому агенту собственный список зависимостей и контроль версий через внутренний пакетный менеджер.*

На практике такой переход требует реальной инженерной работы.
Инструменты нужно вынести из монорепозитория, сгруппировать по доменам, развернуть внутренний реестр пакетов и автоматизировать процесс обновлений.
Кроме того, необходимо адаптировать самих агентов — **научить их корректно работать с инструментами, которые теперь подключаются как внешние пакеты**.
Это потребует обновления конфигураций, окружений и CI/CD-процессов, чтобы при запуске проекта зависимости подтягивались автоматически и в нужных версиях.
Это не “косметическая оптимизация”, а **архитектурное изменение**, требующее внимания к интеграции, тестированию и документации.

Но результат — качественный шаг вперёд.
Агенты становятся **независимыми и предсказуемыми**, инструменты получают контроль версий, а репозиторий — чистую, управляемую структуру.
С этого момента монолит перестаёт быть жёстким ограничением: агенты хранятся вместе лишь организационно, но технически уже могут быть вынесены в отдельные репозитории или даже развёрнуты как сервисы в A2A-сети.
Это естественный переходный этап от монолита к распределённой архитектуре — более доступный и дешёвый, чем полноценный AgentOps, но при этом создающий все необходимые предпосылки для него.

Для бизнеса это означает:

  конец дублированию и ручному обновлению кода;

  прозрачность зависимостей и контроль версий;

  снижение риска непредсказуемых поломок;

  и главное — **архитектурную гибкость**, позволяющую развивать проект поэтапно, без остановки разработки и потери стабильности.

Однако не всем бизнесам нужна столь глубокая перестройка прямо сейчас.
Иногда важно **быстро навести порядок в существующем монолите**, не вынося код во внешние пакеты.

#### Глобальный файловый реестр и “ленивая” загрузка инструментов

Если цель — **упростить структуру и поддерживать рабочее состояние системы до следующего архитектурного шага**, можно временно стабилизировать проект с помощью **встроенного файлового реестра**.

Это не полноценная инфраструктура, а скорее **аккуратный способ организовать хаос**, который позволяет агентам взаимодействовать с инструментами без копирования и ручного импорта.

Суть подхода: все инструменты хранятся централизованно в одной папке (например, library/tools), а при запуске система автоматически сканирует этот каталог и формирует индекс (например, tools\_index.json) с описанием доступных тулзов — их путями, версиями и типами.

Агенты обращаются к этому индексу и подгружают только те инструменты, которые им действительно нужны, что делает систему лёгкой и предсказуемой.

[Image](images/lsoekofiv3tsduhocxjhx/metadata.yaml)

*Файловый реестр — это быстрое временное решение, которое централизует инструменты локально, но не обеспечивает полноценного контроля версий.*

Такой подход не требует CI/CD, приватного registry или сложного окружения — всё работает «из коробки» и идеально подходит для **локальных установок, пилотных проектов и изолированных сред**, где десятки агентов могут сосуществовать в одном проекте.

Однако у него есть ограничения:

2.

   Контроль версий минимальный: обновление инструмента мгновенно влияет на всех агентов, а откат возможен только вручную.

4.

   Для небольших систем это не критично, но по мере роста проекту всё труднее сохранять стабильность.

Filesystem-registry — это **зрелый компромисс**: быстрый, прозрачный и понятный способ централизовать инструменты, который позволяет выиграть время и упорядочить код.

В будущем такой слой легко трансформируется в полноценный реестр пакетов или AgentOps-инфраструктуру — без резких миграций и потери стабильности.

#### Вывод

Любая экосистема агентов проходит три стадии:

2.

   **Упрощённый хаос** — всё работает, но на энтузиазме.

4.

   **Контролируемый порядок** — появляются реестры, версии, зависимости.

6.

   **Интеллектуальная инфраструктура (AgentOps)** — где агенты становятся сервисами, способными взаимодействовать, масштабироваться и обучаться.

AgentOps — это не модный термин, а естественный финал зрелости системы.
Это точка, в которой архитектура перестаёт быть ограничением, а становится преимуществом.
Компании, которые переходят к этому уровню, получают не просто управляемость кода — они создают основу для **экосистемы ИИ**, где агенты растут вместе с бизнесом.

[Image](images/vp5mselwmsh-zz6psrjrf/metadata.yaml)

*На фото: Mykhailo Kapustin и Kyryl Zmiienko, команда ASRP. Berlin, Museum Island, Berlin Cathedral, August 23, 2025.*
