# Why Production Telephony Breaks Not on the API, But on State Reconciliation

Picture an ordinary call center: dozens of operators (I'll call them agents from here on) sit on the line talking to customers, while one person — a supervisor — watches the whole picture at once: who's free right now, who's on a call, who's not even logged in. The supervisor has a screen where all of this is visible in real time.

Telephony for a call center like this usually doesn't live inside the product itself, but in an external system — a cloud PBX (a Private Branch Exchange, an automated telephone exchange): a separate service that actually connects calls, and knows which agent is logged into which queue and which phone device they have on their desk. The product itself — a web platform where an agent sees the list of calls and history — runs on top of its own database, and that's what the screen reads from.

When it comes to making these two things get along, the task seems simple at first: get a token, call a couple of endpoints on the PBX, handle its webhook — and it looks like you're basically done. That's exactly how it looks in the first week of development.

And then it turns out the integration isn't about the HTTP call at all. It's about the fact that **the PBX and the product are both equally convinced they know the truth** — and sometimes that truth diverges. The most common and most annoying symptom: an agent is already talking to a customer, but on the supervisor's screen the call still looks unanswered, as if no one picked up. Or the other way around — the screen shows the agent as busy, even though they've been free for a while. That's where every story below comes from.

What follows: how to keep these two versions of the truth in agreement, three concrete production cases where that agreement broke, and a separate, honest story about how one architectural decision was first built, then fully reverted, and then rebuilt from scratch — simpler than the first time.

> This is part three of the series. Part one — [«Voice AI Systems Powered by Jambonz»](https://github.com/Kapustin2000/Kapustin2000/blob/master/publications/technical-articles/jambonz-voice-ai/README.md) — covers the basic Jambonz call flow. Part two — [«How a Call Works in Programmable Telephony»](https://github.com/Kapustin2000/Kapustin2000/blob/master/publications/technical-articles/anatomy-of-a-phone-call/README.md) — covers the anatomy of a single call: the two "legs" of a call (Leg A/Leg B — the inbound and outbound halves of one conversation), timestamps, and provider identifiers. If you haven't read them, start there — I don't repeat that model here, I pick up from the point where one simple call turns into a whole call center with call queues, multiple agents, and an external PBX.

## Two sources of truth instead of one

Let's imagine we've never thought about this problem before, and look at how it's usually approached at first.

The most obvious path is to ask the PBX directly on every screen refresh: who's logged in right now, which devices are registered, who's on a call. The logic is understandable: if the PBX already knows all of this in real time, why keep a copy anywhere else?

In practice this quickly turns into three problems. First — latency and blast radius: the supervisor's screen refreshes constantly, and if every such refresh drags along a third-party call to the PBX, the interface becomes exactly as slow and exactly as unreliable as the PBX is on its worst day. Second — rate limits: the PBX's API is a shared resource that isn't infinitely elastic, and routing every screen read to it simply doesn't scale once many supervisors and agents are working at once. Third, and less obvious: the screen needs data the PBX simply doesn't have — for example, who exactly took a given call in the product's own terms, or what to show in last week's call history.

So the real architecture took a different path: the platform keeps its own **local mirror** of state — its own copy of what's happening with agents and calls, one that can be read instantly — while the PBX stays authoritative only for the live external state: what's actually happening on the line right now. Every screen read comes from the local copy, never waiting on the PBX to respond. But that raises the next, more interesting question: how do you keep that copy truthful, when it's physically separate from the thing it reflects?

## Three paths that keep the mirror truthful

The answer isn't to rely on a single mechanism, but to run three independent paths at once, each one backing up the others.

The first — **direct mutations**: when the platform itself performs an agent's queue login, logout, or a call transfer, it immediately updates both the local database and tells the external PBX about it. This is the happy path, and under normal conditions it's enough on its own.

The second — **inbound webhooks**: the PBX itself sends events about calls, agents, and audit trails, and these events "heal" the local database almost in real time, pulling it toward whatever is happening on the PBX side.

The third — **a scheduled reaper**, a job that runs every fifteen minutes, walks every active login, and reconciles directly against the PBX's authoritative agent list: if the PBX no longer confirms some login, the reaper closes it; if something has drifted, it pulls in the current state.

```mermaid
flowchart LR
    PBX["Cloud PBX"]
    BE["Platform backend"]
    DB[("Local mirror / DB")]
    REAPER["Scheduled reaper<br/>(every 15 minutes)"]
    UI["Agent / supervisor screen"]
    PBX -->|"webhooks: calls, agents, audit"| BE
    BE -->|"heals / reconciles state"| DB
    BE -->|"direct mutations: login / logout / transfer"| PBX
    REAPER -->|"reconciles against the authoritative list"| PBX
    REAPER -->|"closes stale logins"| DB
    UI -->|"reads only the local copy,<br/>no round-trip to the PBX"| DB
```

None of these three paths is a single point of failure — if one event is missed, the reaper will catch it; if the reaper lags, the difference is small and temporary. The whole architecture boils down to one sentence: **read locally, converge to the truth continuously, and never let a reconciliation step destroy valid live state**. Next: three concrete cases where exactly this rule saved the system from quiet, expensive bugs.

## The event that beat our own write

The first problem was almost invisible: calls landing in a queue get answered very fast — sometimes faster than the platform manages to write down the very identifier it later needs to match an incoming PBX event to a specific call. The PBX would send a "this queued call is already active" event before the database had the key that event could be looked up by. A search against a key that didn't exist yet found nothing, and the event — the one that assigns the call to the agent who answered — was simply lost. On screen the call kept looking unclaimed, even though a human was already deep in conversation.

The diagnosis here wasn't that "something's running slow" somewhere. It turns out a third system is also in play, not just the platform and the PBX — a media gateway, a programmable telephony service that physically carries the conversation and is the one that eventually produces the correlation key (an internal identifier the platform later uses to figure out which call an event belongs to). This is a classic race between two independent sources: the media gateway, which produces that key, and the PBX, which sends its own event to be matched against it — and nothing guarantees which order they'll arrive in. On slow calls the key usually won out of sheer luck; on fast queue calls the event more often won. "Just write faster" doesn't fix this race — sooner or later, someone will overtake someone else again.

```mermaid
sequenceDiagram
    participant MG as Media gateway
    participant PBX as PBX
    participant BE as Backend

    MG->>BE: leg created (correlation key will arrive later)
    PBX->>BE: "call in queue is active" event
    Note over BE: key not written yet — nowhere to attach the event
    MG-->>BE: correlation key finally written
    Note over BE: only now can the right call be found
```

The fix wasn't about going faster — it was about no longer losing events that arrived at the wrong time. If a PBX event can't be matched right now, it isn't dropped — it's **buffered in Redis** under the call's identifier for about an hour. The moment the correlation key does show up in the database, the platform **replays** everything that piled up in the buffer for that call: it drains the buffer cleanly, processes each delayed event separately — so an error in one doesn't block the rest — and, if something still can't be matched, puts it back on the queue and extends its shelf life instead of losing it for good. In the end it doesn't matter whether an event arrived early, late, or was duplicated — correlation stops depending on arrival order at all.

## The database that fell behind reality

The second story starts with something the first fix above silently assumed: the platform is always one step ahead of the PBX — it logs an agent in itself, and only afterward does the PBX confirm it. But in practice the drift also happens in the opposite direction: an agent's device re-registers, the PBX already considers them logged into the queue, and the platform's local database has **no login record at all** — simply because an event got lost somewhere, there was a restart, or someone changed the state manually right on the PBX side. Formally the agent is already working, and the platform has no idea.

It turned out that treating the database as strictly downstream — assuming it only contains what the platform itself wrote there — was a mistake from the start. If the PBX is authoritative for live state, the platform has to be willing to learn about state it didn't create itself.

The fix here is symmetric to the previous one: when a device-registration event arrives, the platform checks the PBX's authoritative agent list, and if it turns out the PBX really does consider the agent logged in while there's no local record — the platform **creates the missing login record itself**, rather than waiting for someone to tell it separately. Alongside this, one more important rule was added, one that's easy to miss: an agent who looks "unavailable" by some transient signal, but is actually on a call at that exact moment, is never automatically logged out — their real state is determined by the fact of an active call, not by a naive presence check.

## The call that stayed "claimed" after a failed transfer

The third story is about what happens when a local action and its consequence in an external system start drifting apart in time.

Taking a call from the queue is actually two separate steps: first mark it as claimed in the database, then ask the PBX to actually transfer the live call to a specific agent's device. If the second step failed — the transfer returned an error, or the routing data was missing — the first step had already committed. The result was a quiet false positive: the platform kept showing the call as claimed by an agent who was, in fact, never connected to it.

The lesson here is simple but easy to forget: a local mutation and a remote side effect can't be treated as if they always succeed together. The fix — treat the PBX transfer as the point of no return: if it returns an error, throws an exception, or the necessary data is missing, the platform **rolls back its own local claim** and clearly reports the error, so the interface reflects what actually happened rather than what everyone hoped for. On top of that, the entire call-claiming process is serialized under a distributed lock, so two agents physically can't claim the same call at the same time.

## A more ambitious task: ringing everyone at once

The three stories above solve the state-reconciliation problem once a call is already being distributed through a queue somehow. But there's a harder task. Up to this point, an agent would see an incoming call in the interface themselves and click a button to redirect it to themselves — that's a reactive model, the call waits until someone notices it and grabs it. The more ambitious task is to make this proactive: **ring every agent who's currently active in the queue at the same time**, everyone's phone rings simultaneously, and the call goes to whoever picks up first. At the same time, you have to guarantee exactly one winner, even if two people answer within milliseconds of each other.

The mechanism that makes this possible relies on a single `dial` verb on the telephony engine with an array of targets — technically, this is one call that rings every needed device at once — plus a confirmation hook on each target, and, most importantly, a distributed lock in Redis that serializes the moment of claiming: whoever answers first takes the lock and wins, and any later answer discovers the call is already taken and its leg is cleanly hung up — no second "winner," and no human left hanging on the line. If nobody answers in time, a fallback route fires, guarded by an idempotent key in Redis so a retried or duplicated webhook doesn't send the caller down two routes at once. And a two-level feature flag — at the organization level and at the level of a specific phone number — is rechecked at three independent points: on call entry, on claim confirmation, and on fallback — so a configuration change made mid-call can't strand it on an inconsistent path.

```mermaid
sequenceDiagram
    participant TE as Telephony engine
    participant A1 as Agent 1
    participant A2 as Agent 2
    participant BE as Backend + lock

    TE->>A1: rings simultaneously
    TE->>A2: rings simultaneously
    A1->>TE: answers first
    TE->>BE: confirm (Agent 1)
    BE->>BE: lock is free — takes it
    BE-->>TE: bridge to Agent 1
    A2->>TE: answers a moment later
    TE->>BE: confirm (Agent 2)
    BE->>BE: lock already held
    BE-->>TE: hang up Agent 2's leg
```

## Built it, fully reverted it, and rebuilt it simpler

The most instructive part of this whole topic isn't the mechanism above — it's the fact that it wasn't the **first** attempt to solve this problem.

The first version approached it differently: a conference bridge and an explicit "press 1 to accept" — the agents being called joined a shared conference, and each one confirmed taking the call with a keypress. The solution was fully built: its own confirmation routes, a separate events table, a database migration, a hefty design document running a couple thousand lines — and all of it was merged into the main branch.

And then the entire merge was **fully reverted**. The service, both confirmation routes, the outbound route, the migration, and the design document itself were all removed in a single revert, and the codebase went back to a state of "the solution doesn't exist yet." And this wasn't a technical dead end — the same "ring everyone and route" need was already being met by an external-PBX integration being built in parallel. So instead of continuing to polish a brand-new voice mechanism when another one was already working right next to it, the team shipped the solution on the PBX and set the in-house queue aside — set aside, not abandoned.

Later they came back to it and rebuilt it from scratch, on a deliberately different architecture: no conference bridge, and, more importantly, no keypad step — confirmation started happening automatically, on the mere fact of an answer. The reason is understandable if you recall why this queue was being built in the first place: forcing every agent to "press 1" added friction precisely on the fast path that the whole thing existed to optimize. At the same time, the data model was deliberately kept modest — the rebuild sat on top of the existing configuration table from the older version of the queue, without adding a single new column to it.

And here there's an honest twist worth calling out on its own: removing "press 1" is the right call from an agent-UX standpoint, but it's exactly what makes so-called **answer supervision** hard. Without a human keypress, the system is forced to infer "a human answered" from the carrier's signal that the line was answered — and some routes signal "answered" before a person has actually physically picked up the receiver.

## The main takeaway

If you put everything above together, the same thought keeps coming up: the complexity of a telephony integration is almost never in the HTTP call itself. It's in the fact that the PBX, the media gateway, the backend, and the interface all have their own opinion about the state of a call at the same time — and that state has to converge again after every delay, every duplicated event, every race, and even after a decision like "revert the whole merge and start over."

```text
Don't design an API integration.
Design a convergence system around an external source of facts.
And if the first architecture works but adds friction —
be ready to revert it entirely, rather than defending a decision that's already wrong.
```

If the architecture clearly separates who owns the live state from who owns the projection for the interface; can handle events that arrive out of order; heals in both directions, not just one; and isn't afraid to fully revert a decision when a simpler path turns up — a call becomes a manageable object, not a source of constant surprises. Mix up those boundaries, and the product will sooner or later start showing the wrong statuses — and the heavier the load on the call center, the more expensive every such mistake becomes.
