<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app"><img src="./assets/hero.svg" width="880" alt="Chandan Kumar, Agentic AI Engineer, Deloitte USI cyber team. I take AI from problem to production." /></a>

</div>

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="https://img.shields.io/badge/View_Engineering_Work_→-6EC63A?style=for-the-badge&logoColor=black" alt="View Engineering Work →" /></a>
&nbsp;
<a href="https://chandan-kumar-ai-engineer.vercel.app/Chandan_Kumar_Forward_Deployed_Engineer_Resume.pdf"><img src="https://img.shields.io/badge/Download_Resume-111111?style=for-the-badge&logoColor=6EC63A" alt="Download Resume" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan"><img src="https://img.shields.io/badge/GitHub-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub" /></a>
&nbsp;
<a href="https://www.linkedin.com/in/rav-chandan-kumar-singh-767374315/"><img src="https://img.shields.io/badge/LinkedIn-111111?style=for-the-badge&logoColor=6EC63A" alt="LinkedIn" /></a>
</p>

<div align="center">

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app"><img src="./assets/social/portfolio.png" height="68" alt="Portfolio" title="Portfolio" /></a>
&nbsp;&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/rav-chandan-kumar-singh-767374315/"><img src="./assets/social/linkedin.svg" height="68" alt="LinkedIn" title="LinkedIn" /></a>
&nbsp;&nbsp;&nbsp;
<a href="https://www.youtube.com/@aiwithrav"><img src="./assets/social/youtube.svg" height="68" alt="YouTube" title="YouTube" /></a>
&nbsp;&nbsp;&nbsp;
<a href="https://www.instagram.com/ai_with_rav/"><img src="./assets/social/instagram.svg" height="68" alt="Instagram" title="Instagram" /></a>
&nbsp;&nbsp;&nbsp;
<a href="https://x.com/aiwithrav"><img src="./assets/social/x.svg" height="68" alt="X" title="X" /></a>
&nbsp;&nbsp;&nbsp;
<a href="mailto:ravchandan15@gmail.com"><img src="./assets/social/gmail.svg" height="68" alt="Gmail" title="Gmail" /></a>
</p>

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#experience"><img src="./assets/iitp-card.svg" width="860" alt="M.S. in Artificial Intelligence and Cyber Security, Indian Institute of Technology Patna. Pursuing, from Jan 2027." /></a>

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="./assets/banners/01-products.svg" width="880" alt="Step 1 of 7: My Products" /></a>

</div>

<div align="center">

<img src="./assets/heads/projects.svg" width="880" alt="Projects: Systems I have built" />

</div>

<div align="center">

<a href="https://aurawithrav.com"><img src="./assets/projects/01-aura-with-rav.svg" width="880" alt="Aura with Rav: 16 AI agents write a personal reading in 23 Indian languages." /></a>

</div>

<p align="center">
<a href="https://aurawithrav.com"><img src="https://img.shields.io/badge/Visit_Live_Product-aurawithrav.com-6EC63A?style=for-the-badge&logoColor=black" alt="Visit Live Product-aurawithrav.com" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>6 problems solved</code></summary>

**Problem** &nbsp; People want numerology and astrology readings in plain language, without jargon, and they want to ask their own questions.

**Constraint** &nbsp; It is a public product: real sign-ups, untrusted input, AI cost and speed, and readings that must not make up facts.

**Decision** &nbsp; Angular on Vercel, and a Docker FastAPI + LangGraph backend on Render. Every reading passes security checks, expert agents, a fact check, a grammar check and a human approval before release.

**Result** &nbsp; Live at aurawithrav.com on its own domain, with HTTPS, sign-up and health monitoring. I own it end to end, from the first idea to keeping it running.

| Problem | How it was solved |
|---|---|
| 16 agents working together without conflicts | LangGraph runs the agents as a graph: each agent is a node, and the edges decide what runs next |
| Multi-tenant SaaS — 3 roles (USER / ADMIN / SUPERADMIN) | JWT Bearer + X-API-Key dual auth, role-based route guards, 76 auth tests |
| Finding the right facts for spiritual questions | Hybrid RAG with multi-query expansion, so unclear questions still find the right facts |
| The AI making things up in sensitive predictions | G1–G5 guardrails: rate limit, injection detection, PII filter, faithfulness gate |
| Reports in 23 Indian languages | Language-aware prompt templating + dynamic PDF rendering per locale |
| Reliable tests that do not call the real LLM | 415 tests that finish in seconds, not minutes. They cover the full stack with a mock LLM and never fail at random |

</details>

<details>
<summary><b>＋ Agent permissions</b> &nbsp;·&nbsp; <code>default deny</code></summary>

Default deny: anything not granted is refused, and every check is counted and logged. No agent can read a customer's email, phone or sign-in data.

<sub>Source: <code>fde/config.py → PERMISSION_MATRIX, checked by fde/permissions.py</code></sub>

| Who | Reads | Creates | Updates | Approves |
|---|---|---|---|---|
| **Question agent** | user question | normalized questions | — | — |
| **5 domain agents**<br/><sub>astrology, numerology, palmistry, tarot, vastu</sub> | birth profile, normalized questions, module inputs | domain readings | — | — |
| **Meta agent**<br/><sub>never sees raw birth details</sub> | domain readings | consolidated insights | — | — |
| **Remedy agent** | consolidated insights | remedies | — | — |
| **Admin review agent** | consolidated insights, remedies, past corrections | review draft | — | — |
| **Holistic agent**<br/><sub>the 14-chapter 360° report</sub> | birth profile | review draft | — | — |
| **Report agent**<br/><sub>🔒 final report needs a human first</sub> | review draft, remedies | final report | — | — |
| **Grammar agent**<br/><sub>wording only, may not change facts</sub> | final report | — | final report | — |
| **Translation agent** | final report | translated report | — | — |
| 🧑 **Human reviewer** | everything | past corrections | review draft, final report | final report |

</details>

<div align="center">

<img src="./assets/projects/01-aura-with-rav-demo.webp" width="880" alt="Walkthrough of Aura with Rav, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://aaina-ai.vercel.app"><img src="./assets/projects/08-aaina.svg" width="880" alt="Aaina: AI mirror for salons: one selfie, three haircuts, a care plan." /></a>

</div>

<p align="center">
<a href="https://aaina-ai.vercel.app"><img src="https://img.shields.io/badge/Visit_Live_Product-aaina--ai.vercel.app-6EC63A?style=for-the-badge&logoColor=black" alt="Visit Live Product-aaina--ai.vercel.app" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>8 problems solved</code></summary>

**Problem** &nbsp; Salons pick haircuts by guesswork, and customers cannot picture a cut on their own face before it is done.

**Constraint** &nbsp; A public app on free hosting: unknown visitors using a paid AI key, photo privacy, no GPU, and a server that sleeps when idle.

**Decision** &nbsp; Angular on Vercel, and a Docker FastAPI backend on Render. Seven agents run as a YAML-defined DAG with schema checks and rule-based fallbacks. Face shape is measured on the phone. Salons register, I approve them, and they sign in with a signed tenant key.

**Result** &nbsp; Live at aaina-ai.vercel.app in 11 languages. Tests against the live model found that it ignored a customer's dislikes in 3 of 15 consultations. The code now enforces that rule, and every check passes at 100% on each build.

| Problem | How it was solved |
|---|---|
| New features without touching core code | Agents, workflows and the intake form are YAML manifests; the engine runs any DAG in parallel |
| An LLM recommending cuts that do not exist | Answers are grounded in a style catalog with an audience filter, schema-checked, and fall back to rules |
| The model ignoring "never give me a fade" | Live evals caught it in 20% of answers; the catalog is now narrowed to what the customer allows before the model sees it, checked after, with one repair retry: 100% |
| Knowing how the agents behave in production | Ops panel: per agent step, how often the AI answer was kept, repaired or replaced, with p50 / p95 latency |
| The text model cannot see the photo | Face shape, hair color, length and beard are measured on the phone with MediaPipe and sent as data |
| Many salons on one paid AI key | Multi-tenant: register, owner approval, HMAC-signed tenant key + username; each salon isolated; daily caps; fails closed |
| Photo privacy for real customers | Explicit consent, measurement on the device, and the photo is never stored on the server |
| Free hosting that sleeps when idle | The app wakes the API as soon as someone lands, so it is ready by the last step |

</details>

<div align="center">

<img src="./assets/projects/08-aaina-demo.webp" width="880" alt="Walkthrough of Aaina, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://poultry-360.vercel.app"><img src="./assets/projects/09-poultry-360.svg" width="880" alt="Poultry 360: AI farm assistant: flock count, feed plans, health checks." /></a>

</div>

<p align="center">
<a href="https://poultry-360.vercel.app"><img src="https://img.shields.io/badge/Visit_Live_Product-poultry--360.vercel.app-6EC63A?style=for-the-badge&logoColor=black" alt="Visit Live Product-poultry--360.vercel.app" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan/poultry-360"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>7 problems solved</code></summary>

**Problem** &nbsp; Small poultry farmers in India count birds by hand, guess the feed, and get advice that is not in their language and has no source.

**Constraint** &nbsp; Farmers use cheap phones in a shed and read Bengali or Hindi. The app is public, on free hosting, with a CPU-only vision model and a paid AI key.

**Decision** &nbsp; One Docker image on Render: FastAPI serves the API and the Angular app. A YOLO11 ONNX model counts birds from a photo or video on the CPU. Every feed number comes from a published table, and the AI only explains it. Farms register, I approve them, and they sign in with a signed tenant key.

**Result** &nbsp; Live at poultry-360.vercel.app in 13 Indian languages, with read-aloud. Tests on 40 farmer questions found that problem reports in Hinglish went to the wrong place (only 5 of 13 were right). I fixed that to 100%, and raised the guard against made-up feed numbers from 78% to 100%.

| Problem | How it was solved |
|---|---|
| An AI telling a farmer a wrong feed number | Numbers come only from NRC and BIS tables with the source shown; the LLM explains them and never originates one |
| Counting birds without a GPU | YOLO11n exported to ONNX runs on the CPU in one 630 MB image; video samples frames and reports the best one |
| A count from the model that people trust blindly | Every bird is boxed as clear or uncertain, a likely range is shown, and the farmer confirms the number that is recorded |
| Farmers who do not read English | 13 Indian languages with read-aloud and picture-first screens; English first, each language falls back cleanly |
| Farmers texting in Hinglish | A router eval on English, Hindi and Hinglish questions runs in CI; it caught sick-flock reports sent to the chart path and fixed them |
| Many farms on one paid AI key and CPU | Multi-tenant: register, owner approval, HMAC-signed tenant key; daily caps per farm, per network and overall; fails closed on deploy |
| Free hosting that sleeps when idle | One-click sign-in link keeps retrying while the server wakes, and approved farms survive restarts with no database |

</details>

<div align="center">

<img src="./assets/projects/09-poultry-360-demo.webp" width="880" alt="Walkthrough of Poultry 360, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="./assets/projects/02-bench-resource-optimizer.svg" width="880" alt="Bench Resource Optimizer: Matches idle engineers to open roles and plans their upskilling." /></a>

</div>

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="https://img.shields.io/badge/Live_Demo-on_my_portfolio-6EC63A?style=for-the-badge&logoColor=black" alt="Live Demo-on my portfolio" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>8 problems solved</code></summary>

**Problem** &nbsp; Skilled engineers sit idle between projects (on the "bench"), while projects struggle to find people with the right skills.

**Constraint** &nbsp; Skills are vague, CVs cannot be trusted, and every AI call adds delay, cost and a chance of failure.

**Decision** &nbsp; Hybrid RAG (FAISS + BM25, HyDE, CRAG) with multi-agent planning, Redis caching, Kafka, SSE streaming and G1–G5 guardrails.

**Result** &nbsp; 222 tests · semantic caching · circuit breakers · injection detection · live streaming · memory that survives restarts.

| Problem | How it was solved |
|---|---|
| Accurate skill-to-role matching at scale | FAISS + BM25 + RRF + HyDE + CRAG + cross-encoder reranker — full hybrid stack |
| Repeated LLM calls drive up cost and delay | Semantic cache L1 (exact <1ms) + L2 (cosine ≥ 0.92) backed by Redis |
| CV text cannot be trusted and may hide attacks | G2 injection detection scans every CV before any LLM call reaches the model |
| One failing agent makes users wait until they time out | Circuit breaker: 5 failures → opens → graceful fallback in milliseconds |
| Agent memory is lost on every server restart | Write-through episodic memory to SQLite WAL — survives restarts |
| Slow plan writing freezes the screen | SSE streaming — Angular EventSource renders tokens live, TTFT under 1.5s |
| Role data is stuck in hard-coded JSON | Admin CRUD API + async FAISS/BM25 rebuild — live updates, zero downtime |
| Testing the whole enterprise stack | 222 tests that finish in seconds, not minutes, with no outside services needed in CI |

</details>

<details>
<summary><b>＋ Agent permissions</b> &nbsp;·&nbsp; <code>default deny</code></summary>

Default deny: anything not granted is refused, and every check is counted and logged. An agent can recommend a person for a role, but only HR decides staffing.

<sub>Source: <code>backend/fde/config.py → PERMISSION_MATRIX, checked by fde/permissions.py</code></sub>

| Who | Reads | Creates | Updates | Approves |
|---|---|---|---|---|
| **CV parser agent** | CV text | profile | — | — |
| **Role mapping agent**<br/><sub>🔒 staffing decision needs HR</sub> | profile, role catalog, search index, memory | role match | memory | — |
| **Planning agent** | profile, role match | learning plan | — | — |
| **Tracking agent**<br/><sub>rule-based</sub> | learning plan, progress | — | progress, readiness score, memory | — |
| **LLM judge**<br/><sub>scores quality, changes nothing else</sub> | role match, learning plan, evaluation input | quality scores | — | — |
| 🧑 **HR admin** | everything | roles, staffing decision | role catalog, search index | staffing decision |

</details>

<div align="center">

<img src="./assets/projects/02-bench-resource-optimizer-demo.webp" width="880" alt="Walkthrough of Bench Resource Optimizer, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="./assets/projects/03-agentic-growth-os.svg" width="880" alt="Agentic Growth OS: Drag-and-drop AI agents that run marketing campaigns." /></a>

</div>

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="https://img.shields.io/badge/Live_Demo-on_my_portfolio-6EC63A?style=for-the-badge&logoColor=black" alt="Live Demo-on my portfolio" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>4 problems solved</code></summary>

| Problem | How it was solved |
|---|---|
| Marketing agents must work together without overwriting shared data | LangGraph StateGraph — 5 agents as nodes, conditional edges, immutable state mutations |
| The system must get better with every run | Learning engine: similarity match past campaigns, apply rule-based improvements, log ROI delta |
| Non-technical users need to design agent pipelines by drawing them | SVG drag-and-drop canvas with animated edges showing live agent data flow |
| Campaign memory must be saved and searchable across runs | JSON campaign store with similarity matching — retrieves closest past run on new execution |

</details>

<div align="center">

<img src="./assets/projects/03-agentic-growth-os-demo.webp" width="880" alt="Walkthrough of Agentic Growth OS, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="./assets/projects/04-ai-content-factory.svg" width="880" alt="AI Content Factory: Topic in, finished YouTube video out. 11 agents." /></a>

</div>

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="https://img.shields.io/badge/Live_Demo-on_my_portfolio-6EC63A?style=for-the-badge&logoColor=black" alt="Live Demo-on my portfolio" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan/ai-engineer"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>6 problems solved</code></summary>

