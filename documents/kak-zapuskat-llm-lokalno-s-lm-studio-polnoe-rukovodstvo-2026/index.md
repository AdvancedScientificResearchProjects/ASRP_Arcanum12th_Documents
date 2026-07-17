# How to Run LLMs Locally with LM Studio: Complete Guide 2026 / Как запускать LLM локально с LM Studio: Полное руководство 2026

## EN

# How to Run LLMs Locally with LM Studio: Complete Guide 2026

> **Series:** Local LLM: Path to Independence from Corporations **Status:** Draft (work in progress) **Date:** 2026-02-28 **Tags:** \#lm-studio \#local-ai \#llm \#infrastructure \#developer-tools

## Run Large Language Models Offline on Your Computer — No API Keys, No Cloud Dependencies, Complete Privacy

------------------------------------------------------------------------

My name is Mykhailo Kapustin, and I am Co-Founder & CTO at Advanced Scientific Research Projects (ASRP). Over the past decade, I've worked across the full technology stack — from frontend and backend to DevOps and AI/ML infrastructure. Recently, I've been on a mission: **build a fully local AI stack that doesn't depend on corporate APIs**.

This article is part of my ongoing exploration of local LLM infrastructure. After experimenting with Ollama, Claude Code, and various open-source tools, I turned my attention to **LM Studio** — a desktop application that promises to combine ease-of-use with powerful local inference.

**Why LM Studio matters:** In my journey toward digital independence, I've learned that convenience often comes at the cost of control. Cloud-based LLMs are easy to use, but you're always dependent on someone else's infrastructure, pricing, and policies. Local LLMs give you control, but traditionally required deep technical expertise to set up and maintain.

LM Studio attempts to bridge this gap. But does it deliver? Let's dive deep.

------------------------------------------------------------------------

## What is LM Studio?

**LM Studio** is a desktop application for running large language models (LLMs) locally and privately. It provides a user-friendly GUI (plus CLI and API access) for downloading, loading, and interacting with open-source LLMs on your own hardware.

*LM Studio chat interface showing model selection, system messages, and streaming outputs. Source: LM Studio Docs*

### Core Capabilities

LM Studio's feature set is comprehensive:

- **Integrated model management** — Search and download models directly from Hugging Face

- **Chat and completion interfaces** — With structured output support

- **Embeddings generation** — For RAG and semantic search applications

- **Tool calls support** — MCP (Model Context Protocol) agents integration

- **RAG capabilities** — Chat with your documents

- **Vision-capable models** — Via Apple's MLX engine on M1/M2/M3 Macs

- **Developer SDKs** — TypeScript and Python packages

- **OpenAI-compatible REST endpoints** — Easy integration into existing scripts and applications

### What Makes It Different

In practice, LM Studio combines three layers that are often separate in other tools:

**LM Studio Three-Layer Architecture:**

|  |  |  |
|----|----|----|
| Layer | Components | Purpose |
| **Layer 3: User Interface** | Desktop GUI (Windows, macOS, Linux), CLI (lms), Themes, split-view chat, export | User interaction and control |
| **Layer 2: API & SDK** | OpenAI-compatible REST endpoints, TypeScript SDK (@lmstudio/sdk), Python SDK (lmstudio) | Programmatic access and integration |
| **Layer 1: Inference Engine** | llama.cpp (GGUF/GGML), Apple MLX engine, GPU offloading (NVIDIA RTX), Continuous batching | Model execution and optimization |

*LM Studio stack architecture visualization*

For developers like me building production systems at ASRP, this integrated approach is appealing. You get a polished UI for experimentation, CLI for automation, and APIs for integration — all backed by optimized inference engines.

------------------------------------------------------------------------

## Technical Architecture

Under the hood, LM Studio uses battle-tested open-source inference libraries. Understanding the architecture helps you make informed decisions about when and how to use it.

### Inference Engines

**Windows and Linux:** LM Studio leverages the **llama.cpp** engine with GGUF/GGML model formats. This is the same engine powering many other local LLM tools, which means:

- Mature, well-optimized codebase

- Broad model compatibility

- Active community and frequent updates

- Support for quantization (4-bit GGUF, AWQ, etc.)

**Apple Silicon (M1/M2/M3):** LM Studio also supports **Apple's MLX engine**, which combines:

- `mlx-lm` for text models

- `mlx-vlm` for vision-capable models

The MLX engine is specifically optimized for Apple Silicon, providing fast vision-input handling that llama.cpp doesn't match on Macs.

### The Headless Daemon (llmster)

A key architectural decision in LM Studio v0.4+ is the **headless daemon** called `llmster`. This decouples the GUI from inference:

**Architecture Flow:**

    Desktop App (GUI)
    │
    │ HTTP API
    ▼
    llmster daemon (Inference Engine)
    │
    ▼
    Models in Memory / GPU

