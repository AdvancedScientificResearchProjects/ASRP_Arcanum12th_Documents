# The Voice AI Agent That Doesn't Own the Phone Call: Four Channels, Honest Constraints, and an Agent That Calls Itself

When people say "voice AI agent," they usually picture the same thing: a microphone, a bit of magic, and a model that answers back almost like a human. In a demo it looks great — ask a question, get an answer, everything works.

But demos and production are different worlds. In a demo there's one agent, one call, and if something goes wrong you just try again. In a real call center, that same agent gets embedded into a live stream of calls: an IVR — a voice menu like "press 1 to talk to an operator" that a caller goes through before hearing a real person — has already done its part before the agent, a real human has to pick up after it, and somewhere between the two there are events, webhooks, and decisions that determine whether the call ends up where it's supposed to.

What follows is the story of one such integration: a telephony platform for freight logistics, where a voice AI agent was part of a real call flow, not a standalone demo. We'll walk from the simple question "why an agent at all" to the architecture that keeps it under control, through the story of one important product decision — and end with how to actually know an agent works, rather than just looking like it does.

> This is part four of the series. Parts one and two — [«Voice AI Systems Powered by Jambonz»](https://github.com/Kapustin2000/Kapustin2000/blob/master/publications/technical-articles/jambonz-voice-ai/README.md) and [«How a Call Works in Programmable Telephony»](https://github.com/Kapustin2000/Kapustin2000/blob/master/publications/technical-articles/anatomy-of-a-phone-call/README.md) — cover the basic Jambonz/SIP layer: how a call enters the system at all, and what Leg A/Leg B mean. Part three — [«Why Production Telephony Breaks Not on the API, But on State Reconciliation»](../final-production-telephony-state-machine/content.md) — covers the PBX queue and state reconciliation. If you haven't read them, start there: I won't re-explain those basics here, I'm picking up from the point where the voice model becomes a participant in the call, rather than a separate application.

## The weak point wasn't the call itself — it was the first minute of the conversation

Before talking about AI, it's worth understanding what problem it was actually solving.

The platform in question, with no AI involved at all, already did a decent job enriching a call: as soon as a carrier (a trucking company physically hauling the freight) dialed in, the system checked the caller's number against its own databases, checked whether it was tied to a known trucking company, and ran the caller through a classic IVR menu — "enter your load number" — before handing the call to a live operator.

The problem wasn't this mechanism itself, but what it left behind. By the time the operator picked up, they already knew **who** was calling and **which load** was in question — but not **why** the person had called at all. And if the caller called back, the conversation started from zero every time, as if for the first time: the rigid menu didn't remember previous calls, and it had no way to ask a follow-up question if the caller didn't remember the exact number and instead described the situation in their own words — "I'm the driver picking up a load in Chicago tomorrow."

The task for the AI agent was framed exactly that way: not to replace the operator, but to establish the missing facts **before** the operator joins the conversation, and to carry that collected context through the handoff instead of losing it halfway.

## The voice model is a participant in the call, not its owner

The first thing worth understanding about an integration like this: the voice model doesn't "take over" the call entirely. The model itself doesn't live inside the platform's backend — it lives with a separate, external speech-AI provider, a specialized service that knows how to carry on a voice conversation. The backend simply connects this external participant to an already-existing call — as one more conversational partner with fairly narrow authority, not as the new owner of the whole conversation.

In practice this means the voice-AI provider and the platform's backend don't talk over a single channel — they talk over **four independent channels**, each with its own role:

```mermaid
graph LR
    subgraph Gateway["Telephony gateway"]
      J[Call audio stream]
    end
    subgraph AI["Voice AI provider"]
      U[Model / agent]
    end
    subgraph Backend["Platform backend"]
      T[Tool endpoints]
      W[Webhook handler]
      D[Data connection]
    end
    J <-->|"1 · Audio — WebSocket, 8 kHz,<br/>bidirectional"| U
    U -->|"2 · Tool calls — HTTP:<br/>agent looks up data, reports events"| T
    U -->|"3 · Lifecycle webhooks — HTTP:<br/>started / joined / ended"| W
    U <-->|"4 · Data connection — WebSocket:<br/>transcripts, control messages"| D
```

The first channel is the actual audio stream between the telephony gateway and the AI — what the caller actually hears and says. The second is HTTP requests from the model to the backend: the agent looks up data and reports what's happening — what it understood, what it found. The third is separate HTTP events about the call's lifecycle (started, joined, ended), which the backend receives independently of how the conversation itself is going. The fourth is another WebSocket connection, this one for transcripts and control messages: what the operator sees and what ends up in the history.

Why split this across four different channels at all, when a single one would do? The reason is simple: mix everything into one connection, and any failure becomes impossible to diagnose. With a single channel for everything, when something breaks you only see "something's wrong with the AI" — you can't tell if it's the audio, a tool, or a lost event. Split into channels, and every failure localizes itself: an audio glitch doesn't look like a business-logic failure, a failed tool call doesn't look like an audio problem, and the "call started/ended" event keeps reaching the backend even if the conversation itself went sideways.

This split is also where the system's main architectural rule comes from — who owns what:

```text
The telephony gateway owns the call leg and the audio stream.
The voice model owns the dialogue.
The backend owns session state, policy, and routing.
```

In practice this means the tools the model is allowed to call — searching for a business object (say, a load) and reporting what happened in the conversation — are deliberately narrow in scope. The model can **report** what it understood and what it found. The decision — continue the conversation, transfer the call to the operator queue, or hang up — is always made by the backend, never by the model. What's more: once the conversation reaches a terminal point, the model calls the tool **silently** and goes quiet — everything the caller hears after that is spoken by the backend. Voice and data are deliberately kept on separate planes: what the model says and what the system decides must never be the same step.

## From one large agent to several small ones

The most interesting decision in this story wasn't technical — it was a product decision, and the team didn't arrive at it right away.

At first there was a narrow agent with two tools — it did exactly one thing: find the right load by voice. The team then decided to expand its capabilities, and a single large agent emerged that simultaneously classified eight types of caller intent, identified who was calling and on whose behalf, tracked load status — and generally tried to handle the whole first phase of the conversation by itself.

The logic made sense: if the agent can already do a lot, why not teach it everything? In practice it went the other way. As one agent's scope of responsibility grew, the quality of every individual task started to **decline**. A broader mandate didn't make the agent smarter — it made it weaker across the board all at once: it confused intents more often, held focus worse, and made mistakes in places it hadn't made them before, back when it was doing just one thing.

```mermaid
flowchart LR
    V1["v1<br/>narrow agent<br/>2 tools"]
    V2["v2<br/>one large agent:<br/>intent + WHO + WHAT<br/><i>quality drops as scope grows</i>"]
    V3["Decision:<br/>decompose into<br/>several agents"]
    V4["v4 · pilot<br/>first narrow agent<br/>from the new system"]
    V1 --> V2 --> V3 --> V4
```

This is where a decision worth remembering was made: instead of continuing to "tune" one giant prompt further, the system was decomposed — split into several narrow agents, each owning one specific task and able to hand the call off to the next agent, until the call reaches a human. What actually shipped to production was exactly the first, narrowest slice of that system — an agent that does one thing, and does it well.

The lesson here is broader than this one project: if you're expanding a voice AI agent's capabilities and quality metrics start slowly creeping down, that's not always a signal to "improve the prompt one more time." Sometimes it's a signal that the task needs to be cut into several agents, rather than tuned further as one.

## Why an agent can't just make data up

Before showing what actually broke in practice, it's worth explaining where trust in an agent like this actually comes from — because it's not built on "the model is good," but on a few hard structural constraints.

The agent **can't end the call** itself — that's always the backend's decision. It **can't store found data in its own memory** — everything it learns is immediately handed off to the backend, and the next time around the agent doesn't "remember" it on its own, it gets it again through the same chain of tools. It **can't introduce facts the caller never stated** — there's a strict "use only what was explicitly said" policy, applied field by field. And finally, the search for the relevant object runs through an ordinary REST call to the platform's database, **not** through the model's own vector store — meaning the result is deterministic and verifiable, not just "sounds about right."

These four constraints are exactly what makes possible the thing people often talk about in the abstract — "the agent doesn't hallucinate." In practice, that's not a property of the model itself, but a consequence of it simply never being given the room to make things up.

## Four problems no demo will ever show you

Even with these constraints, real-world operation surfaced several problems that never show up in a demo call — simply because demos are usually recorded in a quiet room, with clear diction, and no time pressure.

The first problem: **numeric identifiers don't survive the phone line.** When a person reads out a long string of digits over an imperfect connection, something gets dropped or transposed. Analysis of real calls flagged this as a recurring failure, and it directly shaped the decision from the previous section: keep the production agent narrow, rather than asking one broad classifier to correctly recognize an identifier, an intent, and an object in a single pass — exactly where mistakes are easiest to make, the agent had nowhere to absorb the error. The fix chosen wasn't technical (nobody tried to fix the audio) — it was behavioral: if confidence in a recognized number falls below a threshold, the agent honestly asks again instead of guessing.

The second: **natural-language dates don't parse the way people say them.** "Tomorrow," "next Friday" — obvious to a human, ambiguous to a model unless the date is anchored to something. An earlier version sometimes passed the caller's words straight into a tool call as-is, or resolved a relative date against the wrong reference point. The fix turned out to be simple: an explicit anchor to the call's actual date was added to the prompt, along with a conversion table like "tomorrow → today + 1 day → `2026-07-21`," with side-by-side correct/incorrect parsing examples. Date normalization became a hard rule that fires before the value ever reaches a tool, rather than an inference the model makes on the fly.

The third: the agent **sometimes made up details the caller never mentioned.** The most obvious hallucination risk — inventing the search object itself — is already structurally ruled out by the constraints above. But a smaller issue showed up: the agent would sometimes fill in a field itself, say a destination, that the caller hadn't actually said, simply inferring it from context because "it's obvious anyway." The fix was the same blunt data policy: populate only the fields that were explicitly stated, even when the missing value seems obvious.

The fourth, and arguably the most practical: **tool-call latency creates dead air.** Every tool call is a network round trip, and even a few hundred milliseconds of silence on a live phone call sounds to a human like a dropped connection. The fix wasn't technical (nobody chased a faster API) — it was behavioral: the agent says a short bridging phrase — something like "found it, one second" — **at the same time** it fires off the tool call, not after. Voice and the tool call run in parallel. Getting the order wrong — silently calling the tool first and speaking only after the response comes back — is explicitly flagged as incorrect behavior in the prompt's own examples: silence during a wait sounds like a delay, even when the underlying call is actually fast.

None of these four problems were visible while the system was run against prepared scenarios. All four only turned up once it was tested against real calls.

## How do you actually know the agent works: it calls itself

This raises an obvious question: if a demo shows nothing, and problems only surface on real calls, how do you even test an agent like this before it reaches real users?

Iterating on a voice agent by hand is slow and tedious: call it, talk to it, guess what went wrong, tweak the prompt, call again.

```mermaid
flowchart LR
    A["1 · Set a topic / scenario"] --> B["2 · Agent calls itself<br/>(direct to the provider<br/>or the full platform cycle)"]
    B --> C["3 · Monitor live:<br/>what the agent 'thinks', which tools fire"]
    C --> D["4 · Analyze the session:<br/>transcript, calls, patterns"]
    D --> E["5 · Check against the scenario:<br/>expected fields and events"]
    E --> F["6 · Edit the agent:<br/>prompt / tools"]
    F --> A
```

The practice that closes this loop is a separate testing framework that lets the agent, in a sense, develop itself. It calls itself — either directly to the voice-AI provider, bypassing the telephony gateway, which is fast and convenient for debugging, or through the platform's full cycle, which is closer to real behavior. The conversation is monitored in real time, and afterward the session is checked against pre-defined expectations: what intent should have been recognized, which fields should have been extracted, which tools should have fired, whether the agent went quiet after the terminal event, as it's supposed to. Based on the results, a prompt or tool-set change can be proposed programmatically.

It was exactly this corpus of test sessions that surfaced the first two problems from the list above — the digit errors and the date-parsing errors. Manual QA would most likely never have caught them, while on real calls they were quietly eating into quality metrics.

## The main takeaway

Put it all together, and a simple picture emerges. A production voice AI agent is useful not because "the talking model is good," but because there's an architecture built around it where every participant's role is clearly defined: the telephony gateway owns the call, the model owns the dialogue, the backend owns state and policy, and all the channels between them are split by purpose rather than dumped into a single connection. When one agent's scope of responsibility starts growing and quality drops along with it, the answer is more likely decomposition than a longer prompt. And the only truly reliable way to know a system works isn't a demo or a manual check — it's rigorous self-testing, which will sometimes honestly tell you: the problem wasn't the model's intelligence, it was that the digits didn't survive the phone line.

```text
Let the voice model talk.
Don't let it own the call.
When one agent's scope grows, split it — don't just rewrite the prompt.
Test it as rigorously as the rest of your production code.
```
