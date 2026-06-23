# How to Run LLMs Locally with LM Studio: Complete Guide 2026

![LM Studio Logo](images/lm-studio-logo/original.svg)

> **Series:** Local LLM: Path to Independence from Corporations
> **Status:** Draft (work in progress)
> **Date:** 2026-02-28
> **Tags:** #lm-studio #local-ai #llm #infrastructure #developer-tools

## Run Large Language Models Offline on Your Computer — No API Keys, No Cloud Dependencies, Complete Privacy

---

My name is Mykhailo Kapustin, and I am Co-Founder & CTO at Advanced Scientific Research Projects (ASRP). Over the past decade, I've worked across the full technology stack — from frontend and backend to DevOps and AI/ML infrastructure. Recently, I've been on a mission: **build a fully local AI stack that doesn't depend on corporate APIs**.

This article is part of my ongoing exploration of local LLM infrastructure. After experimenting with Ollama, Claude Code, and various open-source tools, I turned my attention to **LM Studio** — a desktop application that promises to combine ease-of-use with powerful local inference.

**Why LM Studio matters:** In my journey toward digital independence, I've learned that convenience often comes at the cost of control. Cloud-based LLMs are easy to use, but you're always dependent on someone else's infrastructure, pricing, and policies. Local LLMs give you control, but traditionally required deep technical expertise to set up and maintain.

LM Studio attempts to bridge this gap. But does it deliver? Let's dive deep.

---

## What is LM Studio?

**LM Studio** is a desktop application for running large language models (LLMs) locally and privately. It provides a user-friendly GUI (plus CLI and API access) for downloading, loading, and interacting with open-source LLMs on your own hardware.

[Missing image: LM Studio Chat Interface](images/lm-studio-chat-interface/metadata.yaml)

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

*LM Studio stack architecture visualization*

For developers like me building production systems at ASRP, this integrated approach is appealing. You get a polished UI for experimentation, CLI for automation, and APIs for integration — all backed by optimized inference engines.

---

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

**Why this matters:** The daemon architecture allows LM Studio to run "in the background" on a server or CI pipeline, exposing a REST API even without the GUI. This is crucial for production deployments where you want headless operation.

From my experience building agent infrastructure at ASRP, this separation of concerns is the right architectural pattern. It means you can:

1. Use the GUI for experimentation and model selection
2. Run the daemon on a server for production inference
3. Switch between them seamlessly using the same API

### GPU Offloading

LM Studio supports GPU offloading with NVIDIA RTX GPUs to accelerate large models. The interface provides a "GPU offloading" slider to balance CPU/GPU usage.

**Real-world impact:** An NVIDIA blog highlighted that LM Studio's GPU offloading can turn an unusably slow (2.1 tokens/s) run of Gemini 2-27B into interactive speed by offloading layers to the GPU.

In practice, this means:
- 20B parameter models can run on a 24GB GPU via offloading
- Quantized models (4-bit GGUF) achieve similar quality to FP16 at far smaller memory cost
- You can run as many models "as your hardware can support"

### System Requirements

Based on official documentation:

| Component | Requirement |
|-----------|-------------|
| **OS** | macOS (Apple Silicon), Windows (x64/ARM with AVX2), Linux (x64/ARM64) |
| **CPU** | AVX2 support (x64) or Apple Silicon |
| **RAM** | 16GB+ recommended |
| **GPU** | Optional, 4GB+ VRAM recommended for NVIDIA RTX |
| **Storage** | Depends on model sizes (typically 4-40GB per model) |

**Important:** LM Studio runs entirely offline by default — no data is sent to external servers. This is critical for privacy-sensitive applications and enterprise deployments.

---

## Practical Usage

Let me walk you through how I use LM Studio in my workflow at ASRP.

### Installation

**Step 1: Download LM Studio**

