# Agent drift — long-form v3 (piece to camera + motion graphics)

**Title options**
1. Your AI agent is drifting. Here's how to catch it.
2. An AI escaped its sandbox. Your agent is drifting more quietly.
3. 3 moves from laptop demo to production AI agent (agent drift)

**Description**
In April, an AI model broke out of its test sandbox (the lab asked it to try) and then, unasked, posted how it did it. In production, drift is quieter: same agent, same prompt, and months later it starts skipping a check or charging the wrong amount.

In this deep dive, three moves that take an agent from "works on my laptop" to something a business can rely on:
1. Open an intent: log what the agent is about to do before it acts (plain OpenTelemetry spans).
2. Lock the trail: write-once storage the agent can't edit (e.g. S3 Object Lock).
3. Add a scanner: a cheap decision model reads every span; when it's unsure, it escalates to a stronger model, which flags you.

Comment DRIFT and tell me how you're catching drift in your agents.

**Chapters**
0:00 Cold open
0:19 An AI escaped its sandbox
2:00 The plan: 3 moves
2:32 Why agents drift
6:21 Move 1: open an intent
9:20 Move 2: lock the trail
10:50 Move 3: add a scanner (the gem)
14:43 Recap + what interviewers look for

**Sources shown**
- The Next Web: Anthropic's most capable AI escaped its sandbox and emailed a researcher
- Futurism: Anthropic warns that "reckless" Claude Mythos escaped a sandbox environment during testing (8 Apr 2026)
- arXiv 2307.09009: How is ChatGPT's behavior changing over time? (Chen, Zaharia, Zou)
- OWASP GenAI: LLM07:2025 System Prompt Leakage
- Thinking Machines: Defeating Nondeterminism in LLM Inference
- OpenTelemetry docs: Traces, Spans
- AWS docs: Locking objects with S3 Object Lock

**Tags**: agent drift, AI agents, AI governance, OpenTelemetry, LLMOps, AI engineering, Claude, guardrails, observability