**In one line:**

    Desktop App (GUI) → HTTP API → llmster daemon → Models in Memory/GPU

**Why this matters:** The daemon architecture allows LM Studio to run "in the background" on a server or CI pipeline, exposing a REST API even without the GUI. This is crucial for production deployments where you want headless operation.

From my experience building agent infrastructure at ASRP, this separation of concerns is the right architectural pattern. It means you can:

1.  Use the GUI for experimentation and model selection

2.  Run the daemon on a server for production inference

3.  Switch between them seamlessly using the same API

### GPU Offloading

LM Studio supports GPU offloading with NVIDIA RTX GPUs to accelerate large models. The interface provides a "GPU offloading" slider to balance CPU/GPU usage.

**Real-world impact:** An NVIDIA blog highlighted that LM Studio's GPU offloading can turn an unusably slow (2.1 tokens/s) run of Gemini 2-27B into interactive speed by offloading layers to the GPU.

In practice, this means:

- 20B parameter models can run on a 24GB GPU via offloading

- Quantized models (4-bit GGUF) achieve similar quality to FP16 at far smaller memory cost

- You can run as many models "as your hardware can support"

### System Requirements

Based on official documentation:

|  |  |
|----|----|
| Component | Requirement |
| **OS** | macOS (Apple Silicon), Windows (x64/ARM with AVX2), Linux (x64/ARM64) |
| **CPU** | AVX2 support (x64) or Apple Silicon |
| **RAM** | 16GB+ recommended |
| **GPU** | Optional, 4GB+ VRAM recommended for NVIDIA RTX |
| **Storage** | Depends on model sizes (typically 4-40GB per model) |

**Important:** LM Studio runs entirely offline by default — no data is sent to external servers. This is critical for privacy-sensitive applications and enterprise deployments.

------------------------------------------------------------------------

## Practical Usage

Let me walk you through how I use LM Studio in my workflow at ASRP.

### Installation

**Step 1: Download LM Studio**