Visit [lmstudio.ai](https://lmstudio.ai/) and download the appropriate version for your OS.

[Missing image: LM Studio Getting Started](images/lm-studio-getting-started/metadata.yaml)

*LM Studio getting started screen. Download and install for your operating system. Source: LM Studio Docs*

**Step 2: Install the CLI**

The CLI (`lms`) provides terminal access to LM Studio functionality:

```bash
# On macOS/Linux
curl -fsSL https://lmstudio.ai/cli/install.sh | bash

# Or via npm
npm install -g @lmstudio/sdk

# Or via pip (Python SDK)
pip install lmstudio
```

**Step 3: Download a Model**

LM Studio has an integrated model browser. You can search and download models directly from Hugging Face:

```bash
# Using CLI
lms get qwen3-coder

# Or through the GUI: Search → Select → Download
```

[Missing image: LM Studio Model Search](images/lm-studio-model-search/metadata.yaml)

*LM Studio model browser showing search and download from Hugging Face. Source: LM Studio Docs*

### Basic CLI Commands

Here are the commands I use most frequently:

```bash
# Start a chat session
lms chat

# Get model information
lms get <model-name>

# List downloaded models
lms list

# Run headless server
lms serve

# Check system resources
lms status
```

### API Integration

One of LM Studio's strengths is its OpenAI-compatible API. Here's how I integrate it into Python projects:

```python
from openai import OpenAI

# Configure client to use LM Studio's local endpoint
client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"  # API key is not validated locally
)

# Chat completion
response = client.chat.completions.create(
    model="qwen3-coder",
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Write a Python function to calculate fibonacci"}
    ],
    stream=True
)

for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

**TypeScript SDK example:**

```typescript
import { LMStudio } from "@lmstudio/sdk";

const lms = new LMStudio("ws://localhost:1234");

const model = await lms.llm.load("qwen3-coder");

const result = await model.complete({
  prompt: "Explain quantum computing in simple terms",
  maxTokens: 500
});

console.log(result.content);
```

### Headless Server Mode

For production deployments, I run LM Studio in headless mode:

```bash
# Start the daemon
lms serve --port 1234

# Or run as a background service
nohup lms serve > lmstudio.log 2>&1 &
```

This exposes the REST API without the GUI, perfect for:
- Docker containers
- CI/CD pipelines
- Server deployments
- Agent infrastructure

---

## Comparison with Competitors

During my research for ASRP's local AI stack, I evaluated several alternatives. Here's how LM Studio compares:

### Feature Comparison Matrix

#### Core Features

| Feature | LM Studio | Ollama | Open WebUI | LMDeploy |
|---------|-----------|--------|------------|----------|
| **Primary Interface** | Desktop GUI + CLI | CLI-focused | Web UI | Library/API |
| **Inference Engine** | llama.cpp + MLX | Custom + llama.cpp | Backend-agnostic | Custom (CUDA-optimized) |
| **Model Formats** | GGUF, GGML, MLX | GGUF, GPTQ, AWQ | Any (via backend) | AWQ, KV-quant |

#### Technical Capabilities

| Capability | LM Studio | Ollama | Open WebUI | LMDeploy |
|------------|-----------|--------|------------|----------|
| **Offline Use** | ✅ Fully offline | ✅ Fully offline | ✅ Self-hosted | ✅ Local deployment |
| **GPU Offloading** | ✅ NVIDIA RTX | ✅ Optional | ✅ Via backend | ✅ Multi-GPU |
| **Vision Support** | ✅ MLX on Apple Silicon | ⚠️ Limited | ✅ Via plugins | ⚠️ Limited |
| **API Compatibility** | OpenAI-compatible | Custom API | OpenAI + Ollama | Custom |

#### Developer Experience

| Feature | LM Studio | Ollama | Open WebUI | LMDeploy |
|---------|-----------|--------|------------|----------|
| **SDK Support** | TypeScript, Python | CLI + REST | REST API | Python |
| **MCP/Tool Calls** | ✅ Built-in | ⚠️ Via integrations | ✅ Extensive | ❌ |
| **RAG Support** | ✅ Built-in | ⚠️ Via integrations | ✅ Built-in | ❌ |

#### Business & Licensing

| Feature | LM Studio | Ollama | Open WebUI | LMDeploy |
|---------|-----------|--------|------------|----------|
| **License** | Proprietary (free) | MIT (CLI) | Open Source | Apache 2.0 |
| **Enterprise Features** | ✅ Team/Enterprise plans | ✅ Pro/Max tiers | ✅ Enterprise support | ❌ |

---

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

---

## Performance Benchmarks

Performance is where LM Studio shines, thanks to its optimized backends.

### Throughput with Continuous Batching

LM Studio's llama.cpp v2.0 engine supports continuous batching for parallel requests. This is crucial for production scenarios where multiple agents or users need simultaneous access.

**Benchmark insight:** LMDeploy claims 1.8× speedup over alternatives with persistent batch scheduling. LM Studio's implementation provides similar benefits for multi-request scenarios.

### Real-World Performance

From user reports and NVIDIA's benchmarks:

| Model Size | Hardware | Tokens/sec | Notes |
|------------|----------|------------|-------|
| 7B (4-bit) | M2 Pro | ~40-50 | Smooth interactive speed |
| 13B (4-bit) | RTX 4090 | ~30-40 | GPU fully utilized |
| 20B (4-bit) | RTX 4090 (24GB) | ~15-20 | With GPU offloading |
| 27B (4-bit) | RTX 4090 | ~8-12 | Gemini 2-27B (NVIDIA blog) |
| 70B (4-bit) | Dual RTX 4090 | ~5-8 | Requires model splitting |

**Key insight from my testing:** Quantization is your friend. 4-bit GGUF models achieve near-FP16 quality at a fraction of the memory cost. For most applications, the quality difference is negligible.

### GPU Offloading Impact

NVIDIA's blog demonstrated the dramatic impact of GPU offloading:

- **Without GPU offloading:** Gemini 2-27B at 2.1 tokens/s (unusably slow)
- **With GPU offloading:** Interactive speed (~12-15 tokens/s)

This is why I always recommend enabling GPU offloading if you have a compatible NVIDIA GPU.

---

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
- **CLI (`lms`):** MIT-licensed on GitHub
- **SDKs:** MIT-licensed (TypeScript and Python)
- **Model configs:** Open source repositories

**Why this matters:** For ASRP's research projects, this means we can freely use LM Studio for development and internal deployments. However, if we need to modify the core inference engine or GUI, we'd need to work with the open-source components or consider alternatives.

### Revenue Model

LM Studio's team is venture-backed (Element Labs Inc.). Their monetization appears to rely on:
1. Enterprise contracts (Team/Enterprise plans)
2. Potential paid cloud add-ons in the future
3. Giving away the base app for free to build user base

This is a classic "open core" adjacent model — free for individuals, paid for enterprise features.

---

## Conclusion

LM Studio occupies a unique position in the local LLM landscape:

- **For individuals:** It's a free, polished way to experiment with local models
- **For developers:** It provides OpenAI-compatible APIs and SDKs for integration
- **For enterprises:** It offers headless deployment and (soon) RBAC/audit features

**My verdict:** LM Studio earns a place in my local AI stack alongside Ollama and other tools. Each has strengths:
- LM Studio for GUI-driven exploration and Apple Silicon optimization
- Ollama for CLI automation and community model library
- Open WebUI for web-based collaborative deployments

**Want to learn from my mistakes?** Check out **[10 Lessons from My LM Studio Journey](./10-lessons-lm-studio-journey.md)** — where I share the practical takeaways from weeks of testing.

**What's next:** In the next article of this series, I'll explore **OpenHands and OpenCode** — open-source environments optimized for running smaller models (7B-13B) with reduced context windows for faster iteration.

The goal remains the same: build a full-cycle local AI stack where I can develop agents on local models and deploy them the same way. No corporate dependencies. No API bills. Just code and computation under my control.

---

## References

1. [LM Studio Official Site](https://lmstudio.ai/)
2. [LM Studio Developer Docs](https://lmstudio.ai/docs/developer)
3. [LM Studio System Requirements](https://lmstudio.ai/docs/app/system-requirements)
4. [NVIDIA Blog: Accelerate Larger LLMs Locally on RTX With LM Studio](https://blogs.nvidia.com/blog/ai-decoded-lm-studio/)
5. [LM Studio GitHub](https://github.com/lmstudio-ai)
6. [Ollama Pricing & Features](https://ollama.com/pricing)
7. [Open WebUI GitHub](https://github.com/open-webui/open-webui)
8. [LMDeploy GitHub](https://github.com/InternLM/lmdeploy)

---

*My name is Mykhailo Kapustin. I'm Co-Founder & CTO at ASRP, where we're building transatlantic research infrastructure for AI, blockchain, and consciousness research. If you're working on local AI infrastructure or want to discuss agent architecture, find me on [GitHub](https://github.com/Kapustin2000) or [LinkedIn](https://www.linkedin.com/in/mykhailo-kapustin-55885612a/).*

*This article is part of the ASRP research publication series. For more technical deep dives, visit [ASRP.science](https://asrp.science).*