| Problem | How it was solved |
|---|---|
| 11 production stages must run as one reliable pipeline | LangGraph StateGraph — conditional entry (own-script bypasses research/review), review loop with revision budget, per-agent runs persisted with live WebSocket events |
| Voice APIs charge per character, so daily videos get expensive | Kokoro ONNX neural TTS runs fully on-device: model downloads once (~330MB), unlimited natural narration at ₹0 forever |
| Plain slide videos bore viewers | LLM designs a content-specific diagram for every slide (flow / steps / pillars / comparison) from that slide's own words — rendered locally with Pillow, synced to narration |
| The creator is hard-coded into the pipeline | Creator Profiles: per-person voice + avatar + photo, selectable per project. In-app training studio records audio/video in the browser — no external dashboards |
| Long renders with zero visibility — did it crash or is it working? | Every agent event persisted to SQLite AND broadcast over WebSocket — page refresh replays history then continues live, gap-free |
| Thumbnails looked amateur next to real YouTube videos | LLM designs headline / kicker / colors honoring creator instructions; Pillow composites the creator's photo with a soft fade — real CTR-grade thumbnails |

</details>

<div align="center">

<img src="./assets/projects/04-ai-content-factory-demo.webp" width="880" alt="Walkthrough of AI Content Factory, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://portfolio-quyi2c8kj-ravsinghchandans-projects.vercel.app"><img src="./assets/projects/05-runbookai.svg" width="880" alt="RunbookAI: Incident answers with zero made-up commands." /></a>

</div>

<p align="center">
<a href="https://portfolio-quyi2c8kj-ravsinghchandans-projects.vercel.app"><img src="https://img.shields.io/badge/Visit_Live_Product-portfolio--quyi2c8kj--ravsinghchandans--projects.vercel.app-6EC63A?style=for-the-badge&logoColor=black" alt="Visit Live Product-portfolio--quyi2c8kj--ravsinghchandans--projects.vercel.app" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan/ai-engineer"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>6 problems solved</code></summary>

**Problem** &nbsp; During an outage, engineers need the right commands, in the right order, under pressure.

**Constraint** &nbsp; A made-up kubectl command in the middle of an outage is worse than no answer at all.

**Decision** &nbsp; No RAG: commands are pulled out once, when a document is added, and returned word for word from SQLite. A NetworkX DAG keeps the steps in a safe order. Internal and official docs are ranked and checked for conflicts.

**Result** &nbsp; Zero made-up commands · safe step order · automatic conflict detection · 137 tests.

| Problem | How it was solved |
|---|---|
| An LLM making up kubectl commands during an outage | RAGless architecture: LLM extracts commands once at ingest, SQL returns them verbatim at query time — commands_source: "database" on every response |
| Step order is lost when documents are split up for RAG | NetworkX DiGraph built from depends_on links — topological sort guarantees safe execution order every time |
| Engineers do not know whether to follow the company runbook or the official K8s docs | Three-panel response: Internal (Priority 1) → Combined agreed steps (Priority 2) → Official fallback (Priority 3) — ranked, color-coded and flagged for conflicts |
| Number conflicts between internal and official docs go unnoticed | Conflict detector scans VALUE_CONFLICT, ORDER_CONFLICT, MISSING_STEP, EXTRA_STEP via regex — populates runbook_conflicts table, surfaced in UI with severity + recommendation |
| Official Kubernetes docs are outside the system | K8s docs scraper pulls 10 pages from kubernetes/website GitHub raw markdown, LLM extracts steps, stored as source_type=official — 22 total runbooks |
| Engineers run every step one by one, even when some could run together | NetworkX parallel_groups finds the steps that can run at the same time (for example, Steps 4 and 5) and shows them in the Execution Graph tab |

</details>

<div align="center">

<img src="./assets/projects/05-runbookai-demo.webp" width="880" alt="Walkthrough of RunbookAI, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="./assets/projects/06-universal-agent.svg" width="880" alt="Universal Agent: One AI agent that plugs into any app." /></a>

</div>

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app/#projects"><img src="https://img.shields.io/badge/Live_Demo-on_my_portfolio-6EC63A?style=for-the-badge&logoColor=black" alt="Live Demo-on my portfolio" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan/ai-engineer"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>6 problems solved</code></summary>

**Problem** &nbsp; Every app needed its own chatbot, so the same agent code was copied across four products.

**Constraint** &nbsp; Different stacks (FastAPI, Angular, React, plain HTML), different domains, and no lock-in to one LLM provider.

**Decision** &nbsp; One agent core; domain, persona and tools set in YAML; an LLM abstraction layer; SDKs for each frontend.

**Result** &nbsp; Build once, configure per domain: one engine serves four apps, and switching LLM providers takes one line of config.

| Problem | How it was solved |
|---|---|
| Every project needs its own chatbot, so agent code is copied across 4 apps | Single universal agent core — swap domain persona via YAML only. AstroIntel, Bench, RunbookAI, Agentic Growth OS all share the same engine |
| Locked to one LLM provider: switching from GPT-4 to DeepSeek means rewriting code | LLM abstraction layer: change one line in config.yaml to switch providers. No code changes. Tested with DeepSeek, Claude, GPT-4, Ollama |
| Frontend teams need a chat UI but cannot set up a backend | JS SDK: one <script> tag in any HTML page. Angular service adapter. React hook + widget. All pointing at the same FastAPI backend |
| The agent needs domain knowledge without a full RAG pipeline | YAML extra_facts inject structured knowledge directly into system prompt. Optional FAISS knowledge base for heavy document use cases |
| Chat history is lost on every page reload | Per-session in-process memory store with TTL. Sessions auto-expire, history carried across messages within session |
| Multi-app deployment — each app needs its own persona and tools | 5 pre-built configs: astrointel, bench, runbookai, agentic, universal. Each sets name, persona, tools, CORS origins independently |

</details>

<div align="center">

<img src="./assets/projects/06-universal-agent-demo.webp" width="880" alt="Walkthrough of Universal Agent, one step at a time" />

</div>

<br/>

<div align="center">

<a href="https://ai-blueprint-rust.vercel.app"><img src="./assets/projects/07-ai-system-design-blueprint.svg" width="880" alt="AI System Design Blueprint: 15 production AI patterns as interactive diagrams." /></a>

</div>

<p align="center">
<a href="https://ai-blueprint-rust.vercel.app"><img src="https://img.shields.io/badge/Visit_Live_Product-ai--blueprint--rust.vercel.app-6EC63A?style=for-the-badge&logoColor=black" alt="Visit Live Product-ai--blueprint--rust.vercel.app" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan/ai-engineer"><img src="https://img.shields.io/badge/GitHub-source-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub-source" /></a>
</p>

<details>
<summary><b>＋ How it was built</b> &nbsp;·&nbsp; <code>4 problems solved</code></summary>

| Problem | How it was solved |
|---|---|
| 15 complex flow diagrams that must all look the same | Single PatternFlowComponent driven by a data service — one template renders all 15 patterns identically |
| Code must be easy to read when shared on YouTube | White background, dark text, light syntax highlight — no solid fills, diamond nodes use saturated tint backgrounds |
| Drag-to-resize must work the same way on all 15 patterns | Shared HostListener mousemove/mouseup on the component — pixel-perfect symmetry guaranteed by a single implementation |
| An AI assistant must explain any pattern in context | Aarav FAB on every page — LangGraph ReAct agent at localhost:8000, per-session memory, answers questions scoped to P1–P15 |

</details>

<br/>

---

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#by-numbers"><img src="./assets/banners/02-proof.svg" width="880" alt="Step 2 of 7: Proof in Numbers" /></a>

</div>

<div align="center">

<img src="./assets/heads/proof.svg" width="880" alt="Engineering Proof" />

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#by-numbers"><img src="./assets/proof.svg" width="880" alt="Engineering proof: live products, 4 apps on 1 engine, 370+ merged PRs, 78s to 4s, per-analysis cost, 0 made-up commands, G1-G5 guardrails, 637 tests, 18+ agents" /></a>

</div>

---

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#experience"><img src="./assets/banners/03-experience.svg" width="880" alt="Step 3 of 7: My Work Experience" /></a>

</div>

<div align="center">

<img src="./assets/heads/experience.svg" width="880" alt="Experience" />

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#experience"><img src="./assets/experience.svg" width="880" alt="Experience: Flyboard Ventures, Texala, Nexsys Accelya, Infosys Bank of America, Deloitte USI" /></a>

</div>

---

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#skills"><img src="./assets/banners/04-how-i-work.svg" width="880" alt="Step 4 of 7: How I Work" /></a>

</div>

<div align="center">

<img src="./assets/heads/how.svg" width="880" alt="How I Work: Problem to Production" />

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#skills"><img src="./assets/how-i-work.svg" width="880" alt="Understand, Plan, Build, Launch, Demo, each with a proof number" /></a>

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#skills"><img src="./assets/stack.svg" width="880" alt="Stack: agentic AI engineering, enterprise integration, production engineering, AI security" /></a>

</div>

---

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#opensource"><img src="./assets/banners/05-open-source.svg" width="880" alt="Step 5 of 7: Open Source" /></a>

</div>

<div align="center">

<img src="./assets/heads/opensource.svg" width="880" alt="Open Source" />

</div>

<div align="center">

<a href="https://github.com/pulls?q=is%3Apr+author%3ARavSinghChandan+is%3Amerged"><img src="./assets/oss-stats.svg" width="880" alt="376 merged pull requests across 33 libraries, per month: Jul 3, Aug 45, Sep 18, Oct 116, Nov 194" /></a>

</div>

<div align="center">

<a href="https://github.com/neuml/txtai/releases"><img src="./assets/txtai.svg" width="880" alt="Recognised by txtai: featured in the v9.15.0 release, two PRs credited, LinkedIn recommendation from its creator" /></a>

</div>

<div align="center">

<p>
  <a href="https://github.com/joblib/joblib/pull/1812"><img src="./assets/joblib-logo.svg" height="46" alt="joblib" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/huggingface/sentence-transformers/pull/3855"><img src="./assets/huggingface-logo.svg" height="46" alt="Hugging Face" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/nltk/nltk/pull/3703"><img src="./assets/nltk-logo.svg" height="46" alt="NLTK" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/py-pdf/pypdf/pull/3929"><img src="./assets/pypdf-logo.svg" height="46" alt="pypdf" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/authlib/authlib/pull/919"><img src="./assets/authlib-logo.svg" height="46" alt="Authlib" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/py-pdf/fpdf2/pull/1984"><img src="./assets/fpdf2-logo.png" height="46" alt="fpdf2" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/python-pillow/Pillow/pull/10146"><img src="./assets/pillow-logo.png" height="46" alt="Pillow" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/pydantic/pydantic-extra-types/pull/440"><img src="./assets/pydantic-logo.png" height="46" alt="pydantic" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/neuml/txtai/pull/1408"><img src="./assets/txtai-logo.png" height="46" alt="txtai" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/kornia/kornia/pull/5946"><img src="./assets/kornia-logo.png" height="46" alt="kornia" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/tox-dev/tox/pull/4161"><img src="./assets/tox-logo.png" height="46" alt="tox" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/lepture/mistune/pull/501"><img src="./assets/mistune-logo.svg" height="46" alt="mistune" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/docling-project/docling-core/pull/872"><img src="./assets/docling-logo.png" height="46" alt="docling-core" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/mindee/doctr/pull/2187"><img src="./assets/doctr-logo.png" height="46" alt="docTR" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/adbar/trafilatura/pull/984"><img src="./assets/trafilatura-logo.png" height="46" alt="trafilatura" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/JoshData/python-email-validator/pull/183"><img src="./assets/email-validator-logo.svg" height="46" alt="email-validator" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/pikepdf/pikepdf/pull/751"><img src="./assets/pikepdf-logo.png" height="46" alt="pikepdf" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/mozman/ezdxf/pull/1463"><img src="./assets/ezdxf-logo.svg" height="46" alt="ezdxf" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/0xabu/pdfannots/pull/125"><img src="./assets/pdfannots-logo.svg" height="46" alt="pdfannots" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/deeplook/svglib/pull/537"><img src="./assets/svglib-logo.svg" height="46" alt="svglib" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/trentm/python-markdown2/pull/758"><img src="./assets/markdown2-logo.svg" height="46" alt="python-markdown2" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/frostming/marko/pull/302"><img src="./assets/marko-logo.svg" height="46" alt="marko" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/pymupdf/PyMuPDF/pull/5264"><img src="./assets/pymupdf-logo.svg" height="46" alt="PyMuPDF" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/facelessuser/soupsieve/pull/362"><img src="./assets/soupsieve-logo.svg" height="46" alt="Soup Sieve" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/camelot-dev/camelot/pull/866"><img src="./assets/camelot-logo.png" height="46" alt="Camelot" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/jawah/charset_normalizer/pull/838"><img src="./assets/charset-normalizer-logo.jpg" height="46" alt="charset_normalizer" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/narwhals-dev/narwhals/pull/4047"><img src="./assets/narwhals-logo.svg" height="46" alt="narwhals" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/ocrmypdf/OCRmyPDF/pull/1785"><img src="./assets/ocrmypdf-logo.png" height="46" alt="OCRmyPDF" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/google/sentencepiece/pull/1393"><img src="./assets/sentencepiece-logo.png" height="46" alt="sentencepiece" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/BrianPugh/cyclopts/pull/1097"><img src="./assets/cyclopts-logo.png" height="46" alt="Cyclopts" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/lmcinnes/umap/pull/1369"><img src="./assets/umap-logo.png" height="46" alt="UMAP" /></a>
  &nbsp;&nbsp;
  <a href="https://github.com/agronholm/typeguard/pull/576"><img src="./assets/typeguard-logo.svg" height="46" alt="typeguard" /></a>
</p>

</div>

<details>
<summary><b>＋ See every merged PR</b> &nbsp;·&nbsp; <code>grouped by library</code></summary>