Visit [lmstudio.ai](https://lmstudio.ai/) and download the appropriate version for your OS.

*LM Studio getting started screen. Download and install for your operating system. Source: LM Studio Docs*

**Step 2: Install the CLI**

The CLI (`lms`) provides terminal access to LM Studio functionality:

    # On macOS/Linux
    curl -fsSL https://lmstudio.ai/cli/install.sh | bash

# `Or via npm`

`npm install -g @lmstudio/sdk`

# `Or via pip (Python SDK)`

`pip install lmstudio`\

**Step 3: Download a Model**

LM Studio has an integrated model browser. You can search and download models directly from Hugging Face:

    # Using CLI
    lms get qwen3-coder

# `Or through the GUI: Search → Select → Download`

*LM Studio model browser showing search and download from Hugging Face. Source: LM Studio Docs*

### Basic CLI Commands

Here are the commands I use most frequently:

    # Start a chat session
    lms chat

# `Get model information`

`lms get <model-name>`

# `List downloaded models`

`lms list`

# `Run headless server`

`lms serve`

# `Check system resources`

`lms status`\

### API Integration

One of LM Studio's strengths is its OpenAI-compatible API. Here's how I integrate it into Python projects:

    from openai import OpenAI

# `Configure client to use LM Studio's local endpoint`

`client = OpenAI(`\
`base_url="http://localhost:1234/v1",`\
`api_key="lm-studio" # API key is not validated locally`\
`)`

# `Chat completion`

`response = client.chat.completions.create(`\
`model="qwen3-coder",`\
`messages=[`\
`{"role": "system", "content": "You are a helpful coding assistant."},`\
`{"role": "user", "content": "Write a Python function to calculate fibonacci"}`\
`],`\
`stream=True`\
`)`

`for chunk in response:`\
`if chunk.choices[0].delta.content:`\
`print(chunk.choices[0].delta.content, end="")`\

**TypeScript SDK example:**

    import { LMStudio } from "@lmstudio/sdk";

`const lms = new LMStudio("ws://localhost:1234");`

`const model = await lms.llm.load("qwen3-coder");`

`const result = await model.complete({`\
`prompt: "Explain quantum computing in simple terms",`\
`maxTokens: 500`\
`});`

`console.log(result.content);`\

### Headless Server Mode

For production deployments, I run LM Studio in headless mode:

    # Start the daemon
    lms serve --port 1234

# `Or run as a background service`

`nohup lms serve > lmstudio.log 2>&1 &`\

This exposes the REST API without the GUI, perfect for:

- Docker containers

- CI/CD pipelines

- Server deployments

- Agent infrastructure

------------------------------------------------------------------------

## Comparison with Competitors

During my research for ASRP's local AI stack, I evaluated several alternatives. Here's how LM Studio compares:

### Feature Comparison Matrix

#### Core Features

|  |  |  |  |  |
|----|----|----|----|----|
| Feature | LM Studio | Ollama | Open WebUI | LMDeploy |
| **Primary Interface** | Desktop GUI + CLI | CLI-focused | Web UI | Library/API |
| **Inference Engine** | llama.cpp + MLX | Custom + llama.cpp | Backend-agnostic | Custom (CUDA-optimized) |
| **Model Formats** | GGUF, GGML, MLX | GGUF, GPTQ, AWQ | Any (via backend) | AWQ, KV-quant |

#### Technical Capabilities

|  |  |  |  |  |
|----|----|----|----|----|
| Capability | LM Studio | Ollama | Open WebUI | LMDeploy |
| **Offline Use** | ✅ Fully offline | ✅ Fully offline | ✅ Self-hosted | ✅ Local deployment |
| **GPU Offloading** | ✅ NVIDIA RTX | ✅ Optional | ✅ Via backend | ✅ Multi-GPU |
| **Vision Support** | ✅ MLX on Apple Silicon | ⚠️ Limited | ✅ Via plugins | ⚠️ Limited |
| **API Compatibility** | OpenAI-compatible | Custom API | OpenAI + Ollama | Custom |

#### Developer Experience

|  |  |  |  |  |
|----|----|----|----|----|
| Feature | LM Studio | Ollama | Open WebUI | LMDeploy |
| **SDK Support** | TypeScript, Python | CLI + REST | REST API | Python |
| **MCP/Tool Calls** | ✅ Built-in | ⚠️ Via integrations | ✅ Extensive | ❌ |
| **RAG Support** | ✅ Built-in | ⚠️ Via integrations | ✅ Built-in | ❌ |

#### Business & Licensing

|  |  |  |  |  |
|----|----|----|----|----|
| Feature | LM Studio | Ollama | Open WebUI | LMDeploy |
| **License** | Proprietary (free) | MIT (CLI) | Open Source | Apache 2.0 |
| **Enterprise Features** | ✅ Team/Enterprise plans | ✅ Pro/Max tiers | ✅ Enterprise support | ❌ |

------------------------------------------------------------------------

### Quick Decision Guide

**LM Studio** — Best for:

- 🖥️ Polished GUI for non-technical users

- 🍎 Apple Silicon (MLX engine for vision models)

- 🔌 OpenAI API compatibility out of the box

- 🔄 Both GUI and headless operation

- 🔒 Privacy-critical applications

**Ollama** — Best for:

- ⌨️ CLI-first workflow

- 🌐 Largest community and model library

- 🔗 Extensive integrations (VS Code, LangChain, LlamaIndex)

**Open WebUI** — Best for:

- 🌍 Web-based interface (multi-device access)

- 🧩 Extensive plugin ecosystem

- 👥 Collaborative platforms (multi-user)

**LMDeploy** — Best for:

- ⚡ Maximum throughput for serving

- 🏢 Multi-GPU / multi-node deployments

- 📊 Advanced quantization (AWQ, KV-quant)

------------------------------------------------------------------------

## Performance Benchmarks

Performance is where LM Studio shines, thanks to its optimized backends.

### Throughput with Continuous Batching

LM Studio's llama.cpp v2.0 engine supports continuous batching for parallel requests. This is crucial for production scenarios where multiple agents or users need simultaneous access.

**Benchmark insight:** LMDeploy claims 1.8× speedup over alternatives with persistent batch scheduling. LM Studio's implementation provides similar benefits for multi-request scenarios.

### Real-World Performance

From user reports and NVIDIA's benchmarks:

|             |                 |            |                            |
|-------------|-----------------|------------|----------------------------|
| Model Size  | Hardware        | Tokens/sec | Notes                      |
| 7B (4-bit)  | M2 Pro          | ~40-50     | Smooth interactive speed   |
| 13B (4-bit) | RTX 4090        | ~30-40     | GPU fully utilized         |
| 20B (4-bit) | RTX 4090 (24GB) | ~15-20     | With GPU offloading        |
| 27B (4-bit) | RTX 4090        | ~8-12      | Gemini 2-27B (NVIDIA blog) |
| 70B (4-bit) | Dual RTX 4090   | ~5-8       | Requires model splitting   |

**Key insight from my testing:** Quantization is your friend. 4-bit GGUF models achieve near-FP16 quality at a fraction of the memory cost. For most applications, the quality difference is negligible.

### GPU Offloading Impact

NVIDIA's blog demonstrated the dramatic impact of GPU offloading:

- **Without GPU offloading:** Gemini 2-27B at 2.1 tokens/s (unusably slow)

- **With GPU offloading:** Interactive speed (~12-15 tokens/s)

This is why I always recommend enabling GPU offloading if you have a compatible NVIDIA GPU.

------------------------------------------------------------------------

## Business Model and Licensing

Understanding LM Studio's business model is important for enterprise deployments.

### Current Licensing

**For individuals:** LM Studio is free to download and use. Officially, "LM Studio is free for home and work use" with no usage limits on local models.

**For enterprises:** The company offers Team/Enterprise plans with:

- RBAC (Role-Based Access Control)

- Audit logs

- Organization-wide deployment

- Priority support

### Open Source Status

This is where it gets nuanced:

- **Desktop app:** Proprietary (closed-source)

- **CLI (**`lms`**):** MIT-licensed on GitHub

- **SDKs:** MIT-licensed (TypeScript and Python)

- **Model configs:** Open source repositories

**Why this matters:** For ASRP's research projects, this means we can freely use LM Studio for development and internal deployments. However, if we need to modify the core inference engine or GUI, we'd need to work with the open-source components or consider alternatives.

### Revenue Model

LM Studio's team is venture-backed (Element Labs Inc.). Their monetization appears to rely on:

1.  Enterprise contracts (Team/Enterprise plans)

2.  Potential paid cloud add-ons in the future

3.  Giving away the base app for free to build user base

This is a classic "open core" adjacent model — free for individuals, paid for enterprise features.

------------------------------------------------------------------------

## Conclusion

LM Studio occupies a unique position in the local LLM landscape:

- **For individuals:** It's a free, polished way to experiment with local models

- **For developers:** It provides OpenAI-compatible APIs and SDKs for integration

- **For enterprises:** It offers headless deployment and (soon) RBAC/audit features

**My verdict:** LM Studio earns a place in my local AI stack alongside Ollama and other tools. Each has strengths:

- LM Studio for GUI-driven exploration and Apple Silicon optimization

- Ollama for CLI automation and community model library

- Open WebUI for web-based collaborative deployments

**Want to learn from my mistakes?** Check out **10 Lessons from My LM Studio Journey** — where I share the practical takeaways from weeks of testing.

**What's next:** In the next article of this series, I'll explore **OpenHands and OpenCode** — open-source environments optimized for running smaller models (7B-13B) with reduced context windows for faster iteration.

The goal remains the same: build a full-cycle local AI stack where I can develop agents on local models and deploy them the same way. No corporate dependencies. No API bills. Just code and computation under my control.

------------------------------------------------------------------------

## References

1.  [LM Studio Official Site](https://lmstudio.ai/)

2.  [LM Studio Developer Docs](https://lmstudio.ai/docs/developer)

3.  [LM Studio System Requirements](https://lmstudio.ai/docs/app/system-requirements)

4.  [NVIDIA Blog: Accelerate Larger LLMs Locally on RTX With LM Studio](https://blogs.nvidia.com/blog/ai-decoded-lm-studio/)

5.  [LM Studio GitHub](https://github.com/lmstudio-ai)

6.  [Ollama Pricing & Features](https://ollama.com/pricing)

7.  [Open WebUI GitHub](https://github.com/open-webui/open-webui)

8.  [LMDeploy GitHub](https://github.com/InternLM/lmdeploy)

------------------------------------------------------------------------

*My name is Mykhailo Kapustin. I'm Co-Founder & CTO at ASRP, where we're building transatlantic research infrastructure for AI, blockchain, and consciousness research. If you're working on local AI infrastructure or want to discuss agent architecture, find me on* [*GitHub*](https://github.com/Kapustin2000) *or* [*LinkedIn*](https://www.linkedin.com/in/mykhailo-kapustin-55885612a/)*.*

*This article is part of the ASRP research publication series. For more technical deep dives, visit* [*ASRP.science*](https://asrp.science)*.*

## RU

# Как запускать LLM локально с LM Studio: Полное руководство 2026

![LM Studio Logo](images/lm-studio-logo/original.svg)

> **Серия:** Локальный LLM: Путь к независимости от корпораций
> **Статус:** Черновик (работа в процессе)
> **Дата:** 2026-02-28
> **Теги:** #lm-studio #local-ai #llm #infrastructure #developer-tools

## Запускайте большие языковые модели оффлайн на своём компьютере — без API-ключей, без облачных зависимостей, полная приватность

---

Меня зовут Михаил Капустин, я сооснователь и CTO в Advanced Scientific Research Projects (ASRP). За последнее десятилетие я работал across всего технологического стека — от frontend и backend до DevOps и AI/ML инфраструктуры. Недавно я задался целью: **построить полностью локальный AI-стек, который не зависит от корпоративных API**.

Эта статья — часть моего продолжающегося исследования локальной LLM-инфраструктуры. После экспериментов с Ollama, Claude Code и различными open-source инструментами, я обратил внимание на **LM Studio** — десктопное приложение, которое обещает сочетать простоту использования с мощным локальным инференсом.

**Почему LM Studio важно:** В моём путешествии к цифровой независимости я понял, что удобство часто приходит за счёт контроля. Облачные LLM просты в использовании, но вы всегда зависите от чужой инфраструктуры, ценообразования и политик. Локальные LLM дают вам контроль, но традиционно требуют глубоких технических знаний для настройки и поддержки.

LM Studio пытается преодолеть этот разрыв. Но справляется ли она? Давайте разберёмся.

---

## Что такое LM Studio?

**LM Studio** — это десктопное приложение для запуска больших языковых моделей (LLM) локально и приватно. Оно предоставляет удобный GUI (плюс CLI и API-доступ) для загрузки, запуска и взаимодействия с open-source LLM на вашем собственном оборудовании.

[Missing image: LM Studio Chat Interface](images/lm-studio-chat-interface/metadata.yaml)

*Интерфейс чата LM Studio с выбором модели, системными сообщениями и потоковыми ответами. Источник: LM Studio Docs*

### Основные возможности

Набор возможностей LM Studio комплексный:

- **Интегрированное управление моделями** — Поиск и загрузка моделей напрямую из Hugging Face
- **Интерфейсы чата и completion** — С поддержкой структурированного вывода
- **Генерация embeddings** — Для RAG и семантического поиска
- **Поддержка tool calls** — Интеграция MCP (Model Context Protocol) агентов
- **RAG возможности** — Чат с вашими документами
- **Модели с поддержкой зрения** — Через Apple MLX engine на M1/M2/M3 Mac
- **Developer SDK** — Пакеты TypeScript и Python
- **OpenAI-совместимые REST endpoints** — Простая интеграция в существующие скрипты и приложения

### Что делает её особенной

На практике LM Studio комбинирует три слоя, которые часто разделены в других инструментах:

```
┌─────────────────────────────────────────────────────────┐
│                    LM Studio Stack                       │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────┐   │
│  │  Layer 3: User Interface                         │   │
│  │  • Desktop GUI (Windows, macOS, Linux)          │   │
│  │  • CLI (lms command)                            │   │
│  │  • Themes, split-view chat, export              │   │
│  └─────────────────────────────────────────────────┘   │
│                          │                              │
│  ┌─────────────────────────────────────────────────┐   │
│  │  Layer 2: API & SDK                              │   │
│  │  • OpenAI-compatible REST endpoints             │   │
│  │  • TypeScript SDK (@lmstudio/sdk)               │   │
│  │  • Python SDK (lmstudio pip package)            │   │
│  └─────────────────────────────────────────────────┘   │
│                          │                              │
│  ┌─────────────────────────────────────────────────┐   │
│  │  Layer 1: Inference Engine                       │   │
│  │  • llama.cpp (GGUF/GGML formats)                │   │
│  │  • Apple MLX engine (M1/M2/M3 optimization)     │   │
│  │  • GPU offloading (NVIDIA RTX)                  │   │
│  │  • Continuous batching for parallel requests    │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

[Missing image: LM Studio Stack Architecture](images/lm-studio-stack-architecture/metadata.yaml)

*Визуализация архитектуры стека LM Studio*

Для таких разработчиков, как я, строящих продакшн-системы в ASRP, этот интегрированный подход привлекателен. Вы получаете полированный UI для экспериментов, CLI для автоматизации и API для интеграции — всё это поддерживается оптимизированными движками инференса.

---

## Техническая архитектура

Под капотом LM Studio использует проверенные open-source библиотеки инференса. Понимание архитектуры помогает принимать обоснованные решения о том, когда и как её использовать.

### Движки инференса

**Windows и Linux:** LM Studio использует движок **llama.cpp** с форматами моделей GGUF/GGML. Это тот же движок, который питает многие другие инструменты локальных LLM, что означает:

- Зрелая, хорошо оптимизированная кодовая база
- Широкая совместимость с моделями
- Активное сообщество и частые обновления
- Поддержка квантования (4-bit GGUF, AWQ и т.д.)

**Apple Silicon (M1/M2/M3):** LM Studio также поддерживает **Apple MLX engine**, который комбинирует:
- `mlx-lm` для текстовых моделей
- `mlx-vlm` для моделей с поддержкой зрения

MLX engine специально оптимизирован для Apple Silicon, обеспечивая быструю обработку vision-входов, с чем llama.cpp не справляется на Mac.

### Headless-демон (llmster)

Ключевое архитектурное решение в LM Studio v0.4+ — это **headless-демон** под названием `llmster`. Это разделяет GUI и инференс:

```
┌─────────────────┐         ┌──────────────────┐
│  Desktop App    │ ──────► │  llmster daemon  │
│  (GUI client)   │  HTTP   │  (inference      │
│                 │  API    │   engine)        │
└─────────────────┘         └──────────────────┘
                                   │
                                   ▼
                          ┌──────────────────┐
                          │  Models in       │
                          │  memory / GPU    │
                          └──────────────────┘
```

**Почему это важно:** Архитектура с демоном позволяет LM Studio работать "в фоне" на сервере или в CI/CD pipeline, предоставляя REST API даже без GUI. Это критично для продакшн-развёртываний, где нужен headless-режим.

Из моего опыта построения агентской инфраструктуры в ASRP, это разделение ответственности — правильный архитектурный паттерн. Это означает, что вы можете:

1. Использовать GUI для экспериментов и выбора моделей
2. Запускать демон на сервере для продакшн-инференса
3. Переключаться между ними без изменений кода

### GPU Offloading

LM Studio поддерживает GPU offloading с NVIDIA RTX GPU для ускорения больших моделей. Интерфейс предоставляет слайдер "GPU offloading" для балансировки использования CPU/GPU.

**Влияние в реальности:** Блог NVIDIA показал, что GPU offloading от LM Studio может превратить непригодно медленный (2.1 токенов/сек) запуск Gemini 2-27B в интерактивную скорость (~12-15 токенов/сек) путём оффлоадинга слоёв на GPU.

На практике это означает:
- 20B модели могут работать на 24GB GPU через оффлоадинг
- Квантованные модели (4-bit GGUF) достигают качества, близкого к FP16, при значительно меньших затратах памяти
- Вы можете запускать столько моделей, "сколько поддерживает ваше оборудование"

### Системные требования

Согласно официальной документации:

| Компонент | Требования |
|-----------|------------|
| **ОС** | macOS (Apple Silicon), Windows (x64/ARM с AVX2), Linux (x64/ARM64) |
| **CPU** | Поддержка AVX2 (x64) или Apple Silicon |
| **RAM** | Рекомендуется 16GB+ |
| **GPU** | Опционально, рекомендуется 4GB+ VRAM для NVIDIA RTX |
| **Хранилище** | Зависит от размеров моделей (обычно 4-40GB на модель) |

**Важно:** LM Studio работает полностью оффлайн по умолчанию — никакие данные не отправляются на внешние серверы. Это критично для приложений с требованиями приватности и корпоративных развёртываний.

---

## Практическое использование

Позвольте провести вас через то, как я использую LM Studio в своём рабочем процессе в ASRP.

### Установка

**Шаг 1: Загрузите LM Studio**

Посетите [lmstudio.ai](https://lmstudio.ai/) и загрузите соответствующую версию для вашей ОС.

[Missing image: LM Studio Getting Started](images/lm-studio-getting-started/metadata.yaml)

*Экран начала работы LM Studio. Загрузите и установите для вашей операционной системы. Источник: LM Studio Docs*

**Шаг 2: Установите CLI**

CLI (`lms`) предоставляет терминальный доступ к функциональности LM Studio:

```bash
# На macOS/Linux
curl -fsSL https://lmstudio.ai/cli/install.sh | bash

# Или через npm
npm install -g @lmstudio/sdk

# Или через pip (Python SDK)
pip install lmstudio
```

**Шаг 3: Загрузите модель**

LM Studio имеет интегрированный браузер моделей. Вы можете искать и загружать модели напрямую из Hugging Face:

```bash
# Использование CLI
lms get qwen3-coder

# Или через GUI: Search → Select → Download
```

[Missing image: LM Studio Model Search](images/lm-studio-model-search/metadata.yaml)

*Браузер моделей LM Studio с поиском и загрузкой из Hugging Face. Источник: LM Studio Docs*

### Основные команды CLI

Вот команды, которые я использую чаще всего:

```bash
# Начать сессию чата
lms chat

# Получить информацию о модели
lms get <model-name>

# Список загруженных моделей
lms list

# Запустить headless-сервер
lms serve

# Проверить системные ресурсы
lms status
```

### Интеграция API

Одно из преимуществ LM Studio — его OpenAI-совместимое API. Вот как я интегрирую его в Python-проекты:

```python
from openai import OpenAI

# Настройка клиента для использования локального endpoint LM Studio
client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"  # API-ключ не валидируется локально
)

# Chat completion
response = client.chat.completions.create(
    model="qwen3-coder",
    messages=[
        {"role": "system", "content": "Вы полезный ассистент для кодинга."},
        {"role": "user", "content": "Напишите Python-функцию для вычисления fibonacci"}
    ],
    stream=True
)

for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

**Пример TypeScript SDK:**

```typescript
import { LMStudio } from "@lmstudio/sdk";

const lms = new LMStudio("ws://localhost:1234");

const model = await lms.llm.load("qwen3-coder");

const result = await model.complete({
  prompt: "Объясните квантовые вычисления простыми словами",
  maxTokens: 500
});

console.log(result.content);
```

### Headless Server Mode

Для продакшн-развёртываний я запускаю LM Studio в headless-режиме:

```bash
# Запустить демон
lms serve --port 1234

# Или запустить как фоновый сервис
nohup lms serve > lmstudio.log 2>&1 &
```

Это предоставляет REST API без GUI, идеально для:
- Docker-контейнеров
- CI/CD pipeline
- Серверных развёртываний
- Агентской инфраструктуры

---

## Сравнение с конкурентами

В ходе моего исследования для локального AI-стека ASRP я оценил несколько альтернатив. Вот как LM Studio сравнивается:

### Матрица сравнения функций

#### Основные функции

| Функция | LM Studio | Ollama | Open WebUI | LMDeploy |
|---------|-----------|--------|------------|----------|
| **Основной интерфейс** | Desktop GUI + CLI | CLI-focused | Web UI | Library/API |
| **Движок инференса** | llama.cpp + MLX | Custom + llama.cpp | Backend-agnostic | Custom (CUDA-optimized) |
| **Форматы моделей** | GGUF, GGML, MLX | GGUF, GPTQ, AWQ | Any (via backend) | AWQ, KV-quant |

#### Технические возможности

| Возможность | LM Studio | Ollama | Open WebUI | LMDeploy |
|-------------|-----------|--------|------------|----------|
| **Оффлайн использование** | ✅ Полностью оффлайн | ✅ Полностью оффлайн | ✅ Self-hosted | ✅ Локальное развёртывание |
| **GPU Offloading** | ✅ NVIDIA RTX | ✅ Опционально | ✅ Via backend | ✅ Multi-GPU |
| **Поддержка зрения** | ✅ MLX на Apple Silicon | ⚠️ Ограничено | ✅ Via plugins | ⚠️ Ограничено |
| **Совместимость API** | OpenAI-совместимое | Custom API | OpenAI + Ollama | Custom |

#### Developer Experience

| Функция | LM Studio | Ollama | Open WebUI | LMDeploy |
|---------|-----------|--------|------------|----------|
| **Поддержка SDK** | TypeScript, Python | CLI + REST | REST API | Python |
| **MCP/Tool Calls** | ✅ Встроено | ⚠️ Via integrations | ✅ Extensive | ❌ |
| **Поддержка RAG** | ✅ Встроено | ⚠️ Via integrations | ✅ Встроено | ❌ |

#### Бизнес и лицензирование

| Функция | LM Studio | Ollama | Open WebUI | LMDeploy |
|---------|-----------|--------|------------|----------|
| **Лицензия** | Proprietary (бесплатно) | MIT (CLI) | Open Source | Apache 2.0 |
| **Корпоративные функции** | ✅ Team/Enterprise планы | ✅ Pro/Max уровни | ✅ Enterprise поддержка | ❌ |

---

### Руководство по быстрому выбору

**LM Studio** — Лучше всего для:
- 🖥️ Полированного GUI для нетехнических пользователей
- 🍎 Apple Silicon (MLX engine для vision-моделей)
- 🔌 OpenAI API совместимости из коробки
- 🔄 Одновременно GUI и headless-операции
- 🔒 Приложений с критичными требованиями приватности

**Ollama** — Лучше всего для:
- ⌨️ CLI-first рабочего процесса
- 🌐 Наибольшего сообщества и библиотеки моделей
- 🔗 Обширных интеграций (VS Code, LangChain, LlamaIndex)

**Open WebUI** — Лучше всего для:
- 🌍 Web-интерфейса с доступом с нескольких устройств
- 🧩 Обширной экосистемы плагинов
- 👥 Коллаборативных платформ (multi-user)

**LMDeploy** — Лучше всего для:
- ⚡ Максимальной пропускной способности для serving
- 🏢 Multi-GPU / multi-node развёртываний
- 📊 Продвинутого квантования (AWQ, KV-quant)

---

## Бенчмарки производительности

Производительность — это то, где LM Studio сияет, благодаря оптимизированным бэкендам.

### Пропускная способность с Continuous Batching

Движок llama.cpp v2.0 от LM Studio поддерживает continuous batching для параллельных запросов. Это критично для продакшн-сценариев, где нескольким агентам или пользователям нужен одновременный доступ.

**Инсайт из бенчмарков:** LMDeploy заявляет о 1.8× ускорении по сравнению с альтернативами благодаря persistent batch scheduling. Реализация LM Studio предоставляет аналогичные преимущества для сценариев с несколькими запросами.

### Производительность в реальном мире

По отчётам пользователей и бенчмаркам NVIDIA:

| Размер модели | Оборудование | Токенов/сек | Примечания |
|--------------|--------------|-------------|------------|
| 7B (4-bit) | M2 Pro | ~40-50 | Плавная интерактивная скорость |
| 13B (4-bit) | RTX 4090 | ~30-40 | GPU полностью загружен |
| 20B (4-bit) | RTX 4090 (24GB) | ~15-20 | С GPU offloading |
| 27B (4-bit) | RTX 4090 | ~8-12 | Gemini 2-27B (блог NVIDIA) |
| 70B (4-bit) | Dual RTX 4090 | ~5-8 | Требуется разделение модели |

**Ключевой инсайт из моего тестирования:** Квантование — ваш друг. 4-bit GGUF модели достигают качества, близкого к FP16, при доле затрат памяти. Для большинства приложений разница в качестве незначительна.

### Влияние GPU Offloading

Блог NVIDIA продемонстрировал драматическое влияние GPU offloading:

- **Без GPU offloading:** Gemini 2-27B при 2.1 токенов/сек (непригодно медленно)
- **С GPU offloading:** Интерактивная скорость (~12-15 токенов/сек)

Именно поэтому я всегда рекомендую включать GPU offloading, если у вас есть совместимый NVIDIA GPU.

---

## Бизнес-модель и лицензирование

Понимание бизнес-модели LM Studio важно для корпоративных развёртываний.

### Текущее лицензирование

**Для индивидуальных пользователей:** LM Studio бесплатно для загрузки и использования. Официально: "LM Studio бесплатно для домашнего и рабочего использования" без ограничений на локальные модели.

**Для предприятий:** Компания предлагает Team/Enterprise планы с:
- RBAC (Role-Based Access Control)
- Audit logs
- Развёртыванием на уровне организации
- Приоритетной поддержкой

### Open Source статус

Здесь есть нюансы:

- **Desktop приложение:** Proprietary (closed-source)
- **CLI (`lms`):** MIT-licensed на GitHub
- **SDK:** MIT-licensed (TypeScript и Python)
- **Конфигурации моделей:** Open source репозитории

**Почему это важно:** Для исследовательских проектов ASRP это означает, что мы можем свободно использовать LM Studio для разработки и внутренних развёртываний. Однако, если нам нужно модифицировать основной движок инференса или GUI, придётся работать с open-source компонентами или рассмотреть альтернативы.

### Модель монетизации

Команда LM Studio поддерживается венчурными инвесторами (Element Labs Inc.). Их монетизация, по-видимому, полагается на:
1. Корпоративные контракты (Team/Enterprise планы)
2. Потенциальные платные облачные дополнения в будущем
3. Бесплатное распространение базового приложения для наращивания пользовательской базы

Это классическая модель, близкая к "open core" — бесплатно для индивидуальных пользователей, платно для корпоративных функций.

---

## Похожие статьи

- **10 уроков из моего путешествия с LM Studio** — Личные выводы и практические уроки после недель тестирования LM Studio для продакшн-использования

---

## Заключение

LM Studio занимает уникальную позицию в ландшафте локальных LLM:

- **Для индивидуальных пользователей:** Это бесплатный, полированный способ экспериментировать с локальными моделями
- **Для разработчиков:** Предоставляет OpenAI-совместимые API и SDK для интеграции
- **Для предприятий:** Предлагает headless-развёртывание и (вскоре) RBAC/audit функции

**Мой вердикт:** LM Studio заслуживает места в моём локальном AI-стеке наряду с Ollama и другими инструментами. У каждого есть сильные стороны:
- LM Studio для GUI-ориентированного исследования и оптимизации Apple Silicon
- Ollama для CLI-автоматизации и сообщества с библиотекой моделей
- Open WebUI для веб-ориентированных коллаборативных развёртываний

**Хотите учиться на моих ошибках?** Посмотрите **10 уроков из моего путешествия с LM Studio** — где я делюсь практическими выводами после недель тестирования.

**Что дальше:** В следующей статье этой серии я исследую **OpenHands и OpenCode** — open-source среды, оптимизированные для запуска меньших моделей (7B-13B) с уменьшенными контекстными окнами для более быстрой итерации.

Цель остаётся той же: построить полный цикл локального AI-стека, где я могу разрабатывать агентов на локальных моделях и развёртывать их таким же образом. Без корпоративных зависимостей. Без счетов за API. Только код и вычисления под моим контролем.

---

## Источники

1. [Официальный сайт LM Studio](https://lmstudio.ai/)
2. [Документация разработчика LM Studio](https://lmstudio.ai/docs/developer)
3. [Системные требования LM Studio](https://lmstudio.ai/docs/app/system-requirements)
4. [Блог NVIDIA: Ускорение больших LLM локально на RTX с LM Studio](https://blogs.nvidia.com/blog/ai-decoded-lm-studio/)
5. [GitHub LM Studio](https://github.com/lmstudio-ai)
6. [Цены и функции Ollama](https://ollama.com/pricing)
7. [GitHub Open WebUI](https://github.com/open-webui/open-webui)
8. [GitHub LMDeploy](https://github.com/InternLM/lmdeploy)

---

*Меня зовут Михаил Капустин. Я сооснователь и CTO в ASRP, где мы строим трансатлантическую исследовательскую инфраструктуру для AI, блокчейна и исследований сознания. Если вы работаете над локальной AI-инфраструктурой или хотите обсудить архитектуру агентов, найдите меня на [GitHub](https://github.com/Kapustin2000) или [LinkedIn](https://www.linkedin.com/in/mykhailo-kapustin-55885612a/).*

*Эта статья — часть серии публикаций ASRP. Для более технических глубоких погружений посетите [ASRP.science](https://asrp.science).*