<details>
<summary><b>py-pdf/pypdf</b> &nbsp;<code>10.3k★</code> &nbsp;—&nbsp; 87 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#4492](https://github.com/py-pdf/pypdf/pull/4492) | Robustness: `PdfWriter.reattach_fields()` raised `TypeError` for a null `/AcroForm`, `/Fields` or `/Annots`, or a reference to the null object (`tika-961883.pdf`, and Ruby CombinePDF's `/Annots null`); these are now read as missing, so the widgets are still reattached |
| [#4443](https://github.com/py-pdf/pypdf/pull/4443) | Robustness: an `/ICCBased` profile without the required `/N` (`pdf-bad-color-space.pdf`) failed `page.images` with `KeyError`; it is now read with the number of components known from the image, and an `/N` that is given still wins (merged by stefan6419846) |
| [#4442](https://github.com/py-pdf/pypdf/pull/4442) | Robustness: `_get_fonts_walk()` raised `KeyError` for an appearance dictionary without `/N` and `AttributeError` for an `/N` pointing to the free object 0 (`test_4614.pdf`); a missing or null `/N` now collects nothing and anything else logs a warning (merged by stefan6419846) |
| [#4399](https://github.com/py-pdf/pypdf/pull/4399) | Robustness: `_get_fonts_walk()` took an appearance stream without the optional `/Type` for a dictionary of states, so `page._get_fonts()` failed with `TypeError` on `germanfields.pdf`; it now reads the stream, and the fonts of every state (merged by stefan6419846) |
| [#4385](https://github.com/py-pdf/pypdf/pull/4385) | Spec compliance: a page between the `/Limits` of two `/PageLabels` kids got the fallback label and a warning; it now belongs to the range started by the last key before it, so page 59 of `tika-982336.pdf` is `4-5-2` (merged by stefan6419846) |
| [#4350](https://github.com/py-pdf/pypdf/pull/4350) | Robustness: `merge_page()` crashed with `TypeError` when either page's `/Resources` was a number, array, string or null; malformed resources are now logged and treated as empty, and the other page's resources are still merged |
| [#4376](https://github.com/py-pdf/pypdf/pull/4376) | Robustness: `get_contents()`, `compress_content_streams()`, `scale_by()`, `merge_page()` and `remove_text()` crashed when a page's `/Contents` was a number, string or plain dictionary; it is now logged and treated as missing |
| [#4349](https://github.com/py-pdf/pypdf/pull/4349) | Robustness: `remove_annotations()`/`remove_links()` crashed when a page's `/Annots` was a number or string, or held a non-dictionary entry; such values are now logged or kept instead of raising |
| [#4329](https://github.com/py-pdf/pypdf/pull/4329) | Robustness: `remove_images()`/`remove_text()` crashed when a page's `/Resources` or `/XObject` was not a dictionary; such entries are now skipped |
| [#4305](https://github.com/py-pdf/pypdf/pull/4305) | Robustness: `add_outline_item()` crashed when `/Outlines` was not an indirect dictionary; it now repairs it and adds the item |
| [#4272](https://github.com/py-pdf/pypdf/pull/4272) | Robustness: a page whose `/Resources` is not a dictionary made `page.images` raise `TypeError`; it now warns and treats the page as having no XObject images |
| [#4271](https://github.com/py-pdf/pypdf/pull/4271) | Robustness: a page labels `/Nums` entry that is not an array made `reader.page_labels` raise `TypeError`; it now warns and falls back to the page position |
| [#4256](https://github.com/py-pdf/pypdf/pull/4256) | Robustness: an embedded file entry that is not a dictionary made `reader.attachments` raise `TypeError`; it is now reported as malformed and skipped (`PdfReadError` in strict mode) |
| [#4232](https://github.com/py-pdf/pypdf/pull/4232) | Robustness: a `Tc`, `Tw`, `Tz`, `TL` or `Ts` operator without an operand made layout-mode `extract_text()` raise `IndexError`; the parameter now keeps its current value |
| [#4242](https://github.com/py-pdf/pypdf/pull/4242) | Robustness: a `BT` inside a text object made layout-mode `extract_text()` print text twice or drop it; a nested `BT` now only resets the text matrix, as in plain mode |
| [#4233](https://github.com/py-pdf/pypdf/pull/4233) | Robustness: a `TD` operator with a name instead of a number raised `TypeError` in plain and layout mode, and one with too few operands raised `IndexError` in layout mode; the leading now only changes for a number and the text is kept |
| [#4228](https://github.com/py-pdf/pypdf/pull/4228) | Robustness: a `Tf` operator with a missing size or no operands made layout-mode `extract_text()` raise `IndexError`; the current size and a placeholder font are kept, as in plain mode |
| [#4214](https://github.com/py-pdf/pypdf/pull/4214) | Robustness: a non-numeric operand of `Tc`, `Tw`, `Tz`, `TL`, `Ts`, `Td` or `Tm` made layout-mode `extract_text()` raise; the parameter is now left unchanged and the text kept |
| [#4203](https://github.com/py-pdf/pypdf/pull/4203) | Robustness: a `'` or `"` operator without a string made layout-mode `extract_text()` raise; the line move is kept and only the text skipped, matching plain mode |
| [#4186](https://github.com/py-pdf/pypdf/pull/4186) | Robustness: a name, nested array or dictionary inside a `TJ` array crashed layout-mode `extract_text()` and printed names as text; such items are now skipped |
| [#4175](https://github.com/py-pdf/pypdf/pull/4175) | Robustness: a non-numeric operand of `Td`, `TL`, `Tz` or `Tw` made `extract_text()` raise; it is now treated as missing and the text kept |
| [#4174](https://github.com/py-pdf/pypdf/pull/4174) | Robustness: text with a font size of 0 made layout-mode `extract_text()` divide by a zero width; the text is now extracted |
| [#4171](https://github.com/py-pdf/pypdf/pull/4171) | Robustness: a `Tj` operator with a number instead of a string made `extract_text()` raise `TypeError`; it is now skipped and the text around it kept |
| [#4166](https://github.com/py-pdf/pypdf/pull/4166) | Robustness: a `TJ` operator with a number instead of an array made `extract_text()` raise `TypeError`; it is now skipped and the text around it kept |
| [#4165](https://github.com/py-pdf/pypdf/pull/4165) | Robustness: a bare `Do` operator made `extract_text()` raise `IndexError` from inside its own warning; it is now skipped and the text around it kept |
| [#4163](https://github.com/py-pdf/pypdf/pull/4163) | Robustness: a `/FirstChar` that is null, a name or a string crashed layout-mode `extract_text()` with `TypeError` |
| [#4155](https://github.com/py-pdf/pypdf/pull/4155) | Bug fix (6.19.0 regression): text shown before a change of direction, such as digits beside Arabic, was dropped from `extract_text()` |
| [#4138](https://github.com/py-pdf/pypdf/pull/4138) | Robustness: a `/Font` resource that is a number, string or array crashed `extract_text()` with `TypeError`, in plain and layout mode |
| [#4123](https://github.com/py-pdf/pypdf/pull/4123) | Bug fix: a malformed rectangle failed with a bare `AssertionError` that vanished under `python -O`; it now raises a `ValueError` naming the values |
| [#4098](https://github.com/py-pdf/pypdf/pull/4098) | Robustness: an outline `/A` action missing the required `/S` subtype raised `KeyError`, making the whole outline unreadable |
| [#4119](https://github.com/py-pdf/pypdf/pull/4119) | Robustness: a `/Type0` font omitting `/DescendantFonts` raised a bare `KeyError` out of `extract_text()` |
| [#4118](https://github.com/py-pdf/pypdf/pull/4118) | Robustness: a `/Widths` entry holding a string was passed to `int()`, raising `ValueError` during text extraction |
| [#4102](https://github.com/py-pdf/pypdf/pull/4102) | Robustness: a `/Kids` entry that is not an array crashed `reader.page_labels` |
| [#4099](https://github.com/py-pdf/pypdf/pull/4099) | Bug fix: `add_named_destination` wrote a hardcoded `/FitH` top of 826, pointing viewers past the top of the page |
| [#4080](https://github.com/py-pdf/pypdf/pull/4080) | Robustness: `add_outline_item` raised `UnboundLocalError` instead of naming an unsupported `page_number` type |
| [#4074](https://github.com/py-pdf/pypdf/pull/4074) | Bug fix: a string `rect` for `add_uri` collapsed to `0`, leaving the link with no clickable area |
| [#4069](https://github.com/py-pdf/pypdf/pull/4069) | Robustness: `insert_blank_page` looked up the size of a page that did not exist yet on an empty writer |
| [#4064](https://github.com/py-pdf/pypdf/pull/4064) | Robustness: a malformed `/XFA` entry raised `TypeError` or `StopIteration` out of `reader.xfa` |
| [#4058](https://github.com/py-pdf/pypdf/pull/4058) | Robustness: a font `/Encoding` whose `/Differences` is not an array crashed text extraction |
| [#4054](https://github.com/py-pdf/pypdf/pull/4054) | Robustness: page `/Resources` that is not a dictionary crashed `extract_text()` on the `/Font` lookup |
| [#4048](https://github.com/py-pdf/pypdf/pull/4048) | Robustness: a `/Kids` entry that is not a dictionary crashed the page tree walk |
| [#4046](https://github.com/py-pdf/pypdf/pull/4046) | Robustness: an `/Annots` entry that is not an array crashed anything iterating `page.annotations` |
| [#4041](https://github.com/py-pdf/pypdf/pull/4041) | Robustness: a page box that is not an array failed with an error naming neither the box nor the problem |
| [#4039](https://github.com/py-pdf/pypdf/pull/4039) | Robustness: a name tree node whose `/Names` or `/Kids` is not an array crashed `reader.named_destinations` |
| [#4038](https://github.com/py-pdf/pypdf/pull/4038) | Typing: `read_object` was annotated to return an `int` or `str` it can never produce, forcing six suppressions across its callers |
| [#4031](https://github.com/py-pdf/pypdf/pull/4031) | Robustness: a form field entry that is not a dictionary crashed `reader.get_fields()` |
| [#4030](https://github.com/py-pdf/pypdf/pull/4030) | Robustness: `/XObject` resources that are not a dictionary crashed `page.images` |
| [#4029](https://github.com/py-pdf/pypdf/pull/4029) | Robustness: an `/AcroForm` entry that is not a dictionary crashed `reader.get_fields()` |
| [#4023](https://github.com/py-pdf/pypdf/pull/4023) | Robustness: an `/Outlines` entry that is not a dictionary crashed `reader.outline` |
| [#4022](https://github.com/py-pdf/pypdf/pull/4022) | Robustness: a malformed `/PageLabels` entry crashed `reader.page_labels` |
| [#4021](https://github.com/py-pdf/pypdf/pull/4021) | Robustness: a malformed `/ViewerPreferences` entry raised `AttributeError` |
| [#4020](https://github.com/py-pdf/pypdf/pull/4020) | Robustness: a malformed `/Dests` or `/Names` entry crashed `reader.named_destinations` |
| [#4019](https://github.com/py-pdf/pypdf/pull/4019) | Robustness: a malformed AcroForm `/Fields` entry crashed `get_fields()` |
| [#4018](https://github.com/py-pdf/pypdf/pull/4018) | Robustness: an outline node that is not a dictionary crashed `reader.outline` |
| [#4017](https://github.com/py-pdf/pypdf/pull/4017) | An unknown page label style was written into `/S` and then silently dropped on read |
| [#4016](https://github.com/py-pdf/pypdf/pull/4016) | An out-of-range page surfaced as a bare `IndexError` from the kids array |
| [#4014](https://github.com/py-pdf/pypdf/pull/4014) | The four area and clip preferences were declared with no acceptable values, so any name passed |
| [#4013](https://github.com/py-pdf/pypdf/pull/4013) | `/PrintPageRange` holds page pairs, so an odd-length array leaves a range without its end |
| [#4012](https://github.com/py-pdf/pypdf/pull/4012) | `/NumCopies` accepted a negative count no reader can interpret |
| [#4011](https://github.com/py-pdf/pypdf/pull/4011) | `/PrintScaling` was declared with an empty list of acceptable values, so nothing checked it |
| [#4010](https://github.com/py-pdf/pypdf/pull/4010) | Bug fix: the page layout warning printed a set of an empty string and every layout run together |
| [#4009](https://github.com/py-pdf/pypdf/pull/4009) | A page box could be set to two values but not read back, since the getter needs four |
| [#4005](https://github.com/py-pdf/pypdf/pull/4005) | Bug fix: `number2uppercase_roman_numeral(-1)` returned `CMXCIX` instead of refusing a non-positive number |
| [#4004](https://github.com/py-pdf/pypdf/pull/4004) | Bug fix: `PageRange("::0")` was accepted and reported valid, but the range only failed once applied |
| [#4003](https://github.com/py-pdf/pypdf/pull/4003) | Form field flags were passed as a bare `1` where the docs point at the `FfBits` enum |
| [#4002](https://github.com/py-pdf/pypdf/pull/4002) | Bug fix: two callers passed the raw `/Font` entry to a function reading it as a dictionary - it worked only because `IndirectObject` forwards attributes |
| [#4000](https://github.com/py-pdf/pypdf/pull/4000) | expat passes an `int` for `is_parameter_entity` while typeshed declares a `bool` - records why the annotation stays |
| [#3997](https://github.com/py-pdf/pypdf/pull/3997) | The docs set `annotation.flags = 4` under a comment pointing readers at `AnnotationFlag` |
| [#3996](https://github.com/py-pdf/pypdf/pull/3996) | Bug fix: a CID font's `/W` array may hold real numbers, so a width of `443.35938` landed in a `dict[str, int]` |
| [#3995](https://github.com/py-pdf/pypdf/pull/3995) | `XmpInformation` was typed for a `ContentStream`, a sibling of the `DecodedStreamObject` the `/Metadata` stream actually is |
| [#3991](https://github.com/py-pdf/pypdf/pull/3991) | The annotation `border` was declared an `ArrayObject` while the documented usage is a plain list |
| [#3990](https://github.com/py-pdf/pypdf/pull/3990) | `Fit` was typed for a tuple, but the destination builder unpacks the PDF array and hands over a list |
| [#3989](https://github.com/py-pdf/pypdf/pull/3989) | The layout-mode extractor passes a `ChainMap` into a function annotated for two lists, behind a `type: ignore` |
| [#3988](https://github.com/py-pdf/pypdf/pull/3988) | Both name-tree walks cast to `TreeObject` on objects that are plain dictionaries at runtime |
| [#3986](https://github.com/py-pdf/pypdf/pull/3986) | The annotation list holds `IndirectObject` references, not the `DictionaryObject` it was declared as |
| [#3985](https://github.com/py-pdf/pypdf/pull/3985) | Returned two empty lists from a function annotated `None`, hidden behind a `type: ignore` |
| [#3984](https://github.com/py-pdf/pypdf/pull/3984) | Bug fix: `RectangleObject` was typed for a tuple, but every caller inside pypdf passes the `ArrayObject` read from the PDF |
| [#3983](https://github.com/py-pdf/pypdf/pull/3983) | Bug fix: iterating a PDF dictionary yields keys, so the AcroForm font walk collected nothing — form fields inheriting a document-level font came back with an empty font set |
| [#3972](https://github.com/py-pdf/pypdf/pull/3972) | A compressed cross-reference stream is an `EncodedStreamObject`, a sibling of the `ContentStream` it was declared as |
| [#3971](https://github.com/py-pdf/pypdf/pull/3971) | Bug fix: a stream without an explicit `/DecodeParms` handed every filter a plain `dict`, but the decoders are typed for a `DictionaryObject` |
| [#3970](https://github.com/py-pdf/pypdf/pull/3970) | Bug fix: the object-translation table is declared `int`-to-`int`, but each entry also stores the source document under a `"PreventGC"` key — two `type: ignore` comments hid the mismatch |
| [#3969](https://github.com/py-pdf/pypdf/pull/3969) | Release tooling: the version bump always assumed a patch release, so enhancements had to be corrected by hand — now derived from the generated changelog sections |
| [#3960](https://github.com/py-pdf/pypdf/pull/3960) | Bug fix: `PdfWriterProtocol` declares `_reader`, but `PdfWriter` only set it in incremental mode — so a normal writer failed the protocol it is passed as |
| [#3957](https://github.com/py-pdf/pypdf/pull/3957) | Bug fix: `pages` was annotated `list[PageObject]` but returns a lazy `_VirtualList`, so type checkers accepted `reader.pages.append(...)` — which raises at runtime |
| [#3943](https://github.com/py-pdf/pypdf/pull/3943) | Bug fix: an explicit `/Decode` array replaced the Adobe CMYK inversion instead of composing with it, leaving extracted images colour-inverted |
| [#3938](https://github.com/py-pdf/pypdf/pull/3938) | Bug fix: low-bit expansion never ran for unfiltered/inline images, raising `unrecognized image mode` |
| [#3929](https://github.com/py-pdf/pypdf/pull/3929) | Bug fix: low-bit `/DeviceRGB` images decoded as RGB instead of palette — broken image extraction |

</details>

<details>
<summary><b>huggingface/sentence-transformers</b> &nbsp;<code>18.9k★</code> &nbsp;—&nbsp; 2 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#3855](https://github.com/huggingface/sentence-transformers/pull/3855) | Regression tests for a core utility |
| [#3843](https://github.com/huggingface/sentence-transformers/pull/3843) | Documented the sparse-tensor → SciPy COO conversion |

</details>

<details>
<summary><b>joblib/joblib</b> &nbsp;<code>4.1k★</code> &nbsp;—&nbsp; 3 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1839](https://github.com/joblib/joblib/pull/1839) | Input validation: a `pre_dispatch` below one dispatched nothing and returned no results |
| [#1812](https://github.com/joblib/joblib/pull/1812) | Bug fix: accept any `os.PathLike` in `dump()`/`load()` |
| [#1811](https://github.com/joblib/joblib/pull/1811) | Docstrings for time-format helpers |

</details>

<details>
<summary><b>nltk/nltk</b> &nbsp;<code>14.7k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#3703](https://github.com/nltk/nltk/pull/3703) | Regression tests for `transitive_closure` — cycles, reflexive closure, and input-mutation safety |

</details>

<details>
<summary><b>authlib/authlib</b> &nbsp;<code>5.4k★</code> &nbsp;—&nbsp; 2 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#926](https://github.com/authlib/authlib/pull/926) | Consistency: `extract_params("")` returned `None` though the function documents `[]` for an empty string, dict or list; the empty string now matches |
| [#919](https://github.com/authlib/authlib/pull/919) | Bug fix: the OAuth1 `InsecureTransportError` carried the OAuth2 description, telling OAuth 1.0a clients "OAuth 2 MUST utilize https." — merged by the project lead |

</details>

<details>
<summary><b>fonttools/fonttools</b> &nbsp;<code>5.3k★</code> &nbsp;—&nbsp; 7 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#4269](https://github.com/fonttools/fonttools/pull/4269) | Bug fix: a non-ASCII OS/2 `Vendor` compiled and then crashed on save with `UnicodeEncodeError`; feaLib now rejects it with the line |
| [#4268](https://github.com/fonttools/fonttools/pull/4268) | Bug fix: a STAT axis location with no or too many values was skipped and crashed later with `KeyError`; feaLib now rejects it with the line |
| [#4267](https://github.com/fonttools/fonttools/pull/4267) | Bug fix: a name string feaLib could not encode or decode (an unpaired surrogate, an emoji in Mac Roman) raised a bare `UnicodeError`; it now raises `FeatureLibError` at the string |
| [#4266](https://github.com/fonttools/fonttools/pull/4266) | Bug fix: a `UnicodeRange` bit outside 0-127 passed the feaLib parser and failed later with a bare `ValueError`; it now raises `FeatureLibError` with the line |
| [#4263](https://github.com/fonttools/fonttools/pull/4263) | Bug fix: a `BaseScriptList` without a matching `BaseTagList` crashed feaLib with `UnboundLocalError` or a bare `ValueError`; both now raise `FeatureLibError` with the line |
| [#4259](https://github.com/fonttools/fonttools/pull/4259) | Bug fix: feaLib wrote a short OS/2 Vendor ID padded with NUL bytes; it is now padded with spaces as the OpenType spec requires |
| [#4253](https://github.com/fonttools/fonttools/pull/4253) | Bug fix: a CFF font with a non-ASCII name could be saved but not read back — the Name INDEX was decoded as ASCII while the compiler writes latin-1 |

</details>

<details>
<summary><b>py-pdf/fpdf2</b> &nbsp;<code>1.5k★</code> &nbsp;—&nbsp; 138 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#2238](https://github.com/py-pdf/fpdf2/pull/2238) | Correctness: a `font-family` of `inherit` failed with `KeyError: No suitable font`, and a `font-size` of `unset` or `initial` with `ValueError: Unable to parse 'unset' as a length`; `inherit` and `unset` are now the font of the parent and `initial` the default family and the medium size, on a text and a tspan |
| [#2228](https://github.com/py-pdf/fpdf2/pull/2228) | Correctness: a `<polyline>` in a `<clipPath>` failed with `ShapeBuilder.polyline() takes 2 positional arguments but 3 were given`; it now clips with the area it encloses, as a polygon does |
| [#2222](https://github.com/py-pdf/fpdf2/pull/2222) | Correctness: `opacity="inherit"` made the SVG fail with `could not convert string to float`; the keyword is now read, in any letter case, and the element keeps the opacity of its parent |
| [#2221](https://github.com/py-pdf/fpdf2/pull/2221) | Correctness: a `stroke-dasharray` without a `stroke-dashoffset`, or the reverse, on a shape inside a `<pattern>` made the PDF fail with `value Ellipsis`; the tile style now starts with the same dash pattern and phase as the rest of the drawing |
| [#2218](https://github.com/py-pdf/fpdf2/pull/2218) | Correctness: a `userSpaceOnUse` gradient in nested transformed groups got the transforms in the wrong order (`/Matrix` x translation 10 instead of 20 for `scale(2)` around `translate(10 0)`), so it was misaligned with its shape; it now uses the order of the shape itself (merged by andersonhc) |
| [#2212](https://github.com/py-pdf/fpdf2/pull/2212) | Correctness: a bounding-box gradient on a shape in a transformed group was placed as if the group had no transform, so Graphviz radial-gradient nodes came out as one color; it now gets the transforms of its ancestors (merged by andersonhc) |
| [#2217](https://github.com/py-pdf/fpdf2/pull/2217) | Correctness: on a document in mm, `width="50%"` of an SVG drawn with `draw_to_page()` came out 2.8 times too small (33 mm instead of 95 mm on A4); the percentage of the page is now converted to the unit of the document once (merged by andersonhc) |
| [#2216](https://github.com/py-pdf/fpdf2/pull/2216) | Correctness: `draw_to_page()` on a document in mm, cm or in converted the origin and the alignment of the `viewBox` twice, so drawings were shifted or fell off the page (Mermaid git graphs); the conversion is now the last transform (merged by andersonhc) |
| [#2211](https://github.com/py-pdf/fpdf2/pull/2211) | Correctness: `stroke-dasharray: 0` became an invalid PDF dash array of zeros and the line disappeared, so every edge of Mermaid flowcharts and state, class and ER diagrams was missing; all-zero values now draw a solid line (merged by andersonhc) |
| [#2210](https://github.com/py-pdf/fpdf2/pull/2210) | Correctness: a gradient outside a `<defs>`, as in each link of a Mermaid Sankey diagram, was never found and the shape got no paint; it is now parsed when first referenced (merged by andersonhc) |
| [#2207](https://github.com/py-pdf/fpdf2/pull/2207) | Robustness: Mermaid's `rgb(45,179.9999999999,184.5)` failed with `ValueError`; non-integer channels are now read as in CSS Color 4 and malformed values are rejected (merged by andersonhc) |
| [#2204](https://github.com/py-pdf/fpdf2/pull/2204) | Correctness: the `letter-spacing` of text (spaCy displaCy labels, Inkscape) was ignored; it is now applied with the PDF `Tc` operator, inherited, with em/ex and `text-anchor` kept right (merged by andersonhc) |
| [#2190](https://github.com/py-pdf/fpdf2/pull/2190) | Robustness: WordPress's lazy-load placeholder `data:image/svg+xml,%3Csvg...` failed in `write_html()` and `image()`; percent-encoded and SVG data: URIs are now read as RFC 2397 says (merged by andersonhc) |
| [#2184](https://github.com/py-pdf/fpdf2/pull/2184) | Correctness: `currentColor` was always read as `inherit`, so the `color` property never reached icon-set shapes with `fill="currentColor"`; it is now carried down and given to the fill or stroke of groups, paths, shapes and text (merged by andersonhc) |
| [#2175](https://github.com/py-pdf/fpdf2/pull/2175) | Robustness: a `<rect>`, `<circle>`, `<ellipse>` or `<line>` sized in `em` or `ex` (svglib's `units.svg`) failed with `ValueError`; these shapes now resolve both units against their own inherited font size, as CSS does |
| [#2194](https://github.com/py-pdf/fpdf2/pull/2194) | Correctness: rules in `@media` blocks applied whatever the query, so dark-mode rules drew the overpass-turbo logo white on a white page; only blocks matching a light color scheme (the browser default) now apply, in one linear pass |
| [#2202](https://github.com/py-pdf/fpdf2/pull/2202) | Error message: the bitmap-only `NISC18030.ttf` shipped with macOS has no `head` table and `add_font()` failed with a bare `KeyError: 'head'`; it now raises `NotImplementedError` saying the font is not supported and why |
| [#2205](https://github.com/py-pdf/fpdf2/pull/2205) | Spec compliance: a `clip-path` pointing at an empty `<clipPath>` (resvg test suite) or at a non-clipPath failed with `KeyError`; an empty clipping path now clips the element away, and a wrong reference is ignored with a warning, as in browsers |
| [#2206](https://github.com/py-pdf/fpdf2/pull/2206) | Robustness: a `<line>` in a `<clipPath>` failed with `TypeError`; its builder now takes the clipping-path argument, and a line (no area) clips everything away, as in browsers |
| [#2197](https://github.com/py-pdf/fpdf2/pull/2197) | Robustness: Mermaid's `rgb(0,0,0, 0.5)` failed with `ValueError`; a fractional or percentage alpha is now read as in CSS Color 4, and an integer alpha (signed or not) keeps fpdf2's 0-255 scale |
| [#2193](https://github.com/py-pdf/fpdf2/pull/2193) | Correctness: a `<use>` of another `<use>` (Inkscape clones of clones) or of an element defined later failed or drew nothing; both are now drawn, as in browsers |
| [#2178](https://github.com/py-pdf/fpdf2/pull/2178) | Correctness: an `@import` or `@charset` at the start of a `<style>` hid the next CSS rule; at-rules without a block are now skipped by a single-pass scanner aware of strings, `url()` and declarations |
| [#2199](https://github.com/py-pdf/fpdf2/pull/2199) | Robustness: `oklch()` and `oklab()` colors of CSS Color 4 failed with `ValueError`; they are now converted to sRGB (Ottosson's matrices), with lightness, chroma and alpha clamped as in CSS |
| [#2195](https://github.com/py-pdf/fpdf2/pull/2195) | Robustness: `stroke-linejoin="miter-clip"` and `"arcs"` of SVG 2, written by the JPEXS Flash decompiler, failed with `ValueError`; PDF has no such joins, so they are now drawn as `miter` |
| [#2189](https://github.com/py-pdf/fpdf2/pull/2189) | Robustness: a link with `href="#"`, as in the "Back to top" links of many web pages, made `output()` fail with `FPDFException: Named destination '' was referenced but never set`; it now goes to the top of the document, as in browsers |
| [#2192](https://github.com/py-pdf/fpdf2/pull/2192) | Robustness: fonts with Apple bitmap tables, such as the `Geneva.ttf` and `Cochin.ttc` of macOS, made `output()` fail with `struct.error`; their `bdat` and `bloc` tables are now dropped when subsetting, like `EBDT` and `EBLC` |
| [#2191](https://github.com/py-pdf/fpdf2/pull/2191) | Robustness: `add_font()` failed with `KeyError: 'OS/2'` for Apple fonts without that optional table, such as `Courier.ttc` and `LastResort.otf` of macOS; the weight now comes from `head.macStyle` |
| [#2188](https://github.com/py-pdf/fpdf2/pull/2188) | Robustness: a `<use>` of an `id` the SVG does not define, as in the matplotlib charts of the RapidFuzz documentation, failed the whole image; it now draws nothing with a warning, like browsers |
| [#2177](https://github.com/py-pdf/fpdf2/pull/2177) | Spec compliance: path data with an error after a correct start (`M0 0L10 0Z 20 20`, an arc missing numbers) failed with `ValueError`; the path is now drawn up to the error, as the SVG specification requires |
| [#2196](https://github.com/py-pdf/fpdf2/pull/2196) | Robustness: a paint with an ICC color, such as Inkscape's `fill="#094491 icc-color(sRGB, ...)"`, failed with `ValueError`; the sRGB fallback before it is now used, as SVG 1.1 specifies |
| [#2183](https://github.com/py-pdf/fpdf2/pull/2183) | Robustness: an `<image>` with `width="auto"` or `height="auto"`, the initial value in SVG 2, failed with `ValueError`; it now takes the size of the image, or the one that keeps its ratio |
| [#2182](https://github.com/py-pdf/fpdf2/pull/2182) | Correctness: transform functions with units (`rotate(45deg)`, `translate(5px, 5px)`, `scale(50%)`) were silently ignored, as was `transform` given in CSS; both now apply, as in browsers |
| [#2181](https://github.com/py-pdf/fpdf2/pull/2181) | Correctness: CSS rules with a universal selector (`*`) or an element name (`rect`, `text`…) in a `<style>` were ignored, including the `*{stroke-linejoin: round; stroke-linecap: butt}` that starts every SVG matplotlib writes; they now apply after presentation attributes and before class rules and inline styles, as in browsers |
| [#2179](https://github.com/py-pdf/fpdf2/pull/2179) | Robustness: `font-size="large"`, `"x-small"`, `"larger"` or `"smaller"` failed with `ValueError`; the absolute keywords now use the CSS Fonts scale around `medium`, and `larger`/`smaller` scale the inherited size by 1.2, as browsers do |
| [#2180](https://github.com/py-pdf/fpdf2/pull/2180) | Robustness: `font-family="system-ui"`, as in the social preview image of react-window, failed with `KeyError`; the CSS Fonts 4 generic families (`system-ui`, `ui-sans-serif`, `ui-serif`, `ui-monospace`, `ui-rounded`) now map to core fonts in SVG text and `write_html()` |
| [#2176](https://github.com/py-pdf/fpdf2/pull/2176) | Robustness: `<use x="20px" y="1in">` failed with `ValueError`, in a group and in a `<clipPath>`; the `x` and `y` of a `<use>` are now read as lengths, like those of `<svg>`, `<text>` and `<image>` |
| [#2174](https://github.com/py-pdf/fpdf2/pull/2174) | Robustness: Figma exports write `width="auto" height="auto"` on the root `<svg>` (e.g. the country flags of the ProtonVPN apps), which failed with `ValueError`; `auto` is now read like a missing size, so the image is sized from its `viewBox` |
| [#2171](https://github.com/py-pdf/fpdf2/pull/2171) | Correctness: `hsl()` and `hsla()` colors, as written by Mermaid and many CSS themes, failed with `ValueError`; they are now read with commas or spaces, an optional alpha and hue units such as `turn` |
| [#2170](https://github.com/py-pdf/fpdf2/pull/2170) | Correctness: `rgba()` colors and the space-separated `rgb(255 0 0 / 50%)` syntax of CSS Color 4 failed with `ValueError`; both are now read, with the alpha applied as opacity |
| [#2169](https://github.com/py-pdf/fpdf2/pull/2169) | Correctness: a gradient whose `href` points to another one (as Inkscape writes every gradient) was drawn without the stops and attributes it inherits; chains and cycles of `href` are now followed, in the same way whatever the order of the definitions |
| [#2173](https://github.com/py-pdf/fpdf2/pull/2173) | Robustness: `stroke-dasharray: 3px,3px`, as Plotly writes every dashed line, failed with `ValueError`; dash lengths with a unit are now read like `stroke-width` |
| [#2172](https://github.com/py-pdf/fpdf2/pull/2172) | Correctness: styles marked `!important` failed or were ignored; they are now read and win in the CSS cascade, also over a later duplicate declaration |
| [#2168](https://github.com/py-pdf/fpdf2/pull/2168) | Robustness: a `<circle>` without `r`, or a `<polyline>`/`<polygon>` without `points`, failed with `KeyError`; such a shape now draws nothing, as in browsers |
| [#2167](https://github.com/py-pdf/fpdf2/pull/2167) | Robustness: a `<line>` without `x1`, `y1`, `x2` or `y2` failed with `KeyError`; a missing coordinate is now 0, its initial value in the SVG specification |
| [#2155](https://github.com/py-pdf/fpdf2/pull/2155) | Correctness: a relative `font-size` (`2em`, `50%`) in SVG text was resolved against the 16px default instead of the inherited size, also through `<pattern>` ancestors; it now follows the parent, as in browsers |
| [#2158](https://github.com/py-pdf/fpdf2/pull/2158) | Correctness: `display="none"` was ignored, so hidden Inkscape layers and hidden `<tspan>`s were printed; an element, group or root `<svg>` hidden by attribute, style or CSS class is now skipped |
| [#2145](https://github.com/py-pdf/fpdf2/pull/2145) | Robustness: Illustrator writes `<clipPath>` outside `<defs>` with a `<use>` of the shape, which failed with `KeyError` or clipped nothing; both now clip, and a `<path>` in a `<clipPath>` clips too |
| [#2048](https://github.com/py-pdf/fpdf2/pull/2048) | Feature: `href="#..."` links to an `id` or `<a name>` failed with `FPDFException`; targets are now named destinations set where they render, on their own line, image top or table row, also after a page break |
| [#2163](https://github.com/py-pdf/fpdf2/pull/2163) | Robustness: Font Awesome's `instagram.svg` failed with `ValueError: math domain error` because rounding made scaled-up arc radii look too small again; it now renders |
| [#2161](https://github.com/py-pdf/fpdf2/pull/2161) | Robustness: an `<image>` with `width="342px"`, as in the narwhals logo, failed with `could not convert string to float`; its `x`, `y`, `width` and `height` are now read as lengths |
| [#2157](https://github.com/py-pdf/fpdf2/pull/2157) | Robustness: `SVGObject.from_file()` always decoded as UTF-8, so a file declaring `iso-8859-1` raised `UnicodeDecodeError`; the declared encoding is now used, as `pdf.image()` already did |
| [#2164](https://github.com/py-pdf/fpdf2/pull/2164) | Correctness: a gradient `<stop>` without `offset` was skipped, so the Hugging Face Hub logo on spaCy's site rendered flat black; a missing offset now reads as 0, as the spec says |
| [#2159](https://github.com/py-pdf/fpdf2/pull/2159) | Robustness: icon sets write `<svg width="1em" height="1em">` and fpdf2 failed with `unsupported relative length em`; the root size is now resolved against its font size, 16px by default |
| [#2156](https://github.com/py-pdf/fpdf2/pull/2156) | Robustness: draw.io exports write `light-dark(rgb(...), rgb(...))` colors, which failed with `unsupported color specification`; the light color is now used, as in browsers without a dark `color-scheme` |
| [#2154](https://github.com/py-pdf/fpdf2/pull/2154) | Robustness: SVG text with a character a core font lacks, like `–` or `€`, raised a bare `KeyError`; it now raises the same `FPDFUnicodeEncodingException` as `pdf.cell()` |
| [#2160](https://github.com/py-pdf/fpdf2/pull/2160) | Robustness: `fill="currentcolor"`, as in the Font Awesome icons that WordPress plugins put in web pages, failed with `unsupported color specification`; `currentColor` and `inherit` are now read regardless of case, like other CSS keywords |
| [#2146](https://github.com/py-pdf/fpdf2/pull/2146) | Robustness: definitions in a `<defs>` nested in another `<defs>` were skipped, so Wikipedia's Berlin location map failed with `KeyError: '#clipPath1'`; nested `<defs>` are now read |
| [#2153](https://github.com/py-pdf/fpdf2/pull/2153) | Robustness: black or gray SVG text in a `<tspan>` with its own style, as Inkscape writes every text, failed with an `AssertionError`; gray text colors are now accepted |
| [#2144](https://github.com/py-pdf/fpdf2/pull/2144) | Robustness: an SVG `<path d="">`, as PyMuPDF and ezdxf write, failed with `Path does not start with move item`; empty path data now disables rendering like a missing `d`, as SVG says |
| [#2143](https://github.com/py-pdf/fpdf2/pull/2143) | Correctness: `clip-path="none"` (Inkscape) failed with an `AssertionError`, and an id with `-` or `.` was cut short, so `url(#clip-1)` clipped with `#clip` or raised `KeyError`; any `url(#id)` reference, quoted or not, now finds its clip path |
| [#2142](https://github.com/py-pdf/fpdf2/pull/2142) | Robustness: an SVG without `xmlns` crashed with `substring not found` on any unsupported tag (`<title>`, `<script>`); the tag is now skipped with the usual warning |
| [#2141](https://github.com/py-pdf/fpdf2/pull/2141) | Robustness: `text()` wrote a NaN or infinite position into the page as an invalid number; it now raises a clear `ValueError`, like `set_xy()` |
| [#2135](https://github.com/py-pdf/fpdf2/pull/2135) | Robustness: `RadialGradient` wrote a negative or non-finite radius into the PDF; it now raises a clear `ValueError` |
| [#2134](https://github.com/py-pdf/fpdf2/pull/2134) | Robustness: gradient bounds outside [0, 1] or decreasing produced an invalid shading function; they now raise a clear `ValueError` |
| [#2133](https://github.com/py-pdf/fpdf2/pull/2133) | Robustness: a negative or non-finite annotation `border_width` was written into the PDF; it now raises a clear `ValueError` |
| [#2130](https://github.com/py-pdf/fpdf2/pull/2130) | Robustness: `ink_annotation()` wrote NaN or infinite points into the PDF as invalid numbers; they now raise a clear `ValueError`, and any iterable of points still works |
| [#2132](https://github.com/py-pdf/fpdf2/pull/2132) | Correctness: an arc whose end point is its start point drew a full circle; it is now omitted, as SVG specifies |
| [#2129](https://github.com/py-pdf/fpdf2/pull/2129) | Robustness: `add_page()`/`set_page_label()` wrote `/St nan` for a NaN or infinite `label_start`; it now raises the existing `ValueError` |
| [#2128](https://github.com/py-pdf/fpdf2/pull/2128) | Robustness: a rounded `rect()` with an infinite `corner_radius` wrote `inf`/`nan` coordinates, and NaN crashed; both now raise a clear `ValueError` |
| [#2127](https://github.com/py-pdf/fpdf2/pull/2127) | Robustness: `arc()`/`solid_arc()` raised `ZeroDivisionError` for a zero size and a cryptic error for NaN; they now raise a clear `ValueError` |
| [#2126](https://github.com/py-pdf/fpdf2/pull/2126) | Robustness: links and annotations at a NaN or infinite position or size wrote `/Rect [nan ...]`; they now raise a clear `ValueError` |
| [#2125](https://github.com/py-pdf/fpdf2/pull/2125) | Robustness: `<p line-height="inf">` made `write_html()` hang forever; a non-finite `line-height` is now ignored like an invalid one |
| [#2119](https://github.com/py-pdf/fpdf2/pull/2119) | Robustness: a `nan%`/`inf%` width on a table, cell or `<hr>` wrote `nan` coordinates; it is now handled like any invalid percentage |
| [#2118](https://github.com/py-pdf/fpdf2/pull/2118) | Robustness: an SVG gradient coordinate of `nan`/`inf` wrote `/Coords [nan ...]`; it is now read as 0 with a warning, like any invalid coordinate |
| [#2117](https://github.com/py-pdf/fpdf2/pull/2117) | Robustness: `stroke-dasharray="nan 2"` and an infinite `stroke-dashoffset` wrote invalid dash patterns; they now raise a clear `ValueError` |
| [#2116](https://github.com/py-pdf/fpdf2/pull/2116) | Robustness: SVG `stroke-miterlimit="nan"` wrote `/ML nan` into the graphics state; NaN or infinity now raises a clear `ValueError` |
| [#2115](https://github.com/py-pdf/fpdf2/pull/2115) | Robustness: an SVG `viewBox` with NaN or infinity wrote `nan` coordinates; it now raises a clear error, and `<svg>`, `<symbol>` and `<pattern>` share one check |
| [#2111](https://github.com/py-pdf/fpdf2/pull/2111) | Robustness: `table(width=nan)` and a NaN or infinite `col_widths`/gutter wrote `nan` cell coordinates; they now raise a clear `ValueError` naming the parameter |
| [#2110](https://github.com/py-pdf/fpdf2/pull/2110) | Robustness: `text_columns(gutter=nan)` passed the negative-gutter check and silently dropped the text; a NaN or infinite gutter now raises a clear `ValueError` |
| [#2109](https://github.com/py-pdf/fpdf2/pull/2109) | Robustness: `add_page(duration=nan)` wrote `/Dur nan` into the page; a NaN or infinite duration now raises a clear `ValueError` |
| [#2108](https://github.com/py-pdf/fpdf2/pull/2108) | Robustness: `set_char_spacing(nan)` wrote `nan Tc` into the page; NaN or infinity now raises a clear `ValueError` |
| [#2107](https://github.com/py-pdf/fpdf2/pull/2107) | Robustness: `set_margins()` and `set_auto_page_break()` accepted NaN or infinity, so every cell was written with `nan` coordinates; they now raise a clear `ValueError` |
| [#2104](https://github.com/py-pdf/fpdf2/pull/2104) | Robustness: `set_font_size()` and `set_stretching()` wrote NaN or infinity into the page (`inf Tf`, `nan Tz`); they now raise a clear `ValueError` |
| [#2103](https://github.com/py-pdf/fpdf2/pull/2103) | Robustness: `set_line_width(nan)` wrote `nan w` and `set_dash_pattern()` accepted an infinite length; both now raise a clear `ValueError` |
| [#2099](https://github.com/py-pdf/fpdf2/pull/2099) | Robustness: `FPDF(unit=0)` raised `ZeroDivisionError` and a negative unit a misleading margin error; a non-positive or non-finite unit now raises a clear `ValueError` |
| [#2101](https://github.com/py-pdf/fpdf2/pull/2101) | Robustness: an invalid `set_page_background()` color failed only on the next `add_page()`; it is now checked when set |
| [#2098](https://github.com/py-pdf/fpdf2/pull/2098) | Correctness: `rect(round_corners=...)` rounded the mirrored corner, left and right swapped; the named corners are now rounded |
| [#2096](https://github.com/py-pdf/fpdf2/pull/2096) | Robustness: `table()` with a negative `width` or `col_widths` failed with an unrelated "Not enough horizontal space" error; it now raises a clear `ValueError` |
| [#2095](https://github.com/py-pdf/fpdf2/pull/2095) | Correctness: `add_link(page=-2)` silently pointed to a page counted from the end of the document; a negative page other than -1 now raises a clear `ValueError` |
| [#2094](https://github.com/py-pdf/fpdf2/pull/2094) | Robustness: `set_margins()` and the single-side margin setters accepted a negative margin, so text was written past the page edge; they now raise a clear `ValueError` |
| [#2091](https://github.com/py-pdf/fpdf2/pull/2091) | Robustness: `write_html` raised `ValueError` for an invalid percentage width such as `width="x%"`; it is now read as 0, like any other invalid width |
| [#2090](https://github.com/py-pdf/fpdf2/pull/2090) | Robustness: `add_page(duration=-1)` wrote `/Dur -1`, a display duration with no meaning, into the page; it now raises a clear `ValueError` |
| [#2089](https://github.com/py-pdf/fpdf2/pull/2089) | Robustness: `table()` with a negative `gutter_height` or `gutter_width` drew rows or columns on top of each other; it now raises a clear `ValueError` |
| [#2088](https://github.com/py-pdf/fpdf2/pull/2088) | Robustness: `text_columns()` with a negative `gutter` laid out overlapping columns printed on top of each other; it now raises a clear `ValueError` |
| [#2083](https://github.com/py-pdf/fpdf2/pull/2083) | Robustness: `set_font()` and `set_font_size()` accepted a negative size, mirroring the text and moving `multi_cell()` lines above the top margin; they now raise a clear `ValueError` |
| [#2084](https://github.com/py-pdf/fpdf2/pull/2084) | Robustness: `set_auto_page_break()` with a negative margin put the page break below the page, so the last lines before each break were lost off the page; it now raises a clear `ValueError` |
| [#2082](https://github.com/py-pdf/fpdf2/pull/2082) | Robustness: `set_stretching()` with zero or a negative value gave text no width, so justified text collapsed onto one line; it now raises a clear `ValueError` |
| [#2079](https://github.com/py-pdf/fpdf2/pull/2079) | Robustness: `set_display_mode()` wrote a negative zoom into the PDF and failed late on a non-numeric one; both now raise a clear `FPDFException` |
| [#2078](https://github.com/py-pdf/fpdf2/pull/2078) | Robustness: `table(borders_layout=...)` with an unknown value crashed with a bare `AttributeError`; it now raises its intended `ValueError`, like `cell_fill_mode` and `v_align` |
| [#2075](https://github.com/py-pdf/fpdf2/pull/2075) | Correctness: an invalid CSS color on a heading (`<h1 style="color: nope">`) crashed `write_html()`; it is now ignored with a warning, like browsers do |
| [#2077](https://github.com/py-pdf/fpdf2/pull/2077) | Robustness: a custom page format with a width or height of zero or below wrote an invalid `/MediaBox`; it now raises a clear `FPDFPageFormatException` |
| [#2076](https://github.com/py-pdf/fpdf2/pull/2076) | Robustness: `set_line_width()` accepted a negative width and wrote it into the PDF; it now raises a clear `ValueError` |
| [#2069](https://github.com/py-pdf/fpdf2/pull/2069) | Robustness: `regular_polygon()` with `numSides` below 1 silently wrote a path with no points; it now raises a clear `ValueError` |
| [#2068](https://github.com/py-pdf/fpdf2/pull/2068) | Correctness: `ink_annotation()` built the rectangle's x from the y coordinates, so `/Rect` did not enclose the drawn path and could lie outside the page; it now uses the x coordinates |
| [#2067](https://github.com/py-pdf/fpdf2/pull/2067) | Robustness: `add_page()`/`set_page_label()` with `label_start` below 1 wrote an invalid `/St` value; they now raise a clear `ValueError` |
| [#2066](https://github.com/py-pdf/fpdf2/pull/2066) | Robustness: `star()` with `corners` below 1 crashed with a `ZeroDivisionError` or silently drew nothing; it now raises a clear `ValueError` |
| [#2063](https://github.com/py-pdf/fpdf2/pull/2063) | Robustness: `text_columns()` with `ncols` below 1 crashed with a `ZeroDivisionError` or an unrelated "Not enough horizontal space" error; it now raises a clear `ValueError` |
| [#2062](https://github.com/py-pdf/fpdf2/pull/2062) | Correctness: a repeated style letter such as `style="BB"` was not recognised as bold in `set_font()`/`add_font()`; a repeated letter now means the same style |
| [#2061](https://github.com/py-pdf/fpdf2/pull/2061) | Usability: an out-of-range color component was reported as its scaled value (`1.17... not in range [0.0, 1.0]`); it is now reported as given (`300 not in range [0, 255]`) |
| [#2060](https://github.com/py-pdf/fpdf2/pull/2060) | Correctness: a hex color with non-hexadecimal characters, such as `"#GG0000"`, was silently turned into a wrong color; it now raises a clear `ValueError` |
| [#2059](https://github.com/py-pdf/fpdf2/pull/2059) | Robustness: an internal link number that `add_link()` did not return raised a bare `AssertionError`; it now raises a clear `ValueError` |
| [#2058](https://github.com/py-pdf/fpdf2/pull/2058) | Robustness: a table `colspan` below 1 crashed or broke the layout; it now spans one column, like `rowspan` |
| [#2056](https://github.com/py-pdf/fpdf2/pull/2056) | Robustness: a `table()` `text_align` tuple shorter than the columns crashed with a bare `IndexError`; it now raises a clear `ValueError` like `col_widths` |
| [#2055](https://github.com/py-pdf/fpdf2/pull/2055) | Correctness: an empty or unknown `<ul type>` raised `NotImplementedError`; it now keeps the default bullet, like browsers and like `<ol>` |
| [#2053](https://github.com/py-pdf/fpdf2/pull/2053) | Correctness: `<meta>`, `<link>`, `<col>`, `<wbr>` and the other HTML void elements produced bogus "missing end tag" warnings; they are now handled like `<br>` |
| [#2052](https://github.com/py-pdf/fpdf2/pull/2052) | Robustness: a `<table>` nested in a table cell crashed with a bare `AssertionError`; it now raises a clear `NotImplementedError` like other unsupported nested tags |
| [#2035](https://github.com/py-pdf/fpdf2/pull/2035) | Correctness: a first row giving a `width` to only some cells raised `ValueError`; the cells without one now share the rest of the table width, as browsers do (colspan and cellspacing included after review) |
| [#2044](https://github.com/py-pdf/fpdf2/pull/2044) | Correctness: the content of `<style>` and `<script>` was written into the PDF as visible text; it is now skipped, as browsers do |
| [#2034](https://github.com/py-pdf/fpdf2/pull/2034) | Browser parity: a CSS `font-size` on `<font>` with a unit (`14pt`, `12px`) was silently ignored; the unit is now read, and a bare number is still in points |
| [#2032](https://github.com/py-pdf/fpdf2/pull/2032) | Browser parity: `<li value="N">` was ignored; the item is now numbered N and the next ones continue from it, in every list type |
| [#2031](https://github.com/py-pdf/fpdf2/pull/2031) | Browser parity: `<td rowspan="99">` near the end of a table raised `Rowspan extends beyond end of table`; the rowspan now stops at the last row, as in browsers |
| [#2009](https://github.com/py-pdf/fpdf2/pull/2009) | Browser parity: `<font face="Arial, Helvetica, sans-serif">` raised `Undefined font`; the first available font is now used, keeping the PDF/A check and bold/italic |
| [#2017](https://github.com/py-pdf/fpdf2/pull/2017) | Robustness: `<table width="150%">` raised `ValueError`; the table is now fitted to the page width with a warning, and a negative width is ignored |
| [#2013](https://github.com/py-pdf/fpdf2/pull/2013) | Browser parity: `<ul type="none">` raised `NotImplementedError`; it now renders as a plain indented list with no marker |
| [#2010](https://github.com/py-pdf/fpdf2/pull/2010) | Robustness: `bgcolor="transparent"` raised `ValueError`; like browsers it is now ignored and the inherited text or row background color is kept |
| [#2011](https://github.com/py-pdf/fpdf2/pull/2011) | Robustness: `<ol type="disc">` (an unknown list type) raised `NotImplementedError`; like browsers, the list is now numbered 1, 2, 3 |
| [#2003](https://github.com/py-pdf/fpdf2/pull/2003) | Robustness: `bgcolor="eeeeee"` (six hex digits without `#`, common in email HTML) raised `ValueError`; it is now read like browsers do |
| [#2002](https://github.com/py-pdf/fpdf2/pull/2002) | Robustness: `<ul type="CIRCLE">` raised `NotImplementedError`; list type keywords are now case-insensitive like in browsers |
| [#2001](https://github.com/py-pdf/fpdf2/pull/2001) | Feature gap: css `rgb(100%, 0%, 50%)` raised `ValueError` in SVG import and `write_html()`; percentages are now read and clamped to 0-100% |
| [#2000](https://github.com/py-pdf/fpdf2/pull/2000) | SVG import: a `<polygon>` / `<polyline>` with an odd number of coordinates or empty `points` raised `IndexError`; it now draws up to the first error, as the spec says |
| [#1998](https://github.com/py-pdf/fpdf2/pull/1998) | SVG import: opacity percentages (`50%`) and an out-of-range `opacity` raised `ValueError`; percentages are read and opacity is clamped to 0-1 |
| [#1997](https://github.com/py-pdf/fpdf2/pull/1997) | SVG import: `fill="transparent"` and upper-case color keywords raised `ValueError`; transparent now paints nothing and keywords are case-insensitive |
| [#1992](https://github.com/py-pdf/fpdf2/pull/1992) | Robustness: an unsupported `align` on table cells (e.g. `middle`) raised `ValueError`; it is now ignored, keeping `<th>` centered |
| [#1991](https://github.com/py-pdf/fpdf2/pull/1991) | Robustness: css `rgb(...)` colors in `color` / `bgcolor` raised `ValueError`; they now reuse the existing rgb() parser |
| [#1990](https://github.com/py-pdf/fpdf2/pull/1990) | Bug fix: invalid table `colspan` / `rowspan` raised `ValueError` or `ZeroDivisionError`; spans are now read like browsers do |
| [#1989](https://github.com/py-pdf/fpdf2/pull/1989) | Feature gap: `<ul type="square">`, a standard HTML bullet type, raised `NotImplementedError`; it now renders ▪ (or the closest core-font bullet) |
| [#1987](https://github.com/py-pdf/fpdf2/pull/1987) | Bug fix: an `<ol type="a">` list with more than 26 items crashed `write_html()` with `IndexError`; markers now continue like browsers (aa, ab, ...) |
| [#1984](https://github.com/py-pdf/fpdf2/pull/1984) | Bug fix: `write_html()` raised `KeyError: 'href'` on a named anchor (`<a name="intro">`); its text is now rendered as plain text |

</details>

<details>
<summary><b>python-pillow/Pillow</b> &nbsp;<code>13.9k★</code> &nbsp;—&nbsp; 4 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#10174](https://github.com/python-pillow/Pillow/pull/10174) | Feature gap: `ImageOps.invert()`, `posterize()` and `solarize()` raised `NotImplementedError` for P images; the table is now applied to the palette, matching the RGB result |
| [#10177](https://github.com/python-pillow/Pillow/pull/10177) | Robustness: `Exif.get_ifd()` raised `KeyError` for a missing Interop or MakerNote IFD (most images); it now returns `{}` like the other IFDs |
| [#10173](https://github.com/python-pillow/Pillow/pull/10173) | Validation: `ImageOps.posterize()` bits outside the documented 1-8 crashed or silently returned black; it now raises `ValueError` |
| [#10146](https://github.com/python-pillow/Pillow/pull/10146) | Robustness: a truncated or corrupt gzip FITS image raised a raw `zlib.error` or `EOFError`; both are now raised as `OSError`, which callers catch for broken images |

</details>

<details>
<summary><b>pydantic/pydantic-extra-types</b> &nbsp;<code>339★</code> &nbsp;—&nbsp; 5 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#454](https://github.com/pydantic/pydantic-extra-types/pull/454) | Real-world input: ISO 15924 script codes rejected `latn`, `LATN` and `" Latn "`; any case and surrounding whitespace are now accepted and normalised to `Latn` |
| [#451](https://github.com/pydantic/pydantic-extra-types/pull/451) | Real-world input: currency, country and language codes with surrounding whitespace such as `" USD "` were rejected; ten types now strip it |
| [#447](https://github.com/pydantic/pydantic-extra-types/pull/447) | CSS parity: `Color("rebeccapurple")` (CSS Color Level 4) was rejected; it now parses and `as_named()` returns it |
| [#442](https://github.com/pydantic/pydantic-extra-types/pull/442) | Consistency: a color name with surrounding whitespace (`"red "`) was rejected while hex and `rgba()` allowed it; names now accept it too |
| [#440](https://github.com/pydantic/pydantic-extra-types/pull/440) | Real-world input: ISBNs written with hyphens or spaces (`978-3-16-148410-0`, as printed on books) were rejected; they are now validated like the plain digits |

</details>

<details>
<summary><b>neuml/txtai</b> &nbsp;<code>13k★</code> &nbsp;—&nbsp; 2 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1422](https://github.com/neuml/txtai/pull/1422) | Fidelity: a list inside a blockquote became `> FirstSecond` with compact HTML; it now keeps its `-` / `1.` markers, one item per line |
| [#1408](https://github.com/neuml/txtai/pull/1408) | Fidelity: paragraphs inside a blockquote were joined with no separator (`> FirstSecond`); each now starts on its own line |

</details>

<details>
<summary><b>kornia/kornia</b> &nbsp;<code>11.4k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#5946](https://github.com/kornia/kornia/pull/5946) | Robustness: `unsharp_mask` raised `RuntimeError` for a uint8 image; integer images are now promoted to float32 first, like `guided_blur` |

</details>

<details>
<summary><b>tox-dev/tox</b> &nbsp;<code>4k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#4161](https://github.com/tox-dev/tox/pull/4161) | Correctness: `export KEY=value` in a `set_env` env file set a variable named `export KEY`; the leading `export` is now dropped, as dotenv and Docker Compose do |

</details>

<details>
<summary><b>lepture/mistune</b> &nbsp;<code>3.1k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#501](https://github.com/lepture/mistune/pull/501) | Round trip: `MarkdownRenderer` raised for the strikethrough, mark and insert plugins; it now writes them back as `~~`, `==` and `^^`, nested formatting included |

</details>

<details>
<summary><b>docling-project/docling-core</b> &nbsp;<code>294★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#872](https://github.com/docling-project/docling-core/pull/872) | Correctness: a section header at level 6 or deeper was serialized with seven or more `#` and rendered as plain text; the Markdown serializer now caps it at six, like the HTML one caps at `<h6>` |

</details>

<details>
<summary><b>mindee/doctr</b> &nbsp;<code>6.4k★</code> &nbsp;—&nbsp; 31 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#2221](https://github.com/mindee/doctr/pull/2221) | Robustness: an empty crop passed to a recognition predictor failed with `ZeroDivisionError` deep in preprocessing; it now raises a `ValueError` naming the shape |
| [#2219](https://github.com/mindee/doctr/pull/2219) | Correctness: a self-intersecting ground-truth box crashed the polygon metrics deep in GEOS; `update()` now raises a clear `ValueError` naming the broken boxes |
| [#2217](https://github.com/mindee/doctr/pull/2217) | Correctness: a 16-bit grayscale PNG came out almost all white from `read_img_as_tensor` and `decode_img_as_tensor` (Pillow clips instead of scaling); values are now shifted to 8 bits like `cv2.imdecode`, so both readers agree |
| [#2212](https://github.com/mindee/doctr/pull/2212) | Robustness: `RandomShadow` sometimes raised a bare `ValueError` when a shadow base corner was rounded onto the tip corner; that corner is now kept |
| [#2213](https://github.com/mindee/doctr/pull/2213) | Robustness: `RandomResize` turned a side under 4 pixels into 0 and crashed `Resize`; each side now keeps at least one pixel |
| [#2215](https://github.com/mindee/doctr/pull/2215) | Robustness: `RandomRotate` added a channel axis to the mask, so batches mixing rotated and unrotated samples failed in `torch.stack`; the mask now keeps its shape |
| [#2216](https://github.com/mindee/doctr/pull/2216) | Robustness: `rotate_sample` crashed on an image without any box; it now rotates the image and returns no polygon |
| [#2214](https://github.com/mindee/doctr/pull/2214) | Robustness: `detach_scores([])` raised `ValueError` from unpacking; it now returns `([], [])` |
| [#2210](https://github.com/mindee/doctr/pull/2210) | Robustness: `encode_sequences([])` without a fixed `target_size` crashed on `max()` of an empty list; it now returns an empty array |
| [#2211](https://github.com/mindee/doctr/pull/2211) | Robustness: `invert_data_structure([])` raised `IndexError` and `invert_data_structure({})` a misleading length error; empty input now gives an empty result |
| [#2209](https://github.com/mindee/doctr/pull/2209) | Correctness: `download_from_url` read short hex runs in names like `checkpoint-10.pt` as a hash and deleted correct downloads; it now needs the 8+ hex digits docTR uses |
| [#2204](https://github.com/mindee/doctr/pull/2204) | Robustness: an interrupted download left a truncated file that later calls reused; downloads now go to a `.part` file moved into place only when complete |
| [#2205](https://github.com/mindee/doctr/pull/2205) | Correctness: `encode_crop` wrote a float crop with values in `[0, 1]` as an almost black image; it is now scaled to `uint8` first and gives the same bytes as the `uint8` crop |
| [#2201](https://github.com/mindee/doctr/pull/2201) | Robustness: `tensor_from_numpy` crashed on an `(H, W)` grayscale image with `uint8` or `float16`; it now gets a channel axis with every dtype, like with `float32` |
| [#2206](https://github.com/mindee/doctr/pull/2206) | Correctness: `estimate_orientation` gave a wrong angle for a float image with values in `[0, 1]`; it is now scaled to `uint8` first and gets the same angle as the `uint8` image |
| [#2203](https://github.com/mindee/doctr/pull/2203) | Robustness: `WordGenerator` accepted `min_chars > max_chars` or `min_chars < 1` and only failed while sampling; it now raises a clear `ValueError` when created |
| [#2193](https://github.com/mindee/doctr/pull/2193) | Correctness: `rotate_abs_points` and `rotate_boxes` truncated the rotation matrix to integers for integer coordinates, collapsing them; it is now built in floating point |
| [#2191](https://github.com/mindee/doctr/pull/2191) | Robustness: `crop_detection` raised `ValueError` on an image without any box; empty box arrays are now returned as is and the image is still cropped |
| [#2202](https://github.com/mindee/doctr/pull/2202) | Robustness: `Block()` and `Line([])` crashed with a bare `IndexError`; they now raise a `ValueError` saying the geometry has to be passed |
| [#2200](https://github.com/mindee/doctr/pull/2200) | Correctness: `extract_crops` gave an empty or wrong crop for a box going past the image edge; coordinates are now clamped to the image |
| [#2199](https://github.com/mindee/doctr/pull/2199) | Correctness: `remap_boxes` truncated integer boxes to zero; they are now remapped in floating point |
| [#2198](https://github.com/mindee/doctr/pull/2198) | Correctness: `polygon_patch` scaled the geometry passed to it in place, overwriting a word's relative coordinates; the patch is now built from a scaled copy |
| [#2197](https://github.com/mindee/doctr/pull/2197) | Robustness: `straighten_page` crashed on grayscale pages; `(H, W)` and `(H, W, 1)` pages are now straightened like each channel of a color page |
| [#2195](https://github.com/mindee/doctr/pull/2195) | Robustness: `rotate_image` crashed on grayscale images with `expand=True` and dropped the axis of `(H, W, 1)` images; both now rotate like each channel of a color image |
| [#2196](https://github.com/mindee/doctr/pull/2196) | Robustness: a `Block` with only artefacts got an objectness score of `NaN`, making the JSON export invalid; it now takes the confidence of its artefacts |
| [#2194](https://github.com/mindee/doctr/pull/2194) | Correctness: `nms` divided 0 by 0 for boxes without any area and suppressed them even when far apart; their overlap is now 0, like `box_iou` |
| [#2189](https://github.com/mindee/doctr/pull/2189) | Correctness: `decode_sequence` read a negative index from the end of the vocab, so the default EOS (`-1`) came back as the last character; it now raises a clear `AssertionError` |
| [#2192](https://github.com/mindee/doctr/pull/2192) | Correctness: `TableCellMetric` gave an F1 of `None` when no cell matched although recall and precision were 0, so training logged an empty dataset; the F1 is now 0 |
| [#2190](https://github.com/mindee/doctr/pull/2190) | Correctness: `get_colors(161)` returned 162 colors because of a float hue step and `get_colors(0)` crashed, breaking KIE page rendering; it now returns exactly `n` colors |
| [#2188](https://github.com/mindee/doctr/pull/2188) | Correctness: `bbox_to_polygon` returned the corners crossed, giving a zero-area bow-tie polygon; they now go around the box in order |
| [#2187](https://github.com/mindee/doctr/pull/2187) | Robustness: a `Block` with artefacts but no text lines raised `IndexError` while resolving its geometry; it now uses the first artefact, which the exporters already handle |

</details>

<details>
<summary><b>adbar/trafilatura</b> &nbsp;<code>7k★</code> &nbsp;—&nbsp; 4 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1013](https://github.com/adbar/trafilatura/pull/1013) | Correctness: feed discovery matched `rel="alternate"` exactly, so feeds declared as `rel="Alternate"` or `rel="alternate feed"` were not found; `rel` is now read as case-insensitive keywords |
| [#1002](https://github.com/adbar/trafilatura/pull/1002) | Correctness: an RSS feed whose item HTML contained a `<link>` tag was read as Atom and lost all its item links; RSS-rooted feeds are now read as RSS first (linear-time root check) |
| [#997](https://github.com/adbar/trafilatura/pull/997) | Correctness: an inline `<q>` was converted like a block quote and split its paragraph; it is now unwrapped, so the sentence stays in one piece |
| [#984](https://github.com/adbar/trafilatura/pull/984) | Correctness: a list nested in a numbered item was indented 2 spaces, so Markdown renderers showed it as sibling items; it is now indented to the parent item's text, as CommonMark requires |

</details>

<details>
<summary><b>JoshData/python-email-validator</b> &nbsp;<code>1.5k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#183](https://github.com/JoshData/python-email-validator/pull/183) | Correctness: with domain literals allowed, `me@[ipv6:::1]` was rejected although RFC 5321 defines the `IPv6:` tag as a case-insensitive ABNF literal; the tag is now matched in any case |

</details>
<details>
<summary><b>pikepdf/pikepdf</b> &nbsp;<code>2.8k★</code> &nbsp;—&nbsp; 3 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#751](https://github.com/pikepdf/pikepdf/pull/751) | Robustness: an ICC-based image whose profile stream omits the required `/N` made `PdfImage.mode` and `as_pil_image()` raise `KeyError`; the mode now comes from the profile's own colour space (extended by the maintainer into `icc_ncomponents()`) |
| [#750](https://github.com/pikepdf/pikepdf/pull/750) | Robustness: an image with `/ColorSpace [/CalRGB]` and no parameter dictionary raised `IndexError` in `as_pil_image()`; it now falls back to the device colour space (merged to main by the maintainer) |
| [#749](https://github.com/pikepdf/pikepdf/pull/749) | Robustness: an unknown page label style such as `/S /Z` made `page.label` raise `KeyError`; it now warns and keeps the prefix, like other invalid styles (merged to main by the maintainer) |

</details>
<details>
<summary><b>mozman/ezdxf</b> &nbsp;<code>1.5k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1463](https://github.com/mozman/ezdxf/pull/1463) | Correctness: `MLine.transform()` kept a stale scale factor under 2D scaling and rotate-plus-scale, and put one-sided elements on the wrong side when mirrored; it now uses the same OCS transform as CIRCLE and ARC (fixes #1457) |

</details>
<details>
<summary><b>0xabu/pdfannots</b> &nbsp;<code>674★</code> &nbsp;—&nbsp; 5 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#129](https://github.com/0xabu/pdfannots/pull/129) | Robustness: one outline naming a destination the document does not define stopped the outline loop, so every later outline was lost too (`2017.pdf`: 70 of 530 kept); that one outline is now skipped with a warning and 520 are kept |
| [#128](https://github.com/0xabu/pdfannots/pull/128) | Robustness: a page whose `/Annots` array listed a non-annotation dictionary (a link's action dict, as in a published paper) stopped the run with `AssertionError`; entries without a valid `/Subtype` are now skipped |
| [#127](https://github.com/0xabu/pdfannots/pull/127) | Robustness: outlines pointing to pages not in the document (page excerpts that kept their bookmarks; 9 of 67 ICDAR 2013 PDFs) made the run fail at the end and print nothing; such outlines are now ignored |
| [#126](https://github.com/0xabu/pdfannots/pull/126) | Robustness: a page whose `/MediaBox` lists its corners in the other order (allowed by the PDF spec) crashed the whole run; rectangles are now normalized |
| [#125](https://github.com/0xabu/pdfannots/pull/125) | Robustness: an annotation whose `/Contents` or `/Subtype` was an indirect object crashed the whole run (`AttributeError` / `AssertionError`); both are now resolved with `resolve1()` like the other entries |

</details>
<details>
<summary><b>deeplook/svglib</b> &nbsp;<code>371★</code> &nbsp;—&nbsp; 30 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#578](https://github.com/deeplook/svglib/pull/578) | Correctness: a gradient that refers with `href` to one that refers to another took the attributes of the first only, so the one at the end of the chain had no stops and was not painted; the whole chain is now followed, and a cycle still ends |
| [#577](https://github.com/deeplook/svglib/pull/577) | Correctness: a percentage in the geometry of a gradient was read against the units of the element that wrote it, so `x2="50%"` on a gradient that took `userSpaceOnUse` from its `href` was 0.5 user units; it is now of the viewport once the units are known |
| [#576](https://github.com/deeplook/svglib/pull/576) | Correctness: a `<clipPath>` with `clipPathUnits="objectBoundingBox"` was read in user units, so the clip was a tiny shape at the origin and the element disappeared; it is now stretched to the bounding box of a shape or a group, as in browsers |
| [#572](https://github.com/deeplook/svglib/pull/572) | Correctness: a gradient in the units of the bounding box was drawn in the user space on a shape that is not square, so a radial gradient was a circle and the lines of a slanted linear gradient stayed perpendicular to the axis; it is now stretched with the box, with the matrix of the box, as in browsers |
| [#571](https://github.com/deeplook/svglib/pull/571) | Correctness: the `preserveAspectRatio` of a nested `<svg>` with `yMin` or `yMax` put the viewBox at the wrong edge (`xMidYMin meet` at the bottom, `xMidYMax meet` at the top) because the alignment was written for the PDF space of the outermost `<svg>`; it now follows the downward y of the parent |
| [#570](https://github.com/deeplook/svglib/pull/570) | Correctness: a percentage in `x1`, `y1`, `x2`, `y2`, `cx`, `cy`, `fx`, `fy` or `r` of a gradient in user space units was read as a fraction of 1 user unit, so `x2="50%"` gave a flat color; it is now a percentage of the viewport (width, height, or the normalized diagonal for `r`), as in browsers |
| [#568](https://github.com/deeplook/svglib/pull/568) | Correctness: the `gradientTransform` of a linear or radial gradient was ignored, so a gradient rotated or scaled by Figma or Illustrator ran in the wrong direction; it is now applied in both units and through `href`, and a transform that cannot be inverted paints nothing, as in Chrome |
| [#569](https://github.com/deeplook/svglib/pull/569) | Correctness: a linear gradient with both ends in the same place, or a radial gradient with a radius of 0, was painted in the first color or in black; it is now one color, with the color and opacity of its last stop, as the specification says |
| [#567](https://github.com/deeplook/svglib/pull/567) | Correctness: a gradient with `spreadMethod="reflect"` or `"repeat"` was painted black past its ends; its stops are now laid one period after the other over the shape, every other period back to front for `reflect`, and a gradient that would need more than 200 periods or 10,000 stops is padded |
| [#564](https://github.com/deeplook/svglib/pull/564) | Correctness: the `offset` of a gradient stop above 1, below 0 or before the previous stop put the colors out of order or past the end; it is now kept between 0 and 1 and at least the previous offset, as in the specification |
| [#563](https://github.com/deeplook/svglib/pull/563) | Correctness: a gradient that refers to another with `href` did not take its coordinates, units and spread method from it, so a gradient that only added stops lost its direction; the attributes it does not set are now inherited |
| [#562](https://github.com/deeplook/svglib/pull/562) | Correctness: Figma's `stop-color="var(--fill-0, #171D25)"` was not read in a gradient stop, so the stop and the gradient came out black; `var()` is now resolved in `stop-color` and `stop-opacity` (6 gradients compared with Chrome) |
| [#560](https://github.com/deeplook/svglib/pull/560) | Correctness: CSS Color 4 `hwb()` colors were not read and the shape was not drawn; they are now converted to sRGB with the algorithm of the specification (hue units, whiteness and blackness as percentages or numbers, `none`, opacity), checked against 30 colors computed by Chrome |
| [#559](https://github.com/deeplook/svglib/pull/559) | Correctness: `stop-color: currentColor` on a gradient stop made `svg2rlg()` fail with an `AttributeError`; it is now the inherited color of the stop, or black when none is set |
| [#558](https://github.com/deeplook/svglib/pull/558) | Correctness: a gradient stop styled by a CSS rule (`.cls-1 { stop-color: #fff }`, as Illustrator exports) was black, and a `<style>` outside `<defs>` was read too late; a `<style>` now applies to the whole document |
| [#554](https://github.com/deeplook/svglib/pull/554) | Correctness: Figma's and VS Code's `fill="var(--fill-0, #171D25)"` was not read and the shape was not drawn; `var()` is now the custom property of the element or an ancestor (style attribute or CSS rule), or its fallback, with limits on replacements, length and work so a small SVG cannot make it take exponential time (merged by deeplook) |
| [#555](https://github.com/deeplook/svglib/pull/555) | Correctness: `oklch()` and `oklab()` colors (design tools, social preview images) were not read and the shape was not drawn; they are now converted to sRGB with Ottosson's matrices, with `deg`/`grad`/`rad`/`turn` hues, percentages, `none` and an opacity (merged by deeplook) |
| [#553](https://github.com/deeplook/svglib/pull/553) | Correctness: a `<clipPath>` without any shape drew the whole element instead of clipping it away, which is what browsers do for an empty clip region (merged by deeplook) |
| [#551](https://github.com/deeplook/svglib/pull/551) | Correctness: `<use href="#r" x="20px" y="1in"/>` drew the element at the origin because the units made its translate unreadable; `x` and `y` are now converted as lengths, so units, percentages and `em` work (merged by deeplook) |
| [#550](https://github.com/deeplook/svglib/pull/550) | Robustness: Figma's `width="auto" height="auto"` on the root `<svg>` (ProtonVPN flags) failed with `ValueError`; `auto` now reads like a missing attribute and the viewBox gives the size (merged by deeplook) |
| [#548](https://github.com/deeplook/svglib/pull/548) | Correctness: `fill="currentcolor"`, `CURRENTCOLOR` or `currentColor !important` drew black instead of the parent's `color`; the keyword is now matched without regard to case (merged by deeplook) |
| [#549](https://github.com/deeplook/svglib/pull/549) | Correctness: `em` and `ex` in shape geometry always used 16px, so `<rect width="2em">` inside `font-size="10px"` was 32 units wide instead of 20; they now resolve against the font size of the element, as in browsers |
| [#547](https://github.com/deeplook/svglib/pull/547) | Correctness: an `<image>` that references an SVG file drew it at its own size, ignoring the `<image>`'s `width` and `height` (issue #237); it is now fitted to that viewport with its own `preserveAspectRatio`, as in browsers and Inkscape |
| [#546](https://github.com/deeplook/svglib/pull/546) | Correctness: draw.io writes `light-dark()` colors, which svglib could not read, so shapes lost their fill or stroke; the first (light) color is now used, as CSS does without a dark `color-scheme` |
| [#543](https://github.com/deeplook/svglib/pull/543) | Correctness: `fill="hsl(120deg, 100%, 50%)"` was drawn black; hues with a CSS angle unit (`deg`, `grad`, `rad`, `turn`) are now read |
| [#544](https://github.com/deeplook/svglib/pull/544) | Correctness: a `clip-path` set in CSS or as a quoted `url("#id")` was ignored, so Illustrator and svgo/matplotlib files lost their clipping; it is now read like gradient fills |
| [#540](https://github.com/deeplook/svglib/pull/540) | Correctness: nested `<svg viewBox>` content was drawn at 75% of its `width`/`height` because the px-to-pt factor was applied twice; it now fills its viewport, as in browsers |
| [#542](https://github.com/deeplook/svglib/pull/542) | Correctness: `fill="rebeccapurple"` or `"lightgray"` left shapes unfilled (missing from ReportLab) and `darkseagreen` used ReportLab's different shade; these CSS colors are now looked up first |
| [#541](https://github.com/deeplook/svglib/pull/541) | Correctness: color names in any case (`fill="White"`, `RGB(...)`) left shapes without a fill or stroke; keywords and function names are now case-insensitive, as in CSS |
| [#537](https://github.com/deeplook/svglib/pull/537) | Correctness: CSS font-size keywords such as `large` and `smaller` made `svg2rlg()` fail with `ValueError`; they now use the CSS Fonts scale |

</details>
<details>
<summary><b>trentm/python-markdown2</b> &nbsp;<code>2.8k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#758](https://github.com/trentm/python-markdown2/pull/758) | Correctness: the `footnotes` extra wrote an empty footnotes block (a stray `<hr>`) when no footnote was referenced |

</details>
<details>
<summary><b>frostming/marko</b> &nbsp;<code>470★</code> &nbsp;—&nbsp; 28 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#352](https://github.com/frostming/marko/pull/352) | Correctness: the blocks of a footnote after the first one (a second paragraph, a quote, a code block) were written at the start of the line, so they were outside the footnote when parsed again; they are now indented by four spaces, as the ones of a list item are |
| [#351](https://github.com/frostming/marko/pull/351) | Correctness: a continuation line of a link or image title that started with a block marker (`- `, `# `, `> `) was written without the escape and began a list or heading of its own when parsed again, which cut the link short; the lines of a title after the first are now escaped like the ones of the text around it |
| [#349](https://github.com/frostming/marko/pull/349) | Correctness: a continuation line inside an emphasis, a link or an image that started with a block marker (`- `, `# `, `> `, a fence) was written without the escape and began a list, heading, quote or code block of its own when parsed again; these lines are now escaped like the ones of a paragraph |
| [#347](https://github.com/frostming/marko/pull/347) | Correctness: the line break after an escaped backslash (`foo\\` then a newline) stayed inside the text, so a list or heading marker at the start of the next line began a block of its own when written back; the line break is now parsed as a soft line break and the marker is escaped |
| [#348](https://github.com/frostming/marko/pull/348) | Correctness: a continuation line that started with an indented run of delimiters (`***`) was written back with only its first character escaped, so the rest of the run paired with the emphasis opened on the line before and changed the text; the whole run is now escaped |
| [#345](https://github.com/frostming/marko/pull/345) | Correctness: a list item that starts with an empty quote (`- >`) lost its marker when written back and came out as an indented quote; the blank line the empty quote renders now writes the prefix of the line it is on, also for a nested and an ordered item |
| [#344](https://github.com/frostming/marko/pull/344) | Correctness: a link reference definition as the first line of a list item left the item with the prefix of its first line, so the marker of the next item was read as part of it and two items became one; the next item now starts after it |
| [#340](https://github.com/frostming/marko/pull/340) | Correctness: a backslash in the text at the end of a line (`foo\` followed by a space and a newline) was written next to the line break, so the two joined into a hard line break and the text changed; the backslash is now escaped |
| [#342](https://github.com/frostming/marko/pull/342) | Correctness: only the last list before an indented code block was indented, so a list of another kind before it read the indented one as a sublist; all the lists of the run are now indented |
| [#341](https://github.com/frostming/marko/pull/341) | Correctness: a continuation line of a multi-line setext heading that started with a block marker (`- `, `# `, `> `, a fence) lost its indentation when written back and became a list, heading or quote of its own, cutting the heading short; such lines are now escaped |
| [#339](https://github.com/frostming/marko/pull/339) | Correctness: a paragraph line that started with an HTML tag (`<!-- -->`, `<div>`, `<pre>`) was written without its indentation and ended the paragraph, splitting the text into a block of its own (seen in a sentence-transformers template); the line is now indented, or its `<` escaped |
| [#338](https://github.com/frostming/marko/pull/338) | Correctness: a `*` in the text of emphasis (`__*nix__`, `_*_`) joined the `*` that `MarkdownRenderer` writes around it, so bold `*nix` came back as a star followed by bold text; the star in the text is now escaped |
| [#337](https://github.com/frostming/marko/pull/337) | Correctness: a paragraph line in a list item or quote that started with a number (`2026.`) was written without indentation and read as a new list, which split the item (seen in the pikepdf and OCRmyPDF release notes); such lines are now escaped |
| [#330](https://github.com/frostming/marko/pull/330) | Correctness: a list that starts a list item (`* - a`) was re-rendered with the outer marker before every inner item, so one nested list broke into separate outer items |
| [#322](https://github.com/frostming/marko/pull/322) | Correctness: an indented code block after a list was re-rendered as a paragraph of the last item, because the markers were not indented past column 4 (the build commands of the Liberation fonts README ended up in a list item) |
| [#321](https://github.com/frostming/marko/pull/321) | Correctness: `MarkdownRenderer` put a space between CJK characters and latin letters inside code blocks too, changing the code (`print("opensearch产品文档")`); fenced and indented code is now kept as written |
| [#320](https://github.com/frostming/marko/pull/320) | Correctness: `MarkdownRenderer` wrote `<foo@bar.example.com>` back as `<mailto:foo@bar.example.com>`, changing the visible link text; email autolinks now round-trip unchanged |
| [#319](https://github.com/frostming/marko/pull/319) | Performance: long runs of brackets made link parsing quadratic (16,000 bytes took 2.7 s); the link after `]` is now looked for before the bracket pairing check |
| [#317](https://github.com/frostming/marko/pull/317) | Performance: a line in n nested block quotes made the quote prefix regex backtrack about 2<sup>n</sup> ways, so 26 levels took 5 seconds to parse; the space after `>` is now matched without backtracking |
| [#316](https://github.com/frostming/marko/pull/316) | Correctness: the continuation-line escaping of #310 was skipped with `extensions=["gfm"]`, which renders paragraphs itself for task list checkboxes, so an indented `# bar` still became a heading |
| [#315](https://github.com/frostming/marko/pull/315) | Correctness: a link reference definition inside a list item or quote was re-rendered outside it, which split the list in two or emptied the quote; it now keeps the container prefix |
| [#310](https://github.com/frostming/marko/pull/310) | Correctness: an indented paragraph line starting with `-`, `#`, `***` or `1.` (common in docstrings) became a list, heading or rule when re-rendered; such markers are now escaped |
| [#312](https://github.com/frostming/marko/pull/312) | Correctness: bold italic written `**_foo_**` was re-rendered as `***foo***`, which parses as italic around bold, and `*_foo_*` became bold; emphasis nested directly in emphasis now uses the other delimiter |
| [#305](https://github.com/frostming/marko/pull/305) | Correctness: every ordered list marker was re-rendered with `.`, so `1)` lists became `1.` lists and a `)` list after a `.` list merged into it; the delimiter is now kept |
| [#306](https://github.com/frostming/marko/pull/306) | Correctness: empty list items were dropped when re-rendering, so a list could lose items or disappear; the marker of an empty item is now written |
| [#304](https://github.com/frostming/marko/pull/304) | Correctness: a setext heading over several lines was re-rendered as a one-line ATX heading, pushing the other lines into a paragraph; multi-line headings now stay setext |
| [#303](https://github.com/frostming/marko/pull/303) | Correctness: lines of an HTML block inside a quote or list item lost their `>` or indent, so `> <details>…</details>` fell out of the quote; every line now keeps the container prefix |
| [#302](https://github.com/frostming/marko/pull/302) | Correctness: `MarkdownRenderer` wrote blank lines inside a block quote without `>`, so a two-paragraph quote came back as two quotes; blank lines and loose-list separators now keep the quote markers |

</details>
<details>
<summary><b>pymupdf/PyMuPDF</b> &nbsp;<code>11.1k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#5264](https://github.com/pymupdf/PyMuPDF/pull/5264) | Spec compliance: letter page labels (`/S /A`, `/S /a`) after Z continued with punctuation instead of AA, BB, …; they now follow the PDF specification (approved by JorjMcKie, who wrote the original function) |

</details>
<details>
<summary><b>facelessuser/soupsieve</b> &nbsp;<code>272★</code> &nbsp;—&nbsp; 2 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#363](https://github.com/facelessuser/soupsieve/pull/363) | Browser compatibility: `:placeholder-shown` used the raw `value` of an input; browsers sanitize it first (line breaks removed, an invalid number, email or URL counts as empty), so Soup Sieve now agrees with Chrome, Firefox and Safari (merged by facelessuser) |
| [#362](https://github.com/facelessuser/soupsieve/pull/362) | Browser compatibility: an `<input type="range">` is always clamped to its bounds, so browsers never match it with `:out-of-range`; Soup Sieve matched it when the value was outside `min`/`max`. It now resolves the bounds (0 and 100 by default) and agrees with Chrome, Firefox and Safari (merged by facelessuser) |

</details>
<details>
<summary><b>camelot-dev/camelot</b> &nbsp;<code>3.9k★</code> &nbsp;—&nbsp; 4 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#888](https://github.com/camelot-dev/camelot/pull/888) | Correctness: the stream parser raised `ZeroDivisionError` in `get_table_index()` when every glyph on the page had no width (pypdf's `issue3156.pdf`), because the only column then had no width; text that lies on a column without width now counts as covering it, as `calculate_assignment_error()` already does, and the table is returned (merged by bosd) |
| [#886](https://github.com/camelot-dev/camelot/pull/886) | Correctness: the stream parser raised `ValueError: max() iterable argument is empty` or `TypeError: cannot unpack non-iterable NoneType object` when the area it found for a table had no text, or only whitespace (10 of 1,764 PDFs of other projects); such an area now gets the existing `No tables found in table area` warning and is skipped (merged by bosd) |
| [#878](https://github.com/camelot-dev/camelot/pull/878) | Correctness: a reversed page range such as `pages="3-1"` selected no page and returned an empty `TableList` without an error, as did `"5-end"` on a 3-page PDF; it now raises a `ValueError`, and the first page of the range is checked against the page count first (merged by bosd) |
| [#866](https://github.com/camelot-dev/camelot/pull/866) | Correctness: `pages="0"` became index `-1` and silently returned the tables of the last page, labelled with its number; a page past the end failed later with a bare `IndexError`. Both now raise a `ValueError` naming the page and the page count before parsing (merged by bosd) |

</details>

<details>
<summary><b>jawah/charset_normalizer</b> &nbsp;<code>811★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#838](https://github.com/jawah/charset_normalizer/pull/838) | Correctness: `normalizer --normalize README` wrote `cp1252.README` and a dotfile `.cp1252.bashrc`, because the encoding was put before the last dot-separated part of the name, which for a file without an extension is the whole name; the name is now split with `os.path.splitext()` (merged by Ousret) |

</details>

<details>
<summary><b>narwhals-dev/narwhals</b> &nbsp;<code>1.8k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#4047](https://github.com/narwhals-dev/narwhals/pull/4047) | Correctness: on pandas `Series.hist()` returned `count` as Float64 for an empty or all-null series but as Int64 otherwise, because the zeros were made without a dtype; it is now int64 in both cases, and an all-null series no longer crashes `bin_count=` on polars older than 1.15 |

</details>

<details>
<summary><b>ocrmypdf/OCRmyPDF</b> &nbsp;<code>35.4k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1785](https://github.com/ocrmypdf/OCRmyPDF/pull/1785) | Robustness: `ocrmypdf --pages 7` on a 6-page file ran to the end, exited 0 and OCRed nothing, with no hint that page 7 does not exist; it now logs which pages the file does not have, still processes the ones it has and keeps the exit code |

</details>

<details>
<summary><b>google/sentencepiece</b> &nbsp;<code>12.2k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1393](https://github.com/google/sentencepiece/pull/1393) | Robustness: `SentencePieceProcessor(model_file=Path(...))`, `Load()`, `LoadFromFile()`, `from_file()` and `SentencePieceNormalizer(model_file=, rule_tsv=)` raised `TypeError` for a `pathlib.Path`, which `SentencePieceTrainer.Train()` already accepted; they now take any path-like object |

</details>

<details>
<summary><b>BrianPugh/cyclopts</b> &nbsp;<code>1.3k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1097](https://github.com/BrianPugh/cyclopts/pull/1097) | Correctness: a `Decimal` option given something that is not a number (`--price=abc`) showed a traceback, because `decimal.InvalidOperation` and the `ZeroDivisionError` of `Fraction('3/0')` are not a `ValueError`; they are `ArithmeticError`, like the `OverflowError` already handled, so the conversion now reports a `CoercionError` and the CLI exits with code 2 (merged by BrianPugh) |

</details>

<details>
<summary><b>lmcinnes/umap</b> &nbsp;<code>8.3k★</code> &nbsp;—&nbsp; 1 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#1369](https://github.com/lmcinnes/umap/pull/1369) | Correctness: `fit`, `transform` and `update` kept a `csr_array`, `csc_array` or `coo_array` as it was, and the sparse code then failed in numba with a `TypingError`, while the same data as a `csr_matrix` worked; the validated sparse input is now converted to a `csr_matrix` at the three `check_array(accept_sparse="csr")` sites (merged by lmcinnes) |

</details>

<details>
<summary><b>agronholm/typeguard</b> &nbsp;<code>1.8k★</code> &nbsp;—&nbsp; 4 merged &nbsp;<i>(click to expand)</i></summary>

| PR | Contribution |
|---|---|
| [#576](https://github.com/agronholm/typeguard/pull/576) | Correctness: Pattern and Match had no checker, so the str or bytes argument was ignored: re.compile(b'x') passed as Pattern[str], and a compiled pattern passed as Match[str]. The checker now verifies the kind of object and the str or bytes flavour the pattern was compiled from. Merged by jaraco. |
| [#575](https://github.com/agronholm/typeguard/pull/575) | Correctness: Counter had no checker registered, so a plain dict passed as Counter[str] and Counter({1: 2}) passed as Counter[str] too. Counter gets its own checker with a single key argument, since its values are always counts and not the two arguments check_mapping unpacks. Merged by jaraco. |
| [#574](https://github.com/agronholm/typeguard/pull/574) | Correctness: ChainMap, defaultdict and OrderedDict had no checkers registered, so their key and value types were dropped, and a plain dict passed as OrderedDict[str, int] or as a DefaultDict. The concrete types are now looked up through check_mapping, which already covers the contents, so one code path serves all three. Merged by jaraco. |
| [#573](https://github.com/agronholm/typeguard/pull/573) | Correctness: KeysView, ValuesView and ItemsView had no checkers, so their arguments were dropped and d.items() passed as ItemsView[int, str], the exact reverse of the real types. The views are now checked element by element like the other collections, and ItemsView reports the key and the value separately as check_mapping does. Merged by jaraco. |

</details>

</details>

---

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#story"><img src="./assets/banners/06-story.svg" width="880" alt="Step 6 of 7: My Story" /></a>

</div>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#story"><img src="./assets/story.svg" width="880" alt="My story: B.Tech, software engineering, the AI shift, open source, Deloitte USI and IIT Patna" /></a>

</div>

<p align="center">
<a href="https://chandan-kumar-ai-engineer.vercel.app/Chandan_Kumar_Forward_Deployed_Engineer_Resume.pdf"><img src="https://img.shields.io/badge/Resume-111111?style=for-the-badge&logoColor=6EC63A" alt="Resume" /></a>
&nbsp;
<a href="https://github.com/RavSinghChandan"><img src="https://img.shields.io/badge/GitHub-111111?style=for-the-badge&logoColor=6EC63A&logo=github" alt="GitHub" /></a>
&nbsp;
<a href="https://www.linkedin.com/in/rav-chandan-kumar-singh-767374315/"><img src="https://img.shields.io/badge/LinkedIn-111111?style=for-the-badge&logoColor=6EC63A" alt="LinkedIn" /></a>
</p>

---

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app/#contact"><img src="./assets/banners/07-contact.svg" width="880" alt="Step 7 of 7: Contact Me" /></a>

</div>

<div align="center">

<img src="./assets/heads/contact.svg" width="880" alt="Let's Build Something Real. Hiring? Let's talk." />

</div>

<p align="center">
<a href="mailto:ravchandan15@gmail.com"><img src="https://img.shields.io/badge/Email_me-6EC63A?style=for-the-badge&logoColor=black" alt="Email me" /></a>
&nbsp;
<a href="https://chandan-kumar-ai-engineer.vercel.app/Chandan_Kumar_Forward_Deployed_Engineer_Resume.pdf"><img src="https://img.shields.io/badge/Resume-111111?style=for-the-badge&logoColor=6EC63A" alt="Resume" /></a>
</p>

<table align="center">
<tr><td><a href="mailto:ravchandan15@gmail.com"><img src="./assets/contact/email.svg" width="284" alt="email" /></a></td><td><a href="https://www.linkedin.com/in/rav-chandan-kumar-singh-767374315/"><img src="./assets/contact/linkedin.svg" width="284" alt="linkedin" /></a></td><td><a href="https://github.com/RavSinghChandan"><img src="./assets/contact/github.svg" width="284" alt="github" /></a></td></tr>
<tr><td><a href="https://www.youtube.com/@aiwithrav"><img src="./assets/contact/youtube.svg" width="284" alt="youtube" /></a></td><td><a href="https://www.instagram.com/ai_with_rav/"><img src="./assets/contact/instagram.svg" width="284" alt="instagram" /></a></td><td><a href="https://chandan-kumar-ai-engineer.vercel.app/Chandan_Kumar_Forward_Deployed_Engineer_Resume.pdf"><img src="./assets/contact/resume.svg" width="284" alt="resume" /></a></td></tr>
</table>

<div align="center">

<a href="https://chandan-kumar-ai-engineer.vercel.app"><img src="./assets/footer.svg" width="880" alt="Footer: Chandan Kumar, Software Engineer II at Deloitte USI, IIT Patna M.S., open to roles" /></a>

</div>

<p align="center"><sub><a href="https://chandan-kumar-ai-engineer.vercel.app/#projects">Projects</a> &nbsp;·&nbsp; <a href="https://chandan-kumar-ai-engineer.vercel.app/#by-numbers">Proof</a> &nbsp;·&nbsp; <a href="https://chandan-kumar-ai-engineer.vercel.app/#experience">Experience</a> &nbsp;·&nbsp; <a href="https://chandan-kumar-ai-engineer.vercel.app/#skills">How I Work</a> &nbsp;·&nbsp; <a href="https://chandan-kumar-ai-engineer.vercel.app/#opensource">Open Source</a> &nbsp;·&nbsp; <a href="https://chandan-kumar-ai-engineer.vercel.app/#story">Story</a> &nbsp;·&nbsp; <a href="https://chandan-kumar-ai-engineer.vercel.app/#contact">Contact</a></sub></p>
