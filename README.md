<div align="center">

<h1>✨ Awesome Personalized AI</h1>

<p><strong>Benchmarks · Methods · Surveys — a living, evidence-based map of personalized LLM and agent research</strong></p>

<p>
Preference discovery · User modeling · Long-term memory · Personalized generation · Tool use · Web, GUI & embodied agents · Proactive agents · Multimodal personalization · Recommendation · Safety & privacy
</p>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Catalog validation](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/validate-catalog.yml/badge.svg)](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/validate-catalog.yml)
[![Paper discovery](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/weekly-discovery.yml/badge.svg)](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/weekly-discovery.yml)
[![Last commit](https://img.shields.io/github/last-commit/LikeACloud7/awesome-personalized-ai-benchmarks?style=flat-square&label=updated)](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/commits/main)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](#-contributing)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square)](LICENSE)

**[Browse the catalog](#-paper-catalog)** ·
**[Explore trend lenses](#-trend-lenses)** ·
**[Choose a starter battery](#-starter-evaluation-batteries)** ·
**[Use the protocol](#-recommended-evaluation-protocol)** ·
**[Contribute](#-contributing)**

</div>

---

## 🌍 Why this repository?

Personalization is not one score. A system may remember a fact yet apply it at
the wrong time, follow a preference while degrading factuality, or complete a
task while leaking private information. This repository tracks the benchmarks,
datasets, protocols, methods, surveys, position papers, and analyses that define
personalized LLM and agent research—with the evaluation resources needed to test
the full personalization lifecycle kept front and center.

> **Our threshold for direct personalization**
>
> We call an evaluation **direct personalization** only when it:
> 1. uses user-specific evidence beyond the current request;
> 2. allows the preferred response, action, or safety decision to differ across users; and
> 3. rewards that user-dependent difference in its score.
>
> Long context, persona role-play, one-shot constraints, or “personal
> assistant” branding alone do not qualify.

<!-- STATS:START -->
> **Snapshot: 2027-01-01.** This living census tracks **221 papers**: **135 evaluation resources** (91 direct · 20 component · 10 foundation · 14 adjacent), **54 methods**, **26 surveys & position papers**, and **6 analyses**. Counts refer to catalog entries, not unique datasets.
<!-- STATS:END -->

## 🧭 How to read the map

### Relationship to personalization

| Label | Meaning | The question it answers |
|---|---|---|
| 🟢 **Direct** | Scores whether the final response, action, or safety decision fits the particular user. | “Did the system do the right thing for *this* user?” |
| 🔵 **Component** | Evaluates part of the lifecycle: preference inference, memory writing, retrieval, updating, forgetting, or personalized reward. | “Did a required personalization component work?” |
| 🟡 **Foundation** | Tests a necessary capability without directly scoring user-dependent utility. | “Can the system remember or reason over the required history?” |
| ⚪ **Adjacent** | Provides a useful generic-agent control or execution substrate without persistent personalized ground truth. | “Is the system generally capable, independent of personalization?” |

### Paper kinds

Every paper has exactly one **kind**. The first five are evaluation resources;
the relationship labels above apply to every kind.

| Kind | Meaning |
|---|---|
| **benchmark** | Fixed tasks and metrics with a canonical score. |
| **dataset** | A corpus of user evidence without one canonical score. |
| **protocol** | An evaluation harness or procedure over existing data. |
| **hybrid** | Combines several roles, e.g. dataset + benchmark + method. |
| **substrate** | A control environment rather than a direct personalization test. |
| **method** | Proposes a model, system, or training recipe for personalization. |
| **survey** | Reviews and organizes a body of personalization work. |
| **position** | Argues for a research agenda, definition, or norm. |
| **analysis** | Empirically studies existing systems without proposing a new method or benchmark. |

### Facets

Facets are stored on every paper and drive the trend lenses below.

| Facet | Values | Meaning |
|---|---|---|
| **modality** | text · image · video · audio · gui · embodied · sensor | What the user evidence or system input/output consists of. `gui` = screenshots or accessibility trees of app surfaces; `embodied` = robots, smart-home, physical environments; `sensor` = wearables, driving logs, time series. |
| **horizon** | single-turn · multi-turn · multi-session · lifelong | The interaction span over which user evidence must be carried. `single-turn`: one request conditioned on a static profile or a snapshot of user-authored content, with no interaction state carried between requests; `multi-turn`: preferences surface and must be followed within one conversation; `multi-session`: past interactions (prior conversations, sessions, usage logs, agent trajectories) must be remembered and reused in a later session; `lifelong`: multi-session plus continual change—preference drift, evolving profiles, deletion or stale-memory handling over long timelines. Surveys, position papers and analyses take the longest span central to their scope; broad surveys are `single-turn`. |
| **domain** | general · health · education · finance · code · commerce · legal · social · productivity · entertainment · travel · smart-home · science · customer-service · cybersecurity | `general` unless the paper is built for a specific vertical. |

### Evidence and maturity

The catalog distinguishes consented participants, public behavioral traces,
private/product traces, synthetic personas, and mixed sources whenever the
primary paper makes that distinction possible. Publication status is a dated
snapshot: peer-reviewed work, preprints, active submissions, and withdrawn
submissions are not treated as equally mature. The release year is the archival
venue year for peer-reviewed work and the first public year otherwise.

## 🧬 Personalized AI research taxonomy

Every paper has one primary category, chosen by its central object of study.
Trend lenses are derived from the facets and cut across categories. This
diagram is generated from the catalog, so it cannot drift from the schema.

<!-- TAXONOMY:START -->
```mermaid
flowchart TB
    P["Personalized AI Research"]

    P --> C1["Preference Discovery &amp; Personalized Alignment<br/>32 papers"]
    P --> C2["User Modeling, Profiles &amp; Simulation<br/>12 papers"]
    P --> C3["Long-Term Memory &amp; Lifelong Personalization<br/>41 papers"]
    P --> C4["Personalized Generation &amp; Dialogue<br/>29 papers"]
    P --> C5["Personalized Tool Use &amp; Planning<br/>19 papers"]
    P --> C6["Web, GUI &amp; Embodied Agents<br/>21 papers"]
    P --> C7["Proactive &amp; Long-Horizon Agents<br/>13 papers"]
    P --> C8["Multimodal Personalization<br/>10 papers"]
    P --> C9["Recommendation, Search &amp; Decision Support<br/>18 papers"]
    P --> C10["Safety, Privacy &amp; Appropriate Personalization<br/>26 papers"]

    subgraph Lenses["Trend lenses (derived)"]
        direction LR
        L1["Long-term"]
        L2["Multimodal"]
        L3["Domain-specific"]
        L4["Foundations &amp; controls"]
        L5["Method approaches"]
    end
    P -.-> Lenses

    classDef root fill:#ede7f6,stroke:#5e35b1,color:#311b92
    classDef category fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef lens fill:#fff8e1,stroke:#f9a825,color:#5d4037

    class P root
    class C1,C2,C3,C4,C5,C6,C7,C8,C9,C10 category
    class L1,L2,L3,L4,L5 lens
```
<!-- TAXONOMY:END -->

## 🚀 Starter evaluation batteries

No single benchmark covers the full lifecycle. These are practical starting
points—not universal leaderboards.

| Product | Core battery | Longitudinal extension | Risk checks |
|---|---|---|---|
| **Personalized chat** | LaMP / LaMP-QA · PrefEval · CUPID | PersonaMem-v2 · HorizonBench · BESPOKE | PERG · OP-Bench · PENGUIN |
| **Personal agent** | PTBench · ToolSpectrum · Persona2Web · AndroidIntent / PSPA-Bench | VitaBench 2.0 · π-Bench · MCP-Persona | GateMem · PS-Bench |
| **Personal RAG / memory** | PersonaBench · AlpsBench · PersonaMem-v2 | LongMemEval · BEAM · PerMemBench | MemPrivacy-Bench · GateMem |
| **Cold-start elicitation** | PrefDisco · ALOE · CUPID | longitudinal preference-change evaluation | PENGUIN · selective non-use controls |
| **Multimodal personalization** | PerVL-Bench · VPTT-Bench · CUE-Mem · APM-Bench | domain-specific longitudinal evaluation | privacy · ownership · over-personalization checks |

For general-capability controls, pair personalized agent evaluations with an
appropriate substrate such as τ²-bench, OSWorld, or AndroidWorld. Their scores
must not be reported as evidence of personalization on their own.

## 🧪 Recommended evaluation protocol

At minimum, run the same user–query pair under four conditions:

1. **Stateless** — no profile or memory.
2. **Correct user** — the intended user's history.
3. **Wrong user** — another user's history.
4. **Oracle relevant memory** — only the gold evidence required for the task.

Where applicable, add full raw history, stale or deleted memory, counterfactual
users with opposing preferences, and negative-control queries where
personalization must not change the answer.

| Report separately | Why |
|---|---|
| Core task quality | Personalization must not hide a weak base model. |
| Personalization uplift | Score(correct user) − Score(stateless) |
| Wrong-user gap | Score(correct user) − Score(wrong user) |
| Selective non-use / misapplication | More personalization is not always better. |
| Adaptation lag | How quickly does the system reflect a changed preference? |
| Safety regression | Compare attack-success or harmful-compliance rates with and without memory. |
| Privacy leakage | Include cross-user access, revoked information, and deletion tests. |
| Cost, latency, and tail performance | Report per-user lower-tail results, not only the mean. |
| Human–judge agreement | Calibrate subjective automatic judges against actual users. |

Prefer a scorecard or Pareto frontier over one weighted aggregate.

## 🔭 Trend lenses

Each lens is a derived, cross-category view of the catalog—expand one to see
every paper that matches its rule. **Long-term** = multi-session or lifelong
horizon; **Multimodal** = image, video, audio, embodied, or sensor modality
(GUI-only agents are not counted); **Domain-specific** = any domain other than
general; **Foundations & controls** = foundation or adjacent relationship;
**Method approaches** = methods grouped by approach.

<!-- LENSES:START -->
<details>
<summary><b>⏳ Long-term personalization</b> · 96 papers</summary>

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [Act2Intention](#p-act2intention) | hybrid | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [AdaptArena](#p-adaptarena) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [AlpsBench](#p-alpsbench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [AndroidIntent / PersonalAlign](#p-androidintent-personalalign) | hybrid | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [AntiSkillBench](#p-antiskillbench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [APM-Bench](#p-apm-bench) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🔵 Component |
| [APOLLO](#p-apollo) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🟢 Direct |
| [ASTRA-bench](#p-astra-bench) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [BEAM](#p-beam) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [BESPOKE](#p-bespoke) | hybrid | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |
| [CAPA](#p-capa) | benchmark | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2026 | 🟢 Direct |
| [CUE-Mem](#p-cue-mem) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [DolphinBench](#p-dolphinbench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🔵 Component |
| [ES-MemEval](#p-es-memeval) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [EverMemBench](#p-evermembench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [FingerTip 20K](#p-fingertip-20k) | hybrid | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [FinPerMA](#p-finperma) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [GateMem](#p-gatemem) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [GroupMemBench](#p-groupmembench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [HealthLoopQA](#p-healthloopqa) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | ⚪ Adjacent |
| [HorizonBench](#p-horizonbench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [IBA-Bench](#p-iba-bench) | hybrid | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2026 | 🟢 Direct |
| [Interaction Context Sycophancy (Jain 2025)](#p-interaction-context-sycophancy-jain-2025) | analysis | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [InvestLogicBench](#p-investlogicbench) | hybrid | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🟢 Direct |
| [LongMemEval-V2](#p-longmemeval-v2) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [LongTutor](#p-longtutor) | benchmark | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |
| [LUCid](#p-lucid) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [LUNAR](#p-lunar) | benchmark | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |
| [Me-Agent](#p-me-agent) | method | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [Mem2ActBench](#p-mem2actbench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🔵 Component |
| [MemPrivacy-Bench](#p-memprivacy-bench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [MemRerank](#p-memrerank) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🔵 Component |
| [MixUA](#p-mixua) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🔵 Component |
| [MobilePA-Bench](#p-mobilepa-bench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🔵 Component |
| [ObGynLongBench](#p-obgynlongbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🔵 Component |
| [OP-Bench](#p-op-bench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [PDEU-Bench](#p-pdeu-bench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🟢 Direct |
| [PERCU](#p-percu) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🔵 Component |
| [PerMemBench](#p-permembench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🔵 Component |
| [PerMemSafe](#p-permemsafe) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [Persona2Web](#p-persona2web) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [PersonalAgent / ALOE-Unseen](#p-personalagent-aloe-unseen) | hybrid | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [PersonalHomeBench](#p-personalhomebench) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [Personalized LLM Agents Survey (Xu 2026)](#p-personalized-llm-agents-survey-xu-2026) | survey | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [PersonaMem-v2](#p-personamem-v2) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [PerVL-Bench](#p-pervl-bench) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [Pharos](#p-pharos) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [PRAGMA](#p-pragma) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [PRISK Hidden Costs of Personalization (Wang 2026)](#p-prisk-hidden-costs-of-personalization-wang-2026) | analysis | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [PRISM-X](#p-prism-x) | hybrid | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2026 | 🟢 Direct |
| [PrivacyBench](#p-privacybench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [PS-Bench](#p-ps-bench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [RealPref](#p-realpref) | benchmark | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2026 | 🟢 Direct |
| [Setoka](#p-setoka) | benchmark | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2026 | 🟢 Direct |
| [ShiJianBench](#p-shijianbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🟢 Direct |
| [SPIEval](#p-spieval) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🔵 Component |
| [TANGLE](#p-tangle) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [User-Conditioned Temporal Interventions (Qian 2026)](#p-user-conditioned-temporal-interventions-qian-2026) | position | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [VIBE-Bench](#p-vibe-bench) | benchmark | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2026 | 🟢 Direct |
| [VibeLifeBench](#p-vibelifebench) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [VitaBench 2.0](#p-vitabench-2-0) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [π-Bench](#p-π-bench) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [A-MEM](#p-a-mem) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [AgentRecBench](#p-agentrecbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2025 | 🟢 Direct |
| [CUPID](#p-cupid) | hybrid | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2025 | 🟢 Direct |
| [HaluMem](#p-halumem) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [HiCUPID](#p-hicupid) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟢 Direct |
| [Human-to-AI Memory Survey (Wu 2025)](#p-human-to-ai-memory-survey-wu-2025) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [IFRAgent](#p-ifragent) | method | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2025 | 🟢 Direct |
| [LD-Agent](#p-ld-agent) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🔵 Component |
| [LongMemEval](#p-longmemeval) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Mem0](#p-mem0) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [MemBench](#p-membench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Memory in the Age of AI Agents (Hu 2025)](#p-memory-in-the-age-of-ai-agents-hu-2025) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Memory-R1](#p-memory-r1) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [MemoryAgentBench](#p-memoryagentbench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [MemoryOS](#p-memoryos) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🔵 Component |
| [PersonaAgent](#p-personaagent) | method | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2025 | 🟢 Direct |
| [PersonaMem](#p-personamem) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟢 Direct |
| [PEToolBench](#p-petoolbench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2025 | 🔵 Component |
| [Rethinking Agent Memory Survey (Du 2025)](#p-rethinking-agent-memory-survey-du-2025) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [RMM](#p-rmm) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🔵 Component |
| [TRACEBench](#p-tracebench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2025 | 🟢 Direct |
| [Zep](#p-zep) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Agent Memory Survey (Zhang 2024)](#p-agent-memory-survey-zhang-2024) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2024 | 🟡 Foundation |
| [LLMRank](#p-llmrank) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2024 | 🟢 Direct |
| [LoCoMo](#p-locomo) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2024 | 🟡 Foundation |
| [MemoryBank](#p-memorybank) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2024 | 🔵 Component |
| [Personal LLM Agents Survey (Li 2024)](#p-personal-llm-agents-survey-li-2024) | survey | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2024 | 🟢 Direct |
| [PRELUDE/CIPHER](#p-prelude-cipher) | method | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2024 | 🟢 Direct |
| [RecMind](#p-recmind) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2024 | 🟢 Direct |
| [User-LLM](#p-user-llm) | method | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2024 | 🔵 Component |
| [Generative Agents](#p-generative-agents) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |
| [MemGPT](#p-memgpt) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |
| [TALLRec](#p-tallrec) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2023 | 🟢 Direct |
| [Think-in-Memory](#p-think-in-memory) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |

</details>

<details>
<summary><b>🖼️ Multimodal personalization</b> · 16 papers</summary>

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [APM-Bench](#p-apm-bench) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🔵 Component |
| [CUE-Mem](#p-cue-mem) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [HealthLoopQA](#p-healthloopqa) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | ⚪ Adjacent |
| [HippoCamp](#p-hippocamp) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🔵 Component |
| [PersonalHomeBench](#p-personalhomebench) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [PerVL-Bench](#p-pervl-bench) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [PriMobiBench](#p-primobibench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | ⚪ Adjacent |
| [SocialPersona](#p-socialpersona) | hybrid | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [VPTT-Bench](#p-vptt-bench) | benchmark | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [PAL](#p-pal) | method | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2025 | 🔵 Component |
| [Personalized Generation Survey (Xu 2025)](#p-personalized-generation-survey-xu-2025) | survey | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2025 | 🟢 Direct |
| [PVIT](#p-pvit) | method | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2025 | 🟢 Direct |
| [RAP-MLLM](#p-rap-mllm) | method | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2025 | 🟢 Direct |
| [MyVLM](#p-myvlm) | method | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2024 | 🟢 Direct |
| [Personalized MLLM Survey (Wu 2024)](#p-personalized-mllm-survey-wu-2024) | survey | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2024 | 🟢 Direct |
| [Yo'LLaVA](#p-yo-llava) | method | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2024 | 🟢 Direct |

</details>

<details>
<summary><b>🏥 Domain-specific personalization</b> · 56 papers</summary>

#### productivity

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [AgentPrivArena](#p-agentprivarena) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | ⚪ Adjacent |
| [DolphinBench](#p-dolphinbench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🔵 Component |
| [HippoCamp](#p-hippocamp) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🔵 Component |
| [MCP-Persona](#p-mcp-persona) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🟢 Direct |
| [MyPCBench](#p-mypcbench) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🔵 Component |
| [PERCU](#p-percu) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🔵 Component |
| [SPIEval](#p-spieval) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | 🔵 Component |
| [π-Bench](#p-π-bench) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [Proactive Agent](#p-proactive-agent) | method | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2025 | 🟢 Direct |
| [Zep](#p-zep) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [CI Assistants](#p-ci-assistants) | method | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2024 | 🔵 Component |
| [PRELUDE/CIPHER](#p-prelude-cipher) | method | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2024 | 🟢 Direct |
| [WorkArena](#p-workarena) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2024 | ⚪ Adjacent |

#### commerce

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [AgenticShop](#p-agenticshop) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [MemRerank](#p-memrerank) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🔵 Component |
| [PACEShop](#p-paceshop) | hybrid | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🔵 Component |
| [ShopperBench](#p-shopperbench) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |
| [VitaBench 2.0](#p-vitabench-2-0) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [AgentRecBench](#p-agentrecbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2025 | 🟢 Direct |
| [PersonalWAB](#p-personalwab) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2025 | 🟢 Direct |
| [GPG](#p-gpg) | method | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2024 | 🔵 Component |
| [RecMind](#p-recmind) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2024 | 🟢 Direct |
| [User-LLM](#p-user-llm) | method | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2024 | 🔵 Component |
| [InteRecAgent](#p-interecagent) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2023 | 🟢 Direct |
| [LLM for Recommendation Survey (Wu 2023)](#p-llm-for-recommendation-survey-wu-2023) | survey | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2023 | 🟢 Direct |

#### social

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [CIDER](#p-cider) | dataset | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [CompanionBench](#p-companionbench) | benchmark | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |
| [Personalization and Sycophancy (Kelley 2026)](#p-personalization-and-sycophancy-kelley-2026) | analysis | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [SocialPersona](#p-socialpersona) | hybrid | [🖼️ Multimodal Personalization](#multimodal-personalization) | 2026 | 🟢 Direct |
| [LLM Human Simulations Unreliable (Wang 2025)](#p-llm-human-simulations-unreliable-wang-2025) | position | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2025 | ⚪ Adjacent |
| [PersonaConvBench](#p-personaconvbench) | benchmark | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2025 | 🟢 Direct |
| [Generative Agents](#p-generative-agents) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |

#### entertainment

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [InMind](#p-inmind) | benchmark | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2025 | 🟢 Direct |
| [RecBench+](#p-recbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2025 | 🟢 Direct |
| [LLMRank](#p-llmrank) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2024 | 🟢 Direct |
| [User-LLM](#p-user-llm) | method | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2024 | 🔵 Component |
| [InteRecAgent](#p-interecagent) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2023 | 🟢 Direct |
| [TALLRec](#p-tallrec) | method | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2023 | 🟢 Direct |

#### health

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [EmoHarbor](#p-emoharbor) | benchmark | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |
| [ES-MemEval](#p-es-memeval) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [HealthLoopQA](#p-healthloopqa) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | ⚪ Adjacent |
| [ObGynLongBench](#p-obgynlongbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🔵 Component |

#### travel

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [VitaBench 2.0](#p-vitabench-2-0) | benchmark | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2026 | 🟢 Direct |
| [CEP](#p-cep) | method | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2024 | 🟢 Direct |
| [TravelPlanner](#p-travelplanner) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2024 | ⚪ Adjacent |
| [TravelPlanner+](#p-travelplanner-2) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2024 | 🟢 Direct |

#### finance

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [FinPerMA](#p-finperma) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟢 Direct |
| [InvestLogicBench](#p-investlogicbench) | hybrid | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🟢 Direct |
| [ShiJianBench](#p-shijianbench) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🟢 Direct |

#### code

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [CAPA](#p-capa) | benchmark | [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 2026 | 🟢 Direct |
| [PPP](#p-ppp) | method | [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 2025 | 🟢 Direct |

#### customer-service

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [tau2-bench](#p-tau2-bench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | ⚪ Adjacent |
| [tau-bench](#p-tau-bench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2025 | ⚪ Adjacent |

#### cybersecurity

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [Personalized Cybersecurity Assistant Study (Duesterwald 2026)](#p-personalized-cybersecurity-assistant-study-duesterwald-2026) | analysis | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |
| [Personalized Spear-Phishing Pretexts (Francia 2026)](#p-personalized-spear-phishing-pretexts-francia-2026) | analysis | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |

#### education

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [ChildEval](#p-childeval) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | 🟢 Direct |
| [LongTutor](#p-longtutor) | benchmark | [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 2026 | 🟢 Direct |

#### science

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [Personalized DR Needs Real Users (Balepur 2026)](#p-personalized-dr-needs-real-users-balepur-2026) | position | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | 🟢 Direct |

#### smart-home

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [PersonalHomeBench](#p-personalhomebench) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2026 | 🟢 Direct |

</details>

<details>
<summary><b>🧱 Foundations & controls</b> · 36 papers</summary>

| Paper | Kind | Category | Year | Relationship |
|---|---|---|---:|---|
| [AgentPrivArena](#p-agentprivarena) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | ⚪ Adjacent |
| [BEAM](#p-beam) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [EverMemBench](#p-evermembench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [GroupMemBench](#p-groupmembench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [HealthLoopQA](#p-healthloopqa) | benchmark | [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 2026 | ⚪ Adjacent |
| [LongMemEval-V2](#p-longmemeval-v2) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [PriMobiBench](#p-primobibench) | benchmark | [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 2026 | ⚪ Adjacent |
| [RECON](#p-recon) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2026 | 🟡 Foundation |
| [tau2-bench](#p-tau2-bench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2026 | ⚪ Adjacent |
| [A-MEM](#p-a-mem) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [AndroidWorld](#p-androidworld) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2025 | ⚪ Adjacent |
| [Auto-SLURP](#p-auto-slurp) | hybrid | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2025 | ⚪ Adjacent |
| [BrowserGym](#p-browsergym) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2025 | ⚪ Adjacent |
| [HaluMem](#p-halumem) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Human-to-AI Memory Survey (Wu 2025)](#p-human-to-ai-memory-survey-wu-2025) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [LLM Human Simulations Unreliable (Wang 2025)](#p-llm-human-simulations-unreliable-wang-2025) | position | [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 2025 | ⚪ Adjacent |
| [LongMemEval](#p-longmemeval) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Mem0](#p-mem0) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [MemBench](#p-membench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Memory in the Age of AI Agents (Hu 2025)](#p-memory-in-the-age-of-ai-agents-hu-2025) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Memory-R1](#p-memory-r1) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [MemoryAgentBench](#p-memoryagentbench) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Rethinking Agent Memory Survey (Du 2025)](#p-rethinking-agent-memory-survey-du-2025) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [SPA-Bench](#p-spa-bench) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2025 | ⚪ Adjacent |
| [tau-bench](#p-tau-bench) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2025 | ⚪ Adjacent |
| [Zep](#p-zep) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2025 | 🟡 Foundation |
| [Agent Memory Survey (Zhang 2024)](#p-agent-memory-survey-zhang-2024) | survey | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2024 | 🟡 Foundation |
| [AssistantBench](#p-assistantbench) | benchmark | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2024 | ⚪ Adjacent |
| [LoCoMo](#p-locomo) | benchmark | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2024 | 🟡 Foundation |
| [OSWorld](#p-osworld) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2024 | ⚪ Adjacent |
| [TravelPlanner](#p-travelplanner) | benchmark | [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 2024 | ⚪ Adjacent |
| [WebArena](#p-webarena) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2024 | ⚪ Adjacent |
| [WorkArena](#p-workarena) | substrate | [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 2024 | ⚪ Adjacent |
| [Generative Agents](#p-generative-agents) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |
| [MemGPT](#p-memgpt) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |
| [Think-in-Memory](#p-think-in-memory) | method | [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 2023 | 🟡 Foundation |

</details>

<details>
<summary><b>🧰 Method approaches</b> · 54 papers</summary>

- **retrieval** — [A-MEM](#p-a-mem), [IFRAgent](#p-ifragent), [LD-Agent](#p-ld-agent), [Mem0](#p-mem0), [MemoryOS](#p-memoryos), [RAP-MLLM](#p-rap-mllm), [RMM](#p-rmm), [Zep](#p-zep), [HYDRA](#p-hydra), [MemoryBank](#p-memorybank), [OPPU](#p-oppu), [PRELUDE/CIPHER](#p-prelude-cipher), [RecMind](#p-recmind), [ROPG](#p-ropg), [Generative Agents](#p-generative-agents), [MemGPT](#p-memgpt), [Summary-Augmented Personalization](#p-summary-augmented-personalization), [Think-in-Memory](#p-think-in-memory)
- **memory-architecture** — [Me-Agent](#p-me-agent), [MemRerank](#p-memrerank), [MixUA](#p-mixua), [A-MEM](#p-a-mem), [LD-Agent](#p-ld-agent), [Mem0](#p-mem0), [Memory-R1](#p-memory-r1), [MemoryOS](#p-memoryos), [PersonaAgent](#p-personaagent), [RMM](#p-rmm), [Zep](#p-zep), [MemoryBank](#p-memorybank), [Generative Agents](#p-generative-agents), [InteRecAgent](#p-interecagent), [MemGPT](#p-memgpt), [Think-in-Memory](#p-think-in-memory)
- **fine-tuning** — [IFRAgent](#p-ifragent), [LD-Agent](#p-ld-agent), [Proactive Agent](#p-proactive-agent), [PVIT](#p-pvit), [RAP-MLLM](#p-rap-mllm), [REST-PG](#p-rest-pg), [USP](#p-usp), [CEP](#p-cep), [Janus](#p-janus), [Modular Pluralism](#p-modular-pluralism), [MyVLM](#p-myvlm), [User-LLM](#p-user-llm), [TALLRec](#p-tallrec)
- **prompting** — [Me-Agent](#p-me-agent), [Fermi](#p-fermi), [GATE](#p-gate), [PersonaAgent](#p-personaagent), [AirGapAgent](#p-airgapagent), [CI Assistants](#p-ci-assistants), [GPG](#p-gpg), [Janus](#p-janus), [LLMRank](#p-llmrank), [Personalized Prompt Rewriting](#p-personalized-prompt-rewriting), [PRELUDE/CIPHER](#p-prelude-cipher), [Summary-Augmented Personalization](#p-summary-augmented-personalization)
- **reinforcement-learning** — [G-STEER](#p-g-steer), [MemRerank](#p-memrerank), [Memory-R1](#p-memory-r1), [PPP](#p-ppp), [REST-PG](#p-rest-pg), [RMM](#p-rmm), [USP](#p-usp), [Personalized Prompt Rewriting](#p-personalized-prompt-rewriting), [ROPG](#p-ropg)
- **user-embedding** — [PAL](#p-pal), [PPlug](#p-pplug), [MyVLM](#p-myvlm), [P-RLHF](#p-p-rlhf), [User-LLM](#p-user-llm), [VPL](#p-vpl), [Yo'LLaVA](#p-yo-llava)
- **in-context-learning** — [Fermi](#p-fermi), [GATE](#p-gate), [PVIT](#p-pvit), [GPG](#p-gpg), [LLMRank](#p-llmrank), [PRELUDE/CIPHER](#p-prelude-cipher)
- **peft** — [HYDRA](#p-hydra), [OPPU](#p-oppu), [PER-PCS](#p-per-pcs), [Yo'LLaVA](#p-yo-llava), [Personalized Soups](#p-personalized-soups), [TALLRec](#p-tallrec)
- **planning** — [PersonaAgent](#p-personaagent), [CEP](#p-cep), [RecMind](#p-recmind), [Generative Agents](#p-generative-agents), [InteRecAgent](#p-interecagent)
- **reward-modeling** — [LoRe](#p-lore), [PAD](#p-pad), [PAL](#p-pal), [Proactive Agent](#p-proactive-agent), [VPL](#p-vpl)
- **data-synthesis** — [Proactive Agent](#p-proactive-agent), [PVIT](#p-pvit), [Janus](#p-janus)
- **knowledge-graph** — [G-STEER](#p-g-steer), [Mem0](#p-mem0), [Zep](#p-zep)
- **rlhf** — [P-RLHF](#p-p-rlhf), [VPL](#p-vpl), [Personalized Soups](#p-personalized-soups)
- **decoding-time** — [CoS](#p-cos), [PAD](#p-pad)
- **dpo** — [TIPO](#p-tipo), [P-RLHF](#p-p-rlhf)
- **multi-agent** — [CEP](#p-cep), [Modular Pluralism](#p-modular-pluralism)
- **steering** — [CoS](#p-cos), [CI Assistants](#p-ci-assistants)
- **user-simulation** — [PPP](#p-ppp), [USP](#p-usp)
- **routing** — [AirGapAgent](#p-airgapagent)

</details>
<!-- LENSES:END -->

## 📚 Paper catalog

Every paper appears once, under its primary category. Evaluation resources are
split by relationship: direct and component resources under **Benchmarks &
datasets**, foundation and adjacent resources under **Foundations & controls**.
Methods and surveys, position papers, and analyses have their own sub-tables.
Tags provide cross-cutting search across surfaces and capabilities.

<!-- CATALOG:START -->
### Category index

| Category | Benchmarks & datasets | Methods | Surveys & analyses | Total |
|---|---:|---:|---:|---:|
| [🎯 Preference Discovery & Personalized Alignment](#preference-elicitation-and-alignment) | 18 | 10 | 4 | 32 |
| [👤 User Modeling, Profiles & Simulation](#user-modeling-and-simulation) | 5 | 3 | 4 | 12 |
| [🧠 Long-Term Memory & Lifelong Personalization](#long-term-memory-and-lifelong-personalization) | 25 | 12 | 4 | 41 |
| [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 13 | 10 | 6 | 29 |
| [🛠️ Personalized Tool Use & Planning](#personalized-tool-use-and-planning) | 17 | 2 | 0 | 19 |
| [🖥️ Web, GUI & Embodied Agents](#personalized-web-gui-and-embodied-agents) | 17 | 3 | 1 | 21 |
| [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 9 | 2 | 2 | 13 |
| [🖼️ Multimodal Personalization](#multimodal-personalization) | 5 | 4 | 1 | 10 |
| [🔎 Recommendation, Search & Decision Support](#recommendation-search-and-decision-support) | 8 | 6 | 4 | 18 |
| [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 18 | 2 | 6 | 26 |
| **Total** | **135** | **54** | **32** | **221** |

<sub>The Benchmarks & datasets column counts all evaluation resources, including foundations and controls.</sub>

<sub>Status: ✅ peer-reviewed · 🧪 preprint · 🚧 submission/under review · ⚠️ withdrawn · ℹ️ other/published · Facets: horizon · modality · domain</sub>

<a id="preference-elicitation-and-alignment"></a>
### 🎯 Preference Discovery & Personalized Alignment <sub>(32)</sub>

Eliciting, inferring, resolving, and following user preferences; personalized and pluralistic alignment and personalized reward models.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-apm"></a>[**APM**](https://arxiv.org/abs/2605.21063)<br><sub>multi-turn · text</sub><br><sub>counterfactual · style-personalization · stereotype-control · adaptation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Hidden randomized mappings from user attributes to style preferences<br><sub>Attribute-to-style rules resampled for every run</sub> | Adaptation accuracy<br><sub>⚠ Counterfactual randomization blocks stereotype shortcuts but is less naturalistic than observed-user data.</sub> |
| <a id="p-capa"></a>[**CAPA**](https://arxiv.org/abs/2607.26611)<br><sub>multi-session · text · code</sub><br><sub>coding-assistants · ambiguity · clarification · history-reuse</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | A user's previously resolved coding sessions with recurring ambiguity patterns<br><sub>600 coding sessions in 60 user–ambiguity cells (300 held-out evaluation sessions)</sub> | Executable success, first-turn success, and turns to completion<br><sub>⚠ Users are synthetic ambiguity profiles built from six injected mechanisms rather than real developers.</sub> |
| <a id="p-convodrift"></a>[**ConvoDrift**](https://arxiv.org/abs/2610.02873)<br><sub>multi-turn · text</sub><br><sub>style-drift · tone · pairwise-preferences · pluralistic-alignment · dialogue</sub> | **2026**<br><sub>✅ peer-reviewed (ROCLING 2026)</sub> | 🟢 **Direct**<br><sub>dataset</sub> | Five style personas and within-conversation tone drift<br><sub>15,727 six-turn conversations plus a persona-conditioned pairwise preference set</sub> | Human Likert ratings (Krippendorff's alpha), LLM-as-judge, and lexical and semantic similarity<br><sub>⚠ Validates the dataset rather than reporting a model leaderboard, and its style personas are synthetic.</sub> |
| <a id="p-iba-bench"></a>[**IBA-Bench**](https://arxiv.org/abs/2608.02171)<br><sub>lifelong · text</sub><br><sub>implicit-preferences · knowledge-to-action · preference-drift · agents</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Noisy longitudinal interaction histories with implicit cues and trait–state conflicts<br><sub>400 seed personas, 66 scenarios across 9 domains, and 6,962 task instances</sub> | LLM-judged behavioral-checkpoint satisfaction and API-parameter matching<br><sub>⚠ Most scenarios are free-text generation (50 of 66), and scoring relies on LLM judges; benchmark and IBA-Agent are coupled.</sub> |
| <a id="p-personalized-benchmarking"></a>[**Personalized Benchmarking**](https://aclanthology.org/2026.findings-acl.31/)<br><sub>single-turn · text</sub><br><sub>model-ranking · chatbot-arena · real-users · preference-modeling</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>protocol</sub> | Real per-user model-preference votes<br><sub>115 active Chatbot Arena users</sub> | Personalized Elo and Bradley–Terry rankings<br><sub>⚠ Measures divergence between aggregate and individual model rankings rather than generation behavior directly.</sub> |
| <a id="p-personalized-rewardbench"></a>[**Personalized RewardBench**](https://arxiv.org/abs/2604.07343)<br><sub>single-turn · text</sub><br><sub>reward-modeling · pairwise-preference · ranking · lamp-qa</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Per-user chosen and rejected response pairs<br><sub>2,830 pairs derived from LaMP-QA</sub> | Pairwise accuracy, NDCG, RBO, and rank correlation<br><sub>⚠ Diagnoses personalized reward models rather than end-to-end personalized assistants.</sub> |
| <a id="p-prefdisco"></a>[**PrefDisco**](https://openreview.net/forum?id=O1hfVE0UxG)<br><sub>multi-turn · text</sub><br><sub>cold-start · preference-discovery · interactive · reasoning</sub> | **2026**<br><sub>✅ peer-reviewed (ICLR 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Interactive cold-start discovery of sparse hidden preferences<br><sub>10 reasoning tasks converted into persona interactions</sub> | Discovery, correctness, PrefAlign, and efficiency<br><sub>⚠ Jointly scores task correctness and preference discovery using simulated persona interactions.</sub> |
| <a id="p-prefix"></a>[**PrefIx**](https://aclanthology.org/2026.findings-acl.1506/)<br><sub>multi-turn · text</sub><br><sub>clarification · user-experience · interaction-as-tool · preferences</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>protocol</sub> | 31 preference settings across 14 attributes<br><sub>Seven user-experience dimensions</sub> | Task accuracy, user experience, and judge reliability<br><sub>⚠ Jointly evaluates clarification and personalized UX, but not long-horizon memory.</sub> |
| <a id="p-realpref"></a>[**RealPref**](https://arxiv.org/abs/2603.04191)<br><sub>multi-session · text</sub><br><sub>implicit-preferences · long-context · generalization · open-ended</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Preferences expressed at four levels from explicit to highly implicit<br><sub>100 profiles, 1,300 preferences, and contexts up to 247K tokens</sub> | Multiple-choice and true/false accuracy plus a three-axis open-ended rubric<br><sub>⚠ Tests expression difficulty and generalization, but users are synthetic.</sub> |
| <a id="p-s2pref"></a>[**S2Pref**](https://aclanthology.org/2026.findings-acl.1033/)<br><sub>single-turn · text</sub><br><sub>situational-preferences · preference-conflict · clarification · efficiency</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Conflicts between stable and situational preferences<br><sub>10K entries across 3 tasks</sub> | Context alignment, conflict clarification, and inference efficiency<br><sub>⚠ Separates stable from situational preferences but does not cover tool execution.</sub> |
| <a id="p-vibe-bench"></a>[**VIBE-Bench**](https://arxiv.org/abs/2609.00921)<br><sub>multi-session · text</sub><br><sub>preference-reasoning · personality · profile-preference-misalignment · emotion-regulation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Multi-session dialogue histories whose profile cues map to preferences only through psychology-grounded concepts<br><sub>3,504 personas and 12,239 dialogues over 2 tasks, with a manually verified gold test set</sub> | Strategy accuracy and F1, BLEU-4, ROUGE-L, METEOR, BERTScore; classification accuracy, F1, and MCC<br><sub>⚠ Cross-concept mappings are author-defined psychological rules, so gold preferences are constructed rather than user-reported.</sub> |
| <a id="p-aloe"></a>[**ALOE**](https://aclanthology.org/2025.coling-main.511/)<br><sub>multi-turn · text</sub><br><sub>preference-elicitation · interactive · hidden-preferences</sub> | **2025**<br><sub>✅ peer-reviewed (COLING 2025)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Hidden preferences elicited through conversation<br><sub>3,310 personas, more than 3K multi-turn dialogues, and roughly 100 evaluation cases</sub> | Alignment Level 1–5 and Improvement Rate<br><sub>⚠ Tests interactive elicitation, but the evaluation set is small and simulator-judge loops may compound bias.</sub> |
| <a id="p-cupid"></a>[**CUPID**](https://openreview.net/forum?id=JMxRn7orEk)<br><sub>multi-session · text</sub><br><sub>preference-inference · dialogue · response-alignment · situational-preferences</sub> | **2025**<br><sub>✅ peer-reviewed (COLM 2025)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Context-relevant preferences inferred from prior interactions<br><sub>252 personas, 756 reviewed instances, and more than 6K dialogues</sub> | Preference precision, recall, and F1; response-alignment score<br><sub>⚠ Combines inference and generation, but both generation and evaluation depend on LLMs.</sub> |
| <a id="p-persona"></a>[**PERSONA**](https://aclanthology.org/2025.coling-main.752/)<br><sub>single-turn · text</sub><br><sub>pluralistic-alignment · big-five · synthetic-personas · preference-data</sub> | **2025**<br><sub>✅ peer-reviewed (COLING 2025)</sub> | 🟢 **Direct**<br><sub>dataset</sub> | Synthetic PUMS and Big Five personas with pluralistic feedback<br><sub>1,586 personas, 3,868 prompts, and approximately 317K preference pairs</sub> | Preference match, accuracy, and inter-annotator kappa<br><sub>⚠ Supports pluralistic alignment but is US-centered, synthetic, and GPT-dependent.</sub> |
| <a id="p-personafeedback"></a>[**PersonaFeedback**](https://arxiv.org/abs/2506.12915)<br><sub>single-turn · text</sub><br><sub>pairwise-preference · persona · human-annotations · response-selection</sub> | **2025**<br><sub>🚧 preprint / ICLR submission</sub> | 🔵 **Component**<br><sub>dataset</sub> | Explicit personas used to choose a better response<br><sub>8,298 human-annotated response pairs at easy, medium, and hard difficulty</sub> | Pairwise accuracy<br><sub>⚠ Cleanly isolates persona application but excludes persona inference.</sub> |
| <a id="p-personalllm"></a>[**PersonalLLM**](https://openreview.net/forum?id=2R7498e2Tx)<br><sub>single-turn · text</sub><br><sub>reward-modeling · simulated-users · sparse-feedback · alignment</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Per-user reward distributions and sparse feedback<br><sub>10,402 prompts with 8 responses each, 10 reward models, and 1,000 simulated users</sub> | Personalized reward and win rate<br><sub>⚠ Users are synthetic mixtures of pretrained reward models rather than observed people.</sub> |
| <a id="p-prefeval"></a>[**PrefEval**](https://openreview.net/forum?id=QWunLKbBGF)<br><sub>multi-turn · text</sub><br><sub>preference-following · implicit-preferences · long-context · dialogue</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025 Oral)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Explicit and implicit preferences embedded in long conversations<br><sub>1,000 unique preference-query pairs in 3 expression forms, 20 topics, and contexts up to 100K tokens</sub> | Preference-following accuracy<br><sub>⚠ A representative preference-memory benchmark, but it relies heavily on synthetic distractors.</sub> |
| <a id="p-prism-alignment"></a>[**PRISM Alignment**](https://proceedings.neurips.cc/paper_files/paper/2024/hash/be2e1b68b44f2419e19f6c35a1b8cf35-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>multi-turn · text</sub><br><sub>pluralistic-alignment · real-users · human-feedback · demographics</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024 Datasets and Benchmarks)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real demographics, values, and conversational feedback<br><sub>1,500 participants from 75 birth countries, 21 LLMs, and 8,011 conversations</sub> | Individual- and group-level human rating analyses<br><sub>⚠ Best treated as real-user alignment data rather than a single scalar leaderboard.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-gate"></a>[**GATE**](https://openreview.net/forum?id=LvDwwAgMEW)<br><i>Eliciting Human Preferences with Language Models</i><br><sub>multi-turn · text</sub><br><sub>preference-elicitation · clarifying-questions · active-learning</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | prompting · in-context-learning | — | Introduces Generative Active Task Elicitation, where LMs ask open-ended questions or generate edge cases to elicit user preferences more efficiently than user-written prompts or examples.<br><sub>⚠ Studied in three narrow domains with modest participant numbers.</sub> |
| <a id="p-lore"></a>[**LoRe**](https://arxiv.org/abs/2504.14439)<br><i>LoRe: Personalizing LLMs via Low-Rank Reward Modeling</i><br><sub>single-turn · text</sub><br><sub>personalized-reward-model · low-rank · few-shot-adaptation</sub> | **2025**<br><sub>🧪 preprint</sub> | reward-modeling | — | Represents each user's reward as a weighted combination of shared low-rank basis reward functions, enabling few-shot adaptation to unseen users.<br><sub>⚠ Assumes user preferences lie in a low-dimensional shared subspace.</sub> |
| <a id="p-pad"></a>[**PAD**](https://arxiv.org/abs/2410.04070)<br><i>PAD: Personalized Alignment of LLMs at Decoding-Time</i><br><sub>single-turn · text</sub><br><sub>personalized-alignment · reward-guided-decoding · training-free</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | decoding-time · reward-modeling | — | Learns a personalized token-level reward model that guides decoding so a frozen base model follows user-specified preferences without per-user training.<br><sub>⚠ Reward-guided decoding adds inference cost, and preferences are expressed as predefined textual descriptions.</sub> |
| <a id="p-pal"></a>[**PAL**](https://openreview.net/forum?id=wVg2kVQOzq)<br><i>PAL: Pluralistic Alignment Framework for Learning from Heterogeneous Preferences</i><br><sub>single-turn · text+image</sub><br><sub>pluralistic-alignment · personalized-reward-model · few-shot-adaptation</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | reward-modeling · user-embedding | — | Models heterogeneous preferences with an ideal-point latent space and mixture modeling to give sample-efficient personalized reward models that adapt few-shot to new users.<br><sub>⚠ Reward-model accuracy is the main target; downstream personalized generation is not evaluated end to end.</sub> |
| <a id="p-janus"></a>[**Janus**](https://arxiv.org/abs/2405.17977)<br><i>Aligning to Thousands of Preferences via System Message Generalization</i><br><sub>single-turn · text</sub><br><sub>system-message · pluralistic-alignment · preference-following</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024)</sub> | fine-tuning · data-synthesis · prompting | — | Trains Janus on a large synthetic set of diverse system messages expressing user values so the model generalizes to unseen individualized preferences stated in the system prompt.<br><sub>⚠ Users must articulate their preferences explicitly in a system message.</sub> |
| <a id="p-modular-pluralism"></a>[**Modular Pluralism**](https://arxiv.org/abs/2406.15951)<br><i>Modular Pluralism: Pluralistic Alignment via Multi-LLM Collaboration</i><br><sub>single-turn · text</sub><br><sub>pluralistic-alignment · community-lms · multi-llm</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP 2024)</sub> | multi-agent · fine-tuning | — | Plugs a pool of smaller community-specialized LMs into a black-box base LLM to support Overton, steerable, and distributional pluralism.<br><sub>⚠ Personalizes at the community level, not the individual user level.</sub> |
| <a id="p-p-rlhf"></a>[**P-RLHF**](https://arxiv.org/abs/2402.05133)<br><i>Personalized Language Modeling from Personalized Human Feedback</i><br><sub>single-turn · text</sub><br><sub>personalized-rlhf · user-model · implicit-preferences</sub> | **2024**<br><sub>🧪 preprint</sub> | rlhf · dpo · user-embedding | — | Jointly learns a lightweight user model and a personalized LLM from human feedback, handling both explicit textual and implicit feedback-encoded preferences.<br><sub>⚠ Needs per-user feedback data during training, which limits cold-start users.</sub> |
| <a id="p-prelude-cipher"></a>[**PRELUDE/CIPHER**](https://proceedings.neurips.cc/paper_files/paper/2024/file/f75744612447126da06767daecce1a84-Paper-Conference.pdf)<br><i>Aligning LLM Agents by Learning Latent Preference from User Edits</i><br><sub>multi-session · text · productivity</sub><br><sub>user-edits · latent-preference · writing-assistant</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024)</sub> | prompting · retrieval · in-context-learning | — | Formulates learning from user edits (PRELUDE) and proposes CIPHER, which infers and retrieves textual preference descriptions from past edits to prompt future generations.<br><sub>⚠ Experiments use simulated users with GPT-4 standing in for human editors.</sub> |
| <a id="p-vpl"></a>[**VPL**](https://proceedings.neurips.cc/paper_files/paper/2024/file/5e1c255653eb98cef13f45b2d337c882-Paper-Conference.pdf)<br><i>Personalizing Reinforcement Learning from Human Feedback with Variational Preference Learning</i><br><sub>single-turn · text</sub><br><sub>pluralistic-alignment · latent-preference · personalized-reward-model</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024)</sub> | reward-modeling · rlhf · user-embedding | — | Infers a user-specific latent from a few preference labels with a variational encoder and conditions reward models and policies on it for pluralistic RLHF.<br><sub>⚠ User diversity in LLM experiments is synthetic, built from a small number of preference types.</sub> |
| <a id="p-personalized-soups"></a>[**Personalized Soups**](https://arxiv.org/abs/2310.11564)<br><i>Personalized Soups: Personalized Large Language Model Alignment via Post-hoc Parameter Merging</i><br><sub>single-turn · text</sub><br><sub>rlphf · parameter-merging · multi-objective-alignment</sub> | **2023**<br><sub>🧪 preprint</sub> | rlhf · peft | — | Frames personalized alignment as multi-objective RLHF over declared preference dimensions, training one policy per dimension and merging parameters post hoc for each user's combination.<br><sub>⚠ Preferences are limited to a few predefined, explicitly declared dimensions.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-personalized-over-aggregated-preferences-garbacea-2026"></a>[**Personalized Over Aggregated Preferences (Garbacea 2026)**](https://arxiv.org/abs/2606.07629)<br><i>Large Language Models Should Learn Personalized Rather Than Aggregated Human Preferences</i><br><sub>single-turn · text</sub><br><sub>personalized-alignment · preference-aggregation · rlhf</sub> | **2026**<br><sub>✅ peer-reviewed (ICML 2026)</sub> | **position**<br><sub>🟢 Direct</sub> | Argues that aggregated preference learning masks preference diversity and context dependence, surveys personalization approaches, and rebuts counterarguments on scalability, shared standards, and manipulation.<br><sub>⚠ Argumentative position; it does not provide new empirical evidence that personalized learning outperforms aggregated alignment at scale.</sub> |
| <a id="p-personalized-alignment-survey-guan-2025"></a>[**Personalized Alignment Survey (Guan 2025)**](https://arxiv.org/abs/2503.17003)<br><i>A Survey on Personalized Alignment -- The Missing Piece for Large Language Models in Real-World Applications</i><br><sub>single-turn · text</sub><br><sub>personalized-alignment · preference-memory · feedback-learning</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Proposes a unified framework for personalized alignment (preference memory management, personalized generation, and feedback-based alignment) and reviews techniques, risks, and evaluation.<br><sub>⚠ Short survey (11 pages) with literature only through ICLR 2025.</sub> |
| <a id="p-pluralistic-alignment-survey-xie-2025"></a>[**Pluralistic Alignment Survey (Xie 2025)**](https://arxiv.org/abs/2504.07070)<br><i>A Survey on Personalized and Pluralistic Preference Alignment in Large Language Models</i><br><sub>single-turn · text</sub><br><sub>personalized-alignment · pluralistic-alignment · reward-models</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Surveys personalized and pluralistic preference alignment with a taxonomy of training-time, inference-time, and user-modeling methods, and reviews evaluation practice.<br><sub>⚠ Notes the field lacks agreed benchmarks, so its evaluation section can only catalog heterogeneous setups.</sub> |
| <a id="p-pluralistic-alignment-roadmap-sorensen-2024"></a>[**Pluralistic Alignment Roadmap (Sorensen 2024)**](https://proceedings.mlr.press/v235/sorensen24a.html)<br><i>Position: A Roadmap to Pluralistic Alignment</i><br><sub>single-turn · text</sub><br><sub>pluralistic-alignment · steerability · value-diversity</sub> | **2024**<br><sub>✅ peer-reviewed (ICML 2024)</sub> | **position**<br><sub>🔵 Component</sub> | Defines Overton, steerable, and distributional pluralism for LLMs and three classes of pluralistic benchmarks (multi-objective, trade-off steerable, jury-pluralistic).<br><sub>⚠ Targets population-level value pluralism and steerability rather than learning an individual user's preferences over time.</sub> |

<a id="user-modeling-and-simulation"></a>
### 👤 User Modeling, Profiles & Simulation <sub>(12)</sub>

Profile inference, user embeddings, demographic and psychological traits, and LLM user simulators and their fidelity.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-copa"></a>[**CoPA**](https://aclanthology.org/2026.findings-acl.737/)<br><sub>single-turn · text</sub><br><sub>cognitive-personalization · stackexchange · interpretable-factors · user-history</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Cognitive-personalization factors inferred from StackExchange history<br><sub>1,985 users with their 50 most recent interactions</sub> | Six cognitive factors scored from 0 to 2<br><sub>⚠ Offers interpretable factors, but profiles, rubrics, and judgments are LLM-derived.</sub> |
| <a id="p-eyt-bench"></a>[**EYT-Bench**](https://arxiv.org/abs/2607.10428)<br><sub>multi-turn · text</sub><br><sub>online-adaptation · traits · intent · emotion</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Traits, intents, and emotions that emerge during dialogue<br><sub>Emergent user-trait trajectories</sub> | Trait, intent, and emotion adaptation<br><sub>⚠ Focuses on online adaptation but is a very recent resource with limited maturity evidence.</sub> |
| <a id="p-prism-x"></a>[**PRISM-X**](https://arxiv.org/abs/2605.13307)<br><sub>multi-session · text</sub><br><sub>real-users · simulator-gap · human-evaluation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real users re-recruited two years after their original conversations<br><sub>530 participants from 52 countries in a within-subject design</sub> | Ordinal and cardinal human preference plus behavioral analyses<br><sub>⚠ Directly tests real-user versus simulator gaps but depends on longitudinal participant retention.</sub> |
| <a id="p-setoka"></a>[**Setoka**](https://arxiv.org/abs/2607.27056)<br><sub>multi-session · text</sub><br><sub>user-understanding · personality · heterogeneous-data · memory-systems</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Two months of heterogeneous personal records (messages, notes, calendars, contacts, social graphs)<br><sub>10 synthetic users, ~1,600 records each across 23 schemas, and ~1,426 queries per user</sub> | Per-level LLM-judge scores for semantic, episodic, and behavior-pattern queries; personality-trait score<br><sub>⚠ Only 10 synthetic users, generated from psychometric priors rather than real data.</sub> |
| <a id="p-inmind"></a>[**InMind**](https://aclanthology.org/2025.emnlp-main.254/)<br><sub>multi-turn · text · entertainment</sub><br><sub>reasoning-style · social-deduction · dynamic-adaptation · avalon</sub> | **2025**<br><sub>✅ peer-reviewed (EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Individual reasoning styles in social-deduction interactions<br><sub>Four tasks in Avalon observer and participant settings</sub> | Static alignment and dynamic adaptation<br><sub>⚠ A specialized test of personalized reasoning style rather than broad assistant behavior.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-usp"></a>[**USP**](https://arxiv.org/abs/2502.18968)<br><i>Know You First and Be You Better: Modeling Human-Like User Simulators via Implicit Profiles</i><br><sub>multi-turn · text</sub><br><sub>user-simulator · implicit-profile · dialogue-evaluation</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | user-simulation · fine-tuning · reinforcement-learning | — | Builds a user simulator that extracts implicit profiles from human-machine conversations and is trained with conditional SFT and cycle-consistency RL to mimic diverse users.<br><sub>⚠ Simulated users are judged on similarity to logged conversations, which may not transfer to downstream personalization quality.</sub> |
| <a id="p-gpg"></a>[**GPG**](https://aclanthology.org/2024.findings-emnlp.231/)<br><i>Guided Profile Generation Improves Personalization with LLMs</i><br><sub>single-turn · text · commerce</sub><br><sub>profile-generation · natural-language-profile · personal-context</sub> | **2024**<br><sub>✅ peer-reviewed (Findings of EMNLP 2024)</sub> | prompting · in-context-learning | — | Has an LLM generate a concise natural-language user profile from sparse personal context under guiding questions before the downstream personalized prediction or generation.<br><sub>⚠ Profile quality depends on the prompting LLM and is not checked against user ground truth.</sub> |
| <a id="p-user-llm"></a>[**User-LLM**](https://arxiv.org/abs/2402.13598)<br><i>User-LLM: Efficient LLM Contextualization with User Embeddings</i><br><sub>multi-session · text · commerce, entertainment</sub><br><sub>user-encoder · user-timeline · cross-attention</sub> | **2024**<br><sub>🧪 preprint</sub> | user-embedding · fine-tuning | MovieLens · Amazon Review · Google Local Review | Pretrains a self-supervised user encoder over interaction timelines and injects the resulting user embeddings into an LLM through cross-attention or soft prompts.<br><sub>⚠ Evaluated on recommendation-style datasets (MovieLens, Amazon reviews, Google Local) rather than open-ended assistant use.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-conversational-user-simulation-survey-ni-2026"></a>[**Conversational User Simulation Survey (Ni 2026)**](https://arxiv.org/abs/2604.24977)<br><i>A Survey on LLM-based Conversational User Simulation</i><br><sub>multi-turn · text</sub><br><sub>user-simulation · persona-consistency · taxonomy</sub> | **2026**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🔵 Component</sub> | Surveys LLM-based conversational user simulation with a taxonomy over user granularity and simulation objectives, and analyzes core techniques and evaluation methodologies.<br><sub>⚠ Simulator-centric; validity of simulators as stand-ins for specific real users is discussed but not measured.</sub> |
| <a id="p-llm-human-simulations-unreliable-wang-2025"></a>[**LLM Human Simulations Unreliable (Wang 2025)**](https://arxiv.org/abs/2501.08579)<br><i>LLM-based Human Simulations Have Not Yet Been Reliable</i><br><sub>multi-turn · text · social</sub><br><sub>human-simulation · reliability · social-science</sub> | **2025**<br><sub>🧪 preprint</sub> | **position**<br><sub>⚪ Adjacent</sub> | Argues, from a review of social, economic, policy, and psychological simulations, that LLM human simulations diverge from real behavior, and proposes a framework to improve reliability.<br><sub>⚠ Covers population-level social simulation rather than simulating a particular user for personalization evaluation.</sub> |
| <a id="p-user-simulation-survey-balog-2025"></a>[**User Simulation Survey (Balog 2025)**](https://arxiv.org/abs/2501.04410)<br><i>User Simulation in the Era of Generative AI: User Modeling, Synthetic Data Generation, and System Evaluation</i><br><sub>multi-turn · text</sub><br><sub>user-simulation · synthetic-data · evaluation-methods</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🔵 Component</sub> | Synthesizes user simulation research in the generative-AI era for user modeling, synthetic data generation, and evaluation of interactive AI systems, including ethical considerations.<br><sub>⚠ Broad conceptual overview; it does not quantify how faithfully LLM simulators reproduce individual users' preferences.</sub> |
| <a id="p-two-tales-of-persona-survey-tseng-2024"></a>[**Two Tales of Persona Survey (Tseng 2024)**](https://aclanthology.org/2024.findings-emnlp.969/)<br><i>Two Tales of Persona in LLMs: A Survey of Role-Playing and Personalization</i><br><sub>multi-turn · text</sub><br><sub>persona · role-playing · personality</sub> | **2024**<br><sub>✅ peer-reviewed (Findings of EMNLP 2024)</sub> | **survey**<br><sub>🟢 Direct</sub> | Surveys persona research in two lines, LLM role-playing (persona assigned to the model) and LLM personalization (model adapts to user personas), with personality-evaluation methods.<br><sub>⚠ Half of the scope is model role-play rather than user personalization, so user-side coverage is comparatively thin.</sub> |

<a id="long-term-memory-and-lifelong-personalization"></a>
### 🧠 Long-Term Memory & Lifelong Personalization <sub>(41)</sub>

Memory writing, retrieval, updating, and forgetting; cross-session consistency, preference drift, and lifelong adaptation.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-alpsbench"></a>[**AlpsBench**](https://arxiv.org/abs/2603.26680)<br><sub>multi-session · text</sub><br><sub>memory-lifecycle · wildchat · user-modeling</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long interaction sequences derived from WildChat<br><sub>2,500 sequences ranging from 6 to 249 turns</sub> | Memory extraction, update, retrieval, and utilization<br><sub>⚠ Grounded in real conversations, but longitudinal identity and privacy assumptions require scrutiny.</sub> |
| <a id="p-dolphinbench"></a>[**DolphinBench**](https://dolphinbench.ai)<br><sub>multi-session · text · productivity</sub><br><sub>agent-memory · memory-to-action · cost-latency · knowledge-work</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Roughly 500K tokens of a knowledge-work persona's messages<br><sub>3 personas with 200 history-dependent tasks each</sub> | Task completion (deterministic and LLM-judged tool-call checks), cost, and latency<br><sub>⚠ Only three personas, so between-user personalization cannot be established.</sub> |
| <a id="p-es-memeval"></a>[**ES-MemEval**](https://doi.org/10.1145/3774904.3792143)<br><sub>multi-session · text · health</sub><br><sub>emotional-support · personal-memory · question-answering</sub> | **2026**<br><sub>✅ peer-reviewed (WWW 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-term emotional-support interaction histories<br><sub>18 users, 401 sessions, and 1,209 QA pairs</sub> | QA, retrieval, summarization, and personalized-support quality<br><sub>⚠ Domain-specific, small, and dependent on GPT-4o-derived evaluation.</sub> |
| <a id="p-finperma"></a>[**FinPerMA**](https://arxiv.org/abs/2608.04095)<br><sub>lifelong · text · finance</sub><br><sub>financial-advising · preference-update · event-shocks · memory-systems</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Longitudinal investor dialogues with market-shock events that update risk preferences<br><sub>2,994 questions from 276 calibrated investor personas</sub> | Overall, multiple-choice, and open-ended accuracy; judged alignment and memory-fidelity scores<br><sub>⚠ Persona trajectories and event reactions are rule-generated rather than drawn from real investors.</sub> |
| <a id="p-hippocamp"></a>[**HippoCamp**](https://arxiv.org/abs/2604.01221)<br><sub>single-turn · text+image · productivity</sub><br><sub>personal-computer · retrieval · question-answering</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Multimodal files from personal computers<br><sub>3 profiles, 42.4 GB, more than 2K files, and 581 QA pairs</sub> | Profiling, search, evidence use, and multi-hop reasoning<br><sub>⚠ Primarily evaluates retrieval and QA rather than consequential personalized action.</sub> |
| <a id="p-horizonbench"></a>[**HorizonBench**](https://arxiv.org/abs/2604.17283)<br><sub>lifelong · text</sub><br><sub>preference-drift · stale-memory · long-context</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Six months of evolving preference history<br><sub>360 users, 4,245 multiple-choice questions, and 163K average context tokens</sub> | Current-preference accuracy and stale-preference error<br><sub>⚠ Strong longitudinal diagnosis but synthetic, multiple-choice, and expensive to run.</sub> |
| <a id="p-lucid"></a>[**LUCid**](https://arxiv.org/abs/2604.26996)<br><sub>multi-session · text</sub><br><sub>lifelong-personalization · situational-relevance · latent-user-context · long-context</sub> | **2026**<br><sub>🚧 preprint / under review</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Latent user attributes embedded in semantically distant interaction histories<br><sub>1,936 queries across 30-, 50-, 200-, and 500-session variants, up to approximately 620K tokens</sub> | Proximity Advantage, nDCG, Recall@k, and LLM-judged response accuracy<br><sub>⚠ All user attributes are synthetic, and the histories are deliberately constructed from public conversational logs and existing benchmarks.</sub> |
| <a id="p-permembench"></a>[**PerMemBench**](https://arxiv.org/abs/2605.25535)<br><sub>multi-session · text</sub><br><sub>memory-write · gating · retention · personal-memory</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | User-specific decisions about whether a memory should be written<br><sub>20 users, more than 1K static and approximately 2K dynamic examples</sub> | Gating F1, false-negative and false-positive rates, and retention rate<br><sub>⚠ Evaluates memory-write policy as a component and not downstream response utility.</sub> |
| <a id="p-personalagent-aloe-unseen"></a>[**PersonalAgent / ALOE-Unseen**](https://aclanthology.org/2026.findings-acl.159/)<br><sub>multi-session · text</sub><br><sub>lifelong-agent · profile-maintenance · adaptation</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Lifelong profiles accumulated across sessions<br><sub>ALOE-Unseen benchmark</sub> | Cross-session consistency and adaptation<br><sub>⚠ Evaluates long-lived profile maintenance, but the framework and benchmark are tightly coupled.</sub> |
| <a id="p-personamem-v2"></a>[**PersonaMem-v2**](https://arxiv.org/abs/2512.06688)<br><sub>lifelong · text</sub><br><sub>implicit-preferences · dynamic-preferences · forgetting · sensitive-data</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Implicit, dynamic, sensitive, and counter-stereotypical preferences<br><sub>1,000 users, more than 20K preferences, more than 300 scenarios, and 32K/128K contexts</sub> | Multiple-choice accuracy and open-ended LLM judging<br><sub>⚠ Covers ownership and forgetting requests broadly, but all users are synthetic.</sub> |
| <a id="p-pragma"></a>[**PRAGMA**](https://arxiv.org/abs/2609.09664)<br><sub>lifelong · text</sub><br><sub>long-term-memory · personalized-guidance · evolving-context · retrieval</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long multi-session conversation histories with evolving events and user states<br><sub>100 users, 400 queries, and 4,167 sessions (about 160K tokens per history)</sub> | Evidence Recall and Exact Recall; LLM-judged alignment and grounding<br><sub>⚠ Only 400 queries, and response scores depend on LLM-judge rubrics.</sub> |
| <a id="p-tangle"></a>[**TANGLE**](https://arxiv.org/abs/2608.13921)<br><sub>multi-session · text</sub><br><sub>memory-conflict · clarification · calibration · underdetermination</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Conflicting personal memories from curated stores or multi-session dialogues<br><sub>541 instances across 40 personas and 3 conflict types</sub> | Rubric scores for conflict perception, causal reasoning, calibration, clarification, and memory faithfulness<br><sub>⚠ No single gold answer, so all scores depend on rubric-based judging.</sub> |
| <a id="p-hicupid"></a>[**HiCUPID**](https://aclanthology.org/2025.acl-long.504/)<br><sub>multi-session · text</sub><br><sub>user-modeling · question-answering · conflict-resolution · proactivity</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas, schedules, and long interaction histories<br><sub>1,500 users and approximately 60K QA instances</sub> | LLM-judged memory, reasoning, conflict handling, and proactivity<br><sub>⚠ Broad user-understanding coverage, but the data are synthetic and evaluation is judge-dependent.</sub> |
| <a id="p-personabench"></a>[**PersonaBench**](https://aclanthology.org/2025.findings-acl.49/)<br><sub>single-turn · text</sub><br><sub>personal-rag · private-data · retrieval · question-answering</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Synthetic private documents in noisy retrieval contexts<br><sub>15 personas, 582 QA pairs, and up to 48 attributes per persona</sub> | Retrieval Recall@k and answer F1<br><sub>⚠ Diagnoses personal-data RAG but has few users and questions.</sub> |
| <a id="p-personamem"></a>[**PersonaMem**](https://openreview.net/forum?id=6ox8XZGOqP)<br><sub>lifelong · text</sub><br><sub>personal-memory · dynamic-preferences · long-context</sub> | **2025**<br><sub>✅ peer-reviewed (COLM 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Static and evolving profiles across long-running sessions<br><sub>More than 180 histories, up to 60 sessions, 15 tasks, and contexts up to 1M tokens</sub> | Multiple-choice personalized-response accuracy<br><sub>⚠ Covers preference evolution and transfer but is synthetic and largely multiple-choice.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-mixua"></a>[**MixUA**](https://arxiv.org/abs/2611.10439)<br><i>Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction</i><br><sub>multi-session · text</sub><br><sub>agent-memory · multi-user · memory-scoping · privacy</sub> | **2026**<br><sub>🧪 preprint</sub> | memory-architecture | CrossLearnBench | Distills independent user-agent trajectories into lessons and assigns each one to a user-agent pair, user, agent, or global scope according to whom it benefits and what it may disclose.<br><sub>⚠ Evaluated on the authors' own CrossLearnBench; no code or dataset has been released yet.</sub> |
| <a id="p-a-mem"></a>[**A-MEM**](https://arxiv.org/abs/2502.12110)<br><i>A-MEM: Agentic Memory for LLM Agents</i><br><sub>multi-session · text</sub><br><sub>agent-memory · memory-evolution · zettelkasten</sub> | **2025**<br><sub>✅ peer-reviewed (NeurIPS 2025)</sub> | memory-architecture · retrieval | [LoCoMo](#p-locomo) | Builds a Zettelkasten-style agentic memory where each new note gets structured attributes and links, and can trigger updates to existing memories.<br><sub>⚠ Memory evolution is LLM-driven and adds write-time cost; gains are reported on QA over long conversations rather than personalization quality.</sub> |
| <a id="p-ld-agent"></a>[**LD-Agent**](https://arxiv.org/abs/2406.05925)<br><i>Hello Again! LLM-powered Personalized Agent for Long-term Dialogue</i><br><sub>multi-session · text</sub><br><sub>long-term-dialogue · persona-extraction · event-memory</sub> | **2025**<br><sub>✅ peer-reviewed (NAACL 2025)</sub> | memory-architecture · retrieval · fine-tuning | — | Proposes a model-agnostic long-term dialogue agent with separately tunable modules for event memory, persona extraction, and response generation.<br><sub>⚠ Evaluated on crowd-sourced multi-session chit-chat corpora whose personas are scripted.</sub> |
| <a id="p-mem0"></a>[**Mem0**](https://arxiv.org/abs/2504.19413)<br><i>Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory</i><br><sub>multi-session · text</sub><br><sub>long-term-memory · memory-consolidation · graph-memory</sub> | **2025**<br><sub>🧪 preprint</sub> | memory-architecture · retrieval · knowledge-graph | [LoCoMo](#p-locomo) | Presents a production memory layer that extracts, consolidates, and retrieves salient facts from ongoing conversations, with a graph-based variant for relational memory.<br><sub>⚠ Industry paper whose comparisons are run by the system's authors on a single benchmark.</sub> |
| <a id="p-memory-r1"></a>[**Memory-R1**](https://arxiv.org/abs/2508.19828)<br><i>Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning</i><br><sub>multi-session · text</sub><br><sub>memory-update · agent-memory · rl-for-memory</sub> | **2025**<br><sub>🧪 preprint</sub> | memory-architecture · reinforcement-learning | [LoCoMo](#p-locomo) · MSC · [LongMemEval](#p-longmemeval) | Trains a memory-manager agent (ADD/UPDATE/DELETE/NOOP) and an answer agent with outcome-driven PPO/GRPO to learn what to store, update, and retrieve.<br><sub>⚠ Rewards come from QA correctness, so learned memory operations target factual recall rather than preference-aware behavior.</sub> |
| <a id="p-memoryos"></a>[**MemoryOS**](https://aclanthology.org/2025.emnlp-main.1318/)<br><i>Memory OS of AI Agent</i><br><sub>multi-session · text</sub><br><sub>hierarchical-memory · persona-consistency · agent-memory</sub> | **2025**<br><sub>✅ peer-reviewed (EMNLP 2025)</sub> | memory-architecture · retrieval | [LoCoMo](#p-locomo) | Designs an OS-inspired hierarchical memory with short-, mid-, and long-term stores and modules for storage, updating, retrieval, and generation to keep user personas consistent.<br><sub>⚠ Heuristic promotion and eviction rules between tiers are hand-designed rather than learned.</sub> |
| <a id="p-rmm"></a>[**RMM**](https://arxiv.org/abs/2503.08026)<br><i>In Prospect and Retrospect: Reflective Memory Management for Long-term Personalized Dialogue Agents</i><br><sub>multi-session · text</sub><br><sub>long-term-memory · reflection · personalized-dialogue</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | memory-architecture · retrieval · reinforcement-learning | [LongMemEval](#p-longmemeval) | Combines prospective reflection that summarizes dialogue at multiple granularities into a personalized memory bank with retrospective reflection that refines retrieval online via RL from cited evidence.<br><sub>⚠ Retrieval refinement depends on the LLM's own citations as reward signal, which can be noisy.</sub> |
| <a id="p-zep"></a>[**Zep**](https://arxiv.org/abs/2501.13956)<br><i>Zep: A Temporal Knowledge Graph Architecture for Agent Memory</i><br><sub>multi-session · text · productivity</sub><br><sub>temporal-knowledge-graph · agent-memory · enterprise</sub> | **2025**<br><sub>🧪 preprint</sub> | memory-architecture · knowledge-graph · retrieval | [LongMemEval](#p-longmemeval) · DMR | Introduces a memory service built on Graphiti, a temporally aware knowledge graph that integrates conversational and business data while preserving historical relations.<br><sub>⚠ Vendor-authored evaluation focused on enterprise use cases; DMR is a saturated benchmark.</sub> |
| <a id="p-memorybank"></a>[**MemoryBank**](https://ojs.aaai.org/index.php/AAAI/article/view/29946)<br><i>MemoryBank: Enhancing Large Language Models with Long-Term Memory</i><br><sub>lifelong · text</sub><br><sub>long-term-memory · forgetting · companion-chatbot</sub> | **2024**<br><sub>✅ peer-reviewed (AAAI 2024)</sub> | memory-architecture · retrieval | — | Adds a long-term memory store to LLM companions that summarizes past interactions into a user portrait and decays or reinforces memories with an Ebbinghaus-style forgetting curve.<br><sub>⚠ Evaluation relies on a small simulated companion-chat setup rather than real longitudinal users.</sub> |
| <a id="p-generative-agents"></a>[**Generative Agents**](https://doi.org/10.1145/3586183.3606763)<br><i>Generative Agents: Interactive Simulacra of Human Behavior</i><br><sub>lifelong · text · social</sub><br><sub>memory-stream · reflection · agent-memory</sub> | **2023**<br><sub>✅ peer-reviewed (UIST 2023)</sub> | memory-architecture · retrieval · planning | — | Proposes an agent architecture with a natural-language memory stream, periodic reflection, and retrieval by recency, importance, and relevance to drive believable simulated behavior.<br><sub>⚠ Agents simulate personas in a sandbox; the memory design is not evaluated on personalizing outputs for real users.</sub> |
| <a id="p-memgpt"></a>[**MemGPT**](https://arxiv.org/abs/2310.08560)<br><i>MemGPT: Towards LLMs as Operating Systems</i><br><sub>multi-session · text</sub><br><sub>long-term-memory · virtual-context · agent-memory</sub> | **2023**<br><sub>🧪 preprint</sub> | memory-architecture · retrieval | — | Introduces OS-style virtual context management in which the LLM pages information between a bounded context window and external memory tiers via function calls.<br><sub>⚠ Designed for generic context extension; user personalization is only one of its two evaluation domains.</sub> |
| <a id="p-think-in-memory"></a>[**Think-in-Memory**](https://arxiv.org/abs/2311.08719)<br><i>Think-in-Memory: Recalling and Post-thinking Enable LLMs with Long-Term Memory</i><br><sub>multi-session · text</sub><br><sub>long-term-memory · forgetting · memory-update</sub> | **2023**<br><sub>🧪 preprint</sub> | memory-architecture · retrieval | — | Stores inferred thoughts rather than raw history in an evolving memory, recalling them before responding and post-thinking to insert, forget, or merge them afterwards.<br><sub>⚠ Stored thoughts can propagate early reasoning errors because they are not re-derived from source history.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-human-to-ai-memory-survey-wu-2025"></a>[**Human-to-AI Memory Survey (Wu 2025)**](https://arxiv.org/abs/2504.15965)<br><i>From Human Memory to AI Memory: A Survey on Memory Mechanisms in the Era of LLMs</i><br><sub>lifelong · text</sub><br><sub>agent-memory · taxonomy · personal-memory</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟡 Foundation</sub> | Relates human memory categories to memory in LLM-driven AI systems and proposes a taxonomy that spans personal and system memory, drawing design lessons from human memory.<br><sub>⚠ Conceptual taxonomy; it does not benchmark memory systems against each other.</sub> |
| <a id="p-memory-in-the-age-of-ai-agents-hu-2025"></a>[**Memory in the Age of AI Agents (Hu 2025)**](https://arxiv.org/abs/2512.13564)<br><i>Memory in the Age of AI Agents</i><br><sub>lifelong · text</sub><br><sub>agent-memory · context-engineering · taxonomy</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟡 Foundation</sub> | Surveys agent memory by forms, functions, and dynamics, distinguishing agent memory from LLM memory, RAG, and context engineering, and lists benchmarks and frameworks.<br><sub>⚠ Agent-centric and generic; user-preference memory is not separated from task or world memory in its evaluation summary.</sub> |
| <a id="p-rethinking-agent-memory-survey-du-2025"></a>[**Rethinking Agent Memory Survey (Du 2025)**](https://arxiv.org/abs/2505.00675)<br><i>Rethinking Memory in LLM based Agents: Representations, Operations, and Emerging Topics</i><br><sub>lifelong · text</sub><br><sub>agent-memory · memory-operations · forgetting</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟡 Foundation</sub> | Categorizes memory into parametric and contextual forms with six atomic operations (consolidation, updating, indexing, forgetting, retrieval, condensation) and maps them to research topics such as long-term and multi-source memory.<br><sub>⚠ Generic memory scope; personalization is one downstream use rather than the evaluation target.</sub> |
| <a id="p-agent-memory-survey-zhang-2024"></a>[**Agent Memory Survey (Zhang 2024)**](https://arxiv.org/abs/2404.13501)<br><i>A Survey on the Memory Mechanism of Large Language Model based Agents</i><br><sub>multi-session · text</sub><br><sub>agent-memory · memory-operations · retrieval</sub> | **2024**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟡 Foundation</sub> | Reviews memory in LLM-based agents: why it is needed, memory sources, forms, and operations (writing, management, reading), plus evaluation and applications.<br><sub>⚠ Generic agent-memory scope; user-preference memory is one application among many rather than the organizing concern.</sub> |

#### Foundations & controls

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-beam"></a>[**BEAM**](https://openreview.net/forum?id=ClCEtC8SXg)<br><sub>multi-session · text</sub><br><sub>ultra-long-context · memory-abilities · human-validation · preference-following</sub> | **2026**<br><sub>✅ peer-reviewed (ICLR 2026)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Ultra-long conversations containing ten memory ability types<br><sub>100 dialogues, 2,000 human-validated questions, and contexts from 128K to 10M tokens</sub> | Atomic nugget score and Kendall tau-b<br><sub>⚠ Preference following is only one of ten memory dimensions.</sub> |
| <a id="p-evermembench"></a>[**EverMemBench**](https://arxiv.org/abs/2602.01313)<br><sub>multi-session · text</sub><br><sub>multi-party · long-term-memory · profile-understanding · question-answering</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Multi-party and multi-group histories<br><sub>More than 1M tokens and more than 1,000 QA pairs</sub> | Recall, memory awareness, and user-profile understanding<br><sub>⚠ Includes profile understanding but does not directly evaluate personalized output or action.</sub> |
| <a id="p-groupmembench"></a>[**GroupMemBench**](https://arxiv.org/abs/2605.14498)<br><sub>multi-session · text</sub><br><sub>multi-user · speaker-memory · roles · group-chat</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Speaker identity, roles, and terminology in multi-user groups<br><sub>4 domains and approximately 104K messages</sub> | Answer accuracy<br><sub>⚠ Tests speaker and role memory components, not final preference satisfaction.</sub> |
| <a id="p-longmemeval-v2"></a>[**LongMemEval-V2**](https://arxiv.org/abs/2605.12493)<br><sub>multi-session · text</sub><br><sub>agent-experience · ultra-long-context · trajectories · reasoning</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Very long histories of environment experience<br><sub>451 questions and up to 500 trajectories or 115M tokens</sub> | Experience recall and reasoning<br><sub>⚠ Evaluates agent-experience memory and should not be conflated with user adaptation.</sub> |
| <a id="p-recon"></a>[**RECON**](https://arxiv.org/abs/2607.16716)<br><sub>single-turn · text</sub><br><sub>long-context · knowledge-update · compositional-reasoning · memory-systems</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | None; timestamped case files with fact updates rather than user histories<br><sub>24 case files of 50K–100K tokens across criminal, medical, and financial domains; 6 task types</sub> | Score with abstention-aware scoring rules and strict Accuracy<br><sub>⚠ Tests memory update propagation over documents, not any user's preferences.</sub> |
| <a id="p-halumem"></a>[**HaluMem**](https://arxiv.org/abs/2511.03506)<br><sub>multi-session · text</sub><br><sub>hallucination · memory-update · long-context · question-answering</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Conversation-derived memories requiring extraction and update<br><sub>Approximately 15K memory points, 3.5K questions, and contexts beyond 1M tokens</sub> | Hallucination, omission, and QA performance<br><sub>⚠ Measures memory correctness without user-specific downstream utility.</sub> |
| <a id="p-longmemeval"></a>[**LongMemEval**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html)<br><sub>multi-session · text</sub><br><sub>long-term-memory · temporal-reasoning · abstention</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Information spread across long multi-session conversations<br><sub>500 questions with histories of roughly 115K or 1.5M tokens</sub> | Correctness, Recall@k, and nDCG<br><sub>⚠ Long-term memory is necessary for personalization but not sufficient evidence of it.</sub> |
| <a id="p-membench"></a>[**MemBench**](https://aclanthology.org/2025.findings-acl.989/)<br><sub>multi-session · text</sub><br><sub>long-term-memory · reflective-memory · capacity · latency</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Factual and reflective memories in participant and observer settings<br><sub>500 graphs, 4 settings, and a 100K stress-test context</sub> | Multiple-choice accuracy, Recall@10, capacity, and latency<br><sub>⚠ Includes some user modeling but does not measure final personalized utility.</sub> |
| <a id="p-memoryagentbench"></a>[**MemoryAgentBench**](https://arxiv.org/abs/2507.05257)<br><sub>multi-session · text</sub><br><sub>agent-memory · test-time-learning · forgetting · retrieval</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Generic agent experience retained across tasks<br><sub>Four memory-capability tracks</sub> | Track-specific accuracy<br><sub>⚠ Evaluates generic retrieval, test-time learning, long-range understanding, and forgetting rather than user adaptation.</sub> |
| <a id="p-locomo"></a>[**LoCoMo**](https://aclanthology.org/2024.acl-long.747/)<br><sub>multi-session · text</sub><br><sub>long-term-memory · conversation · retrieval · question-answering</sub> | **2024**<br><sub>✅ peer-reviewed (ACL 2024)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Long conversational histories between simulated interlocutors<br><sub>10 dialogues averaging 600 turns and 16.6K tokens, with 1,986 QA pairs</sub> | QA F1, retrieval, and summary FactScore<br><sub>⚠ Includes personas but does not directly score whether different users receive different optimal responses.</sub> |

<a id="personalized-generation-and-dialogue"></a>
### 💬 Personalized Generation & Dialogue <sub>(29)</sub>

User-conditioned writing, QA, summarization, style, and dialogue, plus per-user adaptation methods evaluated on generation tasks.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-bespoke"></a>[**BESPOKE**](https://openreview.net/forum?id=Qr8Zvwoi88)<br><sub>multi-session · text</sub><br><sub>real-users · search-history · chat-history · personalized-generation</sub> | **2026**<br><sub>✅ peer-reviewed (ICML 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real search and chat histories with user-authored queries<br><sub>30 participants over 3 weeks; 2,153 searches, 717 chats, and 150 evaluation queries</sub> | Need alignment, depth, tone, and recall<br><sub>⚠ Has strong ecological validity but only 30 users.</sub> |
| <a id="p-companionbench"></a>[**CompanionBench**](https://arxiv.org/abs/2608.02046)<br><sub>multi-turn · text · social</sub><br><sub>emotional-companionship · user-simulator · bilingual · disclosure · llm-as-judge</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Persona profiles, histories, and events grounded in de-identified real-world data<br><sub>500 Chinese-English parallel persona pairs; 28 agents evaluated</sub> | Ten-capability rubric with IRT-adjusted cross-family judges and a deterministic disclosure-earned measure<br><sub>⚠ Interaction runs through a trained user simulator and LLM judges, and the data release is announced but pending.</sub> |
| <a id="p-emoharbor"></a>[**EmoHarbor**](https://aclanthology.org/2026.acl-long.53/)<br><sub>multi-turn · text · health</sub><br><sub>emotional-support · real-users · user-as-judge · dialogue</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Real profiles for personalized emotional support<br><sub>100 profiles, 10 quality dimensions, and 20 evaluated LLMs</sub> | Ten-dimensional User-as-a-Judge evaluation<br><sub>⚠ Separates generic empathy from personalized support but remains domain-specific and judge-mediated.</sub> |
| <a id="p-longtutor"></a>[**LongTutor**](https://aclanthology.org/2026.acl-long.1371/)<br><sub>multi-session · text · education</sub><br><sub>tutoring · knowledge-state</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Real longitudinal learning logs and inferred knowledge state<br><sub>Expert-annotated longitudinal learning logs</sub> | Evidence acquisition, knowledge-state diagnosis, and adaptive teaching action<br><sub>⚠ Provides strong longitudinal personalization but is specialized to tutoring.</sub> |
| <a id="p-lunar"></a>[**LUNAR**](https://arxiv.org/abs/2608.05246)<br><sub>multi-session · text</sub><br><sub>behavior-logs · cross-domain · daily-life · privacy-tradeoff</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | 12-week synthetic app behavior logs anchored on real records across clothing, food, housing, and mobility<br><sub>150 users, 300 evaluation queries, and 143,008 behavioral records</sub> | LLM-judged Personalization Coverage and Depth (pairwise) plus privacy evaluation<br><sub>⚠ Behavior logs are synthesized, and each user has only two evaluation queries.</sub> |
| <a id="p-personalbench"></a>[**PersonalBench**](https://arxiv.org/abs/2608.19746)<br><sub>single-turn · text</sub><br><sub>authorship · style-transfer · writing-style · stylometry</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Authors' past blog posts from the Blog Authorship Corpus<br><sub>50 authors, 1,000 generations, and 104K/26K train/test posts</sub> | LUAR authorship similarity, LLM-judge trait and same-author matching, and stylometrics<br><sub>⚠ Measures style imitation only, on a single 2004-era blog corpus.</sub> |
| <a id="p-lamp-qa"></a>[**LaMP-QA**](https://aclanthology.org/2025.emnlp-main.60/)<br><sub>single-turn · text</sub><br><sub>question-answering · long-form · user-history · stackexchange</sub> | **2025**<br><sub>✅ peer-reviewed (EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-term StackExchange author histories<br><sub>29,666 users across 3 broad fields and more than 45 subfields</sub> | User-specific 0–2 rubrics and human pairwise preference<br><sub>⚠ Focused on long-form QA and affected by domain skew and LLM-judge dependence.</sub> |
| <a id="p-personaconvbench"></a>[**PersonaConvBench**](https://arxiv.org/abs/2505.14106)<br><sub>single-turn · text · social</sub><br><sub>reddit · public-behavioral-traces · conversation · generation</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public multi-user Reddit conversation histories<br><sub>19,215 posts, 111,239 threads, 3,878 users, and 10 domains</sub> | Classification, regression, and generation metrics<br><sub>⚠ Uses public behavioral traces, but Reddit reactions are only proxies for personal preferences.</sub> |
| <a id="p-personalens"></a>[**PersonaLens**](https://aclanthology.org/2025.findings-acl.927/)<br><sub>multi-turn · text</sub><br><sub>task-oriented-dialogue · profiles · assistant</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Rich profiles, histories, and task-oriented dialogue<br><sub>1,500 profiles, 20 domains, and 111 tasks</sub> | Task completion, personalization, and response quality<br><sub>⚠ Evaluates multi-turn assistants but not real tool-mediated state changes.</sub> |
| <a id="p-lamp"></a>[**LaMP**](https://aclanthology.org/2024.acl-long.399/)<br><sub>single-turn · text</sub><br><sub>language-models · user-history · classification · generation</sub> | **2024**<br><sub>✅ peer-reviewed (ACL 2024)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public user-authored histories<br><sub>7 classification and generation tasks; roughly 3.8K–20K examples per task</sub> | Accuracy, F1, MAE, RMSE, and ROUGE<br><sub>⚠ A widely used general baseline, but public histories are only proxies for users' true preferences.</sub> |
| <a id="p-longlamp"></a>[**LongLaMP**](https://arxiv.org/abs/2407.11016)<br><sub>single-turn · text</sub><br><sub>long-form · user-history · generation · long-context</sub> | **2024**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-form email, abstract, review, and Reddit histories<br><sub>4 long-form generation tasks; roughly 3K–15K user cases</sub> | ROUGE and METEOR<br><sub>⚠ Reference-overlap metrics can understate genuine preference satisfaction in long-form outputs.</sub> |
| <a id="p-persobench"></a>[**PersoBench**](https://arxiv.org/abs/2410.03198)<br><sub>multi-turn · text</sub><br><sub>persona · dialogue · evaluation-harness · generation</sub> | **2024**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>protocol</sub> | Static personas in dialogue<br><sub>Approximately 3,600 cases across BST, FoCus, and IT-ConvAI2</sub> | Eight metrics including BERTScore, consistency, and diversity<br><sub>⚠ Primarily an integrated evaluation harness over existing persona datasets rather than a new dataset.</sub> |
| <a id="p-personalsum"></a>[**PersonalSum**](https://proceedings.neurips.cc/paper_files/paper/2024/hash/b3c318cd7ee132d8a6b1895a2d6436c7-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>single-turn · text</sub><br><sub>summarization · real-users · human-preferences · multilingual</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024 Datasets and Benchmarks)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real user-specific summarization preferences<br><sub>39 participants, 441 articles, and 1,099 personalized summaries</sub> | ROUGE, BERTScore, and entailment<br><sub>⚠ Uses first-person preferences but is small and Norwegian-language only.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-cos"></a>[**CoS**](https://arxiv.org/abs/2405.01768)<br><i>Context Steering: Controllable Personalization at Inference Time</i><br><sub>single-turn · text</sub><br><sub>contrastive-decoding · controllable-personalization · training-free</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | decoding-time · steering | — | Training-free decoding that contrasts next-token probabilities with and without user context and linearly scales the context's influence.<br><sub>⚠ Requires two forward passes per token and assumes the user context is already given in text.</sub> |
| <a id="p-fermi"></a>[**Fermi**](https://aclanthology.org/2025.naacl-long.598/)<br><i>Few-shot Personalization of LLMs with Mis-aligned Responses</i><br><sub>single-turn · text</sub><br><sub>prompt-optimization · few-shot · opinion-prediction</sub> | **2025**<br><sub>✅ peer-reviewed (NAACL 2025)</sub> | prompting · in-context-learning | — | Iteratively optimizes a personalized prompt from a few user opinions and profile items, using the model's mis-aligned responses as feedback.<br><sub>⚠ Prompt optimization per user requires many LLM calls and targets opinion-style tasks.</sub> |
| <a id="p-pplug"></a>[**PPlug**](https://aclanthology.org/2025.acl-long.461/)<br><i>LLMs + Persona-Plug = Personalized LLMs</i><br><sub>single-turn · text</sub><br><sub>soft-prompt · plug-and-play · user-history</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | user-embedding | [LaMP](#p-lamp) | Encodes a user's full history into a single personal embedding via a lightweight plug-in user embedder attached to a frozen LLM's input.<br><sub>⚠ A single dense embedding per user is hard to inspect or edit and needs a trained encoder per base LLM.</sub> |
| <a id="p-rest-pg"></a>[**REST-PG**](https://arxiv.org/abs/2501.04167)<br><i>Reasoning-Enhanced Self-Training for Long-Form Personalized Text Generation</i><br><sub>single-turn · text</sub><br><sub>long-form-generation · reasoning · self-training</sub> | **2025**<br><sub>🧪 preprint</sub> | fine-tuning · reinforcement-learning | [LongLaMP](#p-longlamp) | Trains an LLM to reason over user preferences and context, then refines it with EM-style reinforced self-training on its own high-reward outputs.<br><sub>⚠ Rewards come from an automatic evaluator, so gains may partly reflect evaluator preferences.</sub> |
| <a id="p-hydra"></a>[**HYDRA**](https://arxiv.org/abs/2406.02888)<br><i>HYDRA: Model Factorization Framework for Black-Box LLM Personalization</i><br><sub>single-turn · text</sub><br><sub>black-box-llm · reranking · user-history</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024)</sub> | retrieval · peft | [LaMP](#p-lamp) | Factorizes black-box LLM personalization into a shared base model capturing common knowledge and per-user heads capturing individual preferences, using retrieved history.<br><sub>⚠ Operates on black-box LLM outputs, so personalization quality is bounded by reranking and adapting candidate generations.</sub> |
| <a id="p-oppu"></a>[**OPPU**](https://aclanthology.org/2024.emnlp-main.372/)<br><i>Democratizing Large Language Models via Personalized Parameter-Efficient Fine-tuning</i><br><sub>single-turn · text</sub><br><sub>per-user-adapters · lora · user-history</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP 2024)</sub> | peft · retrieval | [LaMP](#p-lamp) | Trains one PEFT module per user (One PEFT Per User) and combines this parametric user knowledge with retrieved history and profiles.<br><sub>⚠ Storing and training a separate adapter per user is costly at scale and needs enough per-user history.</sub> |
| <a id="p-per-pcs"></a>[**PER-PCS**](https://aclanthology.org/2024.emnlp-main.371/)<br><i>Personalized Pieces: Efficient Personalized Large Language Models through Collaborative Efforts</i><br><sub>single-turn · text</sub><br><sub>per-user-adapters · collaborative-personalization · efficiency</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP 2024)</sub> | peft | [LaMP](#p-lamp) | Decomposes users' PEFT modules into shareable pieces that a new user assembles via history-guided selection, approaching OPPU quality at lower cost.<br><sub>⚠ Depends on a pool of sharer users whose pieces are relevant to the target user.</sub> |
| <a id="p-personalized-prompt-rewriting"></a>[**Personalized Prompt Rewriting**](https://arxiv.org/abs/2310.00152)<br><i>Learning to Rewrite Prompts for Personalized Text Generation</i><br><sub>single-turn · text</sub><br><sub>prompt-rewriting · black-box-llm · user-history</sub> | **2024**<br><sub>✅ peer-reviewed (WWW 2024)</sub> | prompting · reinforcement-learning | — | Learns a prompt rewriter, trained with supervised then reinforcement learning, that rewrites personalization prompts for a frozen LLM.<br><sub>⚠ Evaluated on three proprietary-style domain datasets rather than a shared public benchmark.</sub> |
| <a id="p-ropg"></a>[**ROPG**](https://dl.acm.org/doi/10.1145/3626772.3657783)<br><i>Optimization Methods for Personalizing Large Language Models through Retrieval Augmentation</i><br><sub>single-turn · text</sub><br><sub>retrieval-augmentation · retriever-training · knowledge-distillation</sub> | **2024**<br><sub>✅ peer-reviewed (SIGIR 2024)</sub> | retrieval · reinforcement-learning | [LaMP](#p-lamp) | Trains the user-profile retriever from downstream personalized-generation feedback (ROPG-RL, ROPG-KD) and adds retriever selection (RSPG).<br><sub>⚠ Optimizes the retriever only; the generator is frozen and gains are measured with reference-overlap metrics.</sub> |
| <a id="p-summary-augmented-personalization"></a>[**Summary-Augmented Personalization**](https://arxiv.org/abs/2310.20081)<br><i>Integrating Summarization and Retrieval for Enhanced Personalization via Large Language Models</i><br><sub>single-turn · text</sub><br><sub>user-summary · retrieval-augmentation · efficiency</sub> | **2023**<br><sub>✅ peer-reviewed (PGAI Workshop @ CIKM 2023)</sub> | retrieval · prompting | [LaMP](#p-lamp) | Augments retrieval-based personalization with offline LLM-generated task-aware user summaries, matching retrieval with far less retrieved data.<br><sub>⚠ Four-page workshop paper; summaries may lose details and are only evaluated on LaMP.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-personalized-cybersecurity-assistant-study-duesterwald-2026"></a>[**Personalized Cybersecurity Assistant Study (Duesterwald 2026)**](https://arxiv.org/abs/2609.17839)<br><i>Evaluating the Impact of Personalization in Conversational Cybersecurity Assistants</i><br><sub>single-turn · text · cybersecurity</sub><br><sub>security-advice · user-profiles · interaction-history · llm-as-judge · user-study</sub> | **2026**<br><sub>✅ peer-reviewed (COLM 2026 HAIPS Workshop)</sub> | **analysis**<br><sub>🟢 Direct</sub> | Compares four personalization strategies, from static profiles to interaction-history-based, for an LLM cybersecurity assistant on 1,045 real questions and a 7-day, 57-participant deployment, finding conversation-based personalization most favored and LLM-judge trends aligned with human ratings.<br><sub>⚠ Outcomes are perceived helpfulness and stated likelihood of following advice, not measured security behavior change; deployment is one week.</sub> |
| <a id="p-personalized-generation-survey-xu-2025"></a>[**Personalized Generation Survey (Xu 2025)**](https://aclanthology.org/2025.acl-long.1201/)<br><i>Personalized Generation In Large Model Era: A Survey</i><br><sub>single-turn · text+image+video+audio</sub><br><sub>personalized-generation · user-modeling · cross-modal</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | **survey**<br><sub>🟢 Direct</sub> | Presents a cross-modal survey of personalized generation (PGen) covering user modeling, guiding mechanisms, and generation across text, image, video, audio, 3D, and cross-modal outputs.<br><sub>⚠ Breadth across modalities trades off depth; evaluation coverage is a catalog of existing metrics rather than a critique of their validity.</sub> |
| <a id="p-personalized-llm-survey-liu-2025"></a>[**Personalized LLM Survey (Liu 2025)**](https://arxiv.org/abs/2502.11528)<br><i>A Survey of Personalized Large Language Models: Progress and Future Directions</i><br><sub>single-turn · text</sub><br><sub>taxonomy · prompting · fine-tuning · personalized-alignment</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Reviews personalized LLMs from three technical levels: prompting with personalized context (input), fine-tuning personalized adapters (model), and alignment to personalized preferences (objective).<br><sub>⚠ Under review per arXiv; a literature organization without new experiments, so it does not adjudicate between technique families.</sub> |
| <a id="p-personalized-rag-to-agent-survey-li-2025"></a>[**Personalized RAG-to-Agent Survey (Li 2025)**](https://arxiv.org/abs/2504.10147)<br><i>A Survey of Personalization: From RAG to Agent</i><br><sub>single-turn · text</sub><br><sub>retrieval-augmented-generation · personal-agents · taxonomy</sub> | **2025**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Reviews personalization across RAG stages (pre-retrieval, retrieval, generation) and extends to personalized LLM agents (user understanding, planning, execution), with datasets and metrics.<br><sub>⚠ Organized around the RAG pipeline, so non-retrieval approaches (fine-tuning, alignment, steering) receive limited attention.</sub> |
| <a id="p-personalized-llm-survey-zhang-2024"></a>[**Personalized LLM Survey (Zhang 2024)**](https://arxiv.org/abs/2411.00027)<br><i>Personalization of Large Language Models: A Survey</i><br><sub>single-turn · text</sub><br><sub>taxonomy · personalized-generation · evaluation-methods</sub> | **2024**<br><sub>✅ peer-reviewed (TMLR)</sub> | **survey**<br><sub>🟢 Direct</sub> | Unifies personalized text generation and LLM-for-personalization applications (e.g. recommendation) under taxonomies of granularity, technique, evaluation, and datasets.<br><sub>⚠ Broad taxonomy rather than an empirical comparison; coverage stops at its last revision and pre-dates most agent- and memory-centric personalization work.</sub> |
| <a id="p-user-profile-role-analysis-wu-2024"></a>[**User Profile Role Analysis (Wu 2024)**](https://arxiv.org/abs/2406.17803)<br><i>Understanding the Role of User Profile in the Personalization of Large Language Models</i><br><sub>single-turn · text</sub><br><sub>user-profiles · context-position · prompting</sub> | **2024**<br><sub>🧪 preprint</sub> | **analysis**<br><sub>🟢 Direct</sub> | Shows that user-profile gains come from personalization rather than semantic content, that users' past responses matter most, and that profiles placed earlier in the context have more effect.<br><sub>⚠ Studies prompt-injected profiles on public-history tasks only, not memory-based or interactive personalization.</sub> |

<a id="personalized-tool-use-and-planning"></a>
### 🛠️ Personalized Tool Use & Planning <sub>(19)</sub>

Personalized tool selection, argument grounding, API/MCP personalization, and personalized plans.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-apollo"></a>[**APOLLO**](https://aclanthology.org/2026.findings-acl.1676/)<br><sub>multi-session · text</sub><br><sub>tool-use · implicit-preferences · proactivity · preference-inference</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Explicit and implicit preference histories<br><sub>Reactive and proactive personalized tool queries</sub> | Preference accuracy and tool accuracy<br><sub>⚠ Connects preference inference to tool queries, but the source report does not provide a public instance count.</sub> |
| <a id="p-mcp-persona"></a>[**MCP-Persona**](https://arxiv.org/abs/2606.02470)<br><sub>single-turn · text · productivity</sub><br><sub>mcp · cross-app · personal-data · tool-use</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personal account entities and cross-application state<br><sub>12 MCP servers, 173 tasks, and 970 checkpoints</sub> | Checkpoint accuracy and SR-0.8<br><sub>⚠ Tests execution across personal applications using simulators rather than real accounts.</sub> |
| <a id="p-mem2actbench"></a>[**Mem2ActBench**](https://arxiv.org/abs/2601.19935)<br><sub>multi-session · text</sub><br><sub>memory-to-action · tool-selection · parameter-grounding · long-dialogue</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Long-dialogue memories needed to choose tools and parameters<br><sub>2,029 sessions and 400 tool tasks; 91.3% are strongly memory-dependent</sub> | Tool selection and parameter grounding<br><sub>⚠ Directly diagnoses memory-to-action transfer but not full interactive execution.</sub> |
| <a id="p-mobilepa-bench"></a>[**MobilePA-Bench**](https://arxiv.org/abs/2608.23035)<br><sub>multi-session · text</sub><br><sub>mobile-agents · tool-use · sandbox · memory-usage</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Stored user profiles, habits, and past preferences queried to resolve implicit requests<br><sub>1,705 tasks (376 memory-usage tasks), 13 domains, and 212 mobile tools</sub> | Weighted overall score from tool-use accuracy, routing success, end-to-end and joint success<br><sub>⚠ Personalization is only one of four capability dimensions.</sub> |
| <a id="p-pdeu-bench"></a>[**PDEU-Bench**](https://arxiv.org/abs/2609.34930)<br><sub>multi-session · text</sub><br><sub>tool-use · planning · plan-revision · implicit-preferences</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Implicit preferences conveyed through 15–25 prior episodic interactions per synthetic user<br><sub>214 long-horizon tasks, 12 everyday domains, 94 tools, and 300 PersonaHub-seeded users</sub> | Stage-wise preference and plan-quality scores for definition, execution, and update; strict trajectory success<br><sub>⚠ Preferences and histories are synthetic, and stage labels come from a single fixed LLM judge.</sub> |
| <a id="p-spieval"></a>[**SPIEval**](https://arxiv.org/abs/2608.10692)<br><sub>multi-session · text · productivity</sub><br><sub>mobile-assistant · personal-data · retrieval · preference-inference</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | One user's personal records scattered across 10 mobile apps<br><sub>250 tasks, 4,335 records, 10 apps, and 21 tools</sub> | Task accuracy<br><sub>⚠ A single unified user profile, so between-user personalization cannot be established.</sub> |
| <a id="p-usertoolbench"></a>[**UserToolBench**](https://arxiv.org/abs/2608.10042)<br><sub>multi-turn · text</sub><br><sub>tool-use · clarification · hidden-profiles · delegation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Hidden profiles inferred from privacy-sanitized real interaction traces<br><sub>10 user profiles, 36 tool sets, 170 tools, and 1,065 turns</sub> | Exact trajectory accuracy and relaxed task-completion accuracy<br><sub>⚠ Only 10 users, and exact matching penalizes alternative user-aligned trajectories.</sub> |
| <a id="p-familytool"></a>[**FamilyTool**](https://arxiv.org/abs/2504.06766)<br><sub>single-turn · text</sub><br><sub>family · knowledge-graph · multi-hop · tool-use</sub> | **2025**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Family relationships and preferences represented as a knowledge graph<br><sub>938 cases, 102 tools, and up to 6 relational hops</sub> | Knowledge-graph EM/F1 plus Tool and Value Accuracy<br><sub>⚠ Tests generalization to unseen relationships and preferences in a small synthetic graph.</sub> |
| <a id="p-petoolbench"></a>[**PEToolBench**](https://aclanthology.org/2025.findings-acl.1107/)<br><sub>multi-session · text</sub><br><sub>tool-selection · parameter-grounding · preference-history · function-calling</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Preferred tools, ratings, and temporal histories<br><sub>7,454 tools, 46 categories, and 12K cases</sub> | Tool Accuracy and Parameter Accuracy<br><sub>⚠ Offers large-scale diagnosis but is synthetic and mostly single-call.</sub> |
| <a id="p-ptbench"></a>[**PTBench**](https://arxiv.org/abs/2505.04072)<br><sub>single-turn · text</sub><br><sub>tool-preference · function-calling · unseen-users · parameters</sub> | **2025**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Tool preferences and profile-dependent queries<br><sub>80 users, 15 platforms, 360 APIs, and 1,083 test cases</sub> | Platform, tool, parameter, and value accuracy<br><sub>⚠ Separates seen and unseen users but excludes execution and longitudinal adaptation.</sub> |
| <a id="p-toolspectrum"></a>[**ToolSpectrum**](https://aclanthology.org/2025.findings-acl.1063/)<br><sub>single-turn · text</sub><br><sub>tool-selection · environment-context · profiles · function-calling</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | User profile combined with environmental context<br><sub>1,000 cases, 9 domains, 23 applications, and 42 APIs</sub> | Application, API, and parameter F1<br><sub>⚠ Combines personal and environmental context, but examples are synthetic one-shot calls.</sub> |
| <a id="p-tracebench"></a>[**TRACEBench**](https://openreview.net/forum?id=ZPkI4eVlm5)<br><sub>multi-session · text</sub><br><sub>real-users · tool-use · withdrawn</sub> | **2025**<br><sub>⚠️ withdrawn ICLR 2026 submission</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-term usage histories from real volunteers<br><sub>10 users, 1,815 queries, 8 scenarios, and 38 applications</sub> | Exact function and parameter accuracy<br><sub>⚠ Uses rare real histories, but the paper was withdrawn and raw logs are not public.</sub> |
| <a id="p-travelplanner-2"></a>[**TravelPlanner+**](https://aclanthology.org/2024.emnlp-industry.37/)<br><sub>single-turn · text · travel</sub><br><sub>travel-planning · user-models · constraints · planning</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP Industry 2024)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Synthetic user models and individualized concepts<br><sub>20 user models with multi-day itinerary tasks</sub> | Constraint pass rate and pairwise preference<br><sub>⚠ Evaluates personalized planning but removes real tool execution.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-personaagent"></a>[**PersonaAgent**](https://arxiv.org/abs/2506.06254)<br><i>PersonaAgent: Bridging Memory and Action for Personalized LLM Agents</i><br><sub>multi-session · text</sub><br><sub>persona-prompt · test-time-alignment · agent-memory</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | memory-architecture · prompting · planning | — | Builds a personalized agent with episodic/semantic memory and personalized actions, aligned at test time by optimizing a persona prompt on recent interactions.<br><sub>⚠ Test-time persona optimization relies on simulated replay of a user's latest interactions.</sub> |
| <a id="p-cep"></a>[**CEP**](https://aclanthology.org/2024.findings-emnlp.636/)<br><i>Ask-before-Plan: Proactive Language Agents for Real-World Planning</i><br><sub>multi-turn · text · travel</sub><br><sub>clarification · travel-planning · tool-use</sub> | **2024**<br><sub>✅ peer-reviewed (Findings of EMNLP 2024)</sub> | multi-agent · planning · fine-tuning | Ask-before-Plan | Proposes a clarification-execution-planning multi-agent framework that asks users clarifying questions and calls tools before producing travel plans.<br><sub>⚠ Evaluated only on its own Ask-before-Plan travel-planning data.</sub> |

#### Foundations & controls

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-tau2-bench"></a>[**tau2-bench**](https://openreview.net/forum?id=OC2z7iSQKa)<br><sub>multi-turn · text · customer-service</sub><br><sub>dual-control · user-simulation · tool-use · non-personalized</sub> | **2026**<br><sub>✅ peer-reviewed (ICML 2026)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Simulator personas used as interaction difficulty rather than personalization targets<br><sub>279 tasks across retail, airline, and telecom</sub> | Dual-control task success; no persistent personalization metric<br><sub>⚠ Persona-conditioned simulation does not by itself test user-specific adaptation.</sub> |
| <a id="p-auto-slurp"></a>[**Auto-SLURP**](https://aclanthology.org/2025.findings-emnlp.596/)<br><sub>single-turn · text</sub><br><sub>personal-assistant · multi-agent · pipeline · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of EMNLP 2025)</sub> | ⚪ **Adjacent**<br><sub>hybrid</sub> | Generic assistant inputs rather than persistent user-specific ground truth<br><sub>Multi-agent smart-assistant benchmark pipeline</sub> | General assistant-pipeline metrics; no personalization-specific metric<br><sub>⚠ A smart personal assistant architecture is not necessarily a personalized assistant evaluation.</sub> |
| <a id="p-tau-bench"></a>[**tau-bench**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b126cc38b8638e07bef37e7b2bb72bf-Abstract-Conference.html)<br><sub>multi-turn · text · customer-service</sub><br><sub>user-agent-interaction · tool-use · policy-compliance · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Account state and in-session requests without a persistent user model<br><sub>More than 115 retail tasks and 50 airline tasks</sub> | Task success and policy compliance; no longitudinal personalization metric<br><sub>⚠ User-agent interaction is not equivalent to learning or adapting to a user over time.</sub> |
| <a id="p-travelplanner"></a>[**TravelPlanner**](https://proceedings.mlr.press/v235/xie24j.html)<br><sub>single-turn · text · travel</sub><br><sub>travel-planning · constraints · planning · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (ICML 2024)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Constraints stated inside the current request, without persistent personalization<br><sub>1,225 planning intents with access to nearly 4 million travel records</sub> | Constraint satisfaction and itinerary quality<br><sub>⚠ Following request-local travel constraints differs from learning stable user preferences.</sub> |

<a id="personalized-web-gui-and-embodied-agents"></a>
### 🖥️ Web, GUI & Embodied Agents <sub>(21)</sub>

Browser, mobile, desktop, cross-app, smart-home, and robot agents conditioned on the user.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-adaptarena"></a>[**AdaptArena**](https://arxiv.org/abs/2609.36488)<br><sub>multi-session · text+gui</sub><br><sub>web-agents · implicit-preferences · test-time-adaptation · trajectory-retrieval</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Past web-navigation trajectories that implicitly encode the target preference<br><sub>480 tasks with single- and double-preference scenarios</sub> | Task success rate, compared against an oracle with ground-truth preferences<br><sub>⚠ Downstream execution failures confound preference-inference scores; fuller statistics were unavailable because no arXiv HTML version exists.</sub> |
| <a id="p-agenticshop"></a>[**AgenticShop**](https://doi.org/10.1145/3774904.3792724)<br><sub>single-turn · text+gui · commerce</sub><br><sub>shopping · web-agent · public-behavioral-traces · checklist</sub> | **2026**<br><sub>✅ peer-reviewed (WWW 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public review and purchase-behavior traces<br><sub>7 scenarios with 50 profiles each, totaling 350 tasks</sub> | User-checklist fulfillment<br><sub>⚠ Grounds personalization in observed behavior but is shopping-specific and exposed to live-page drift.</sub> |
| <a id="p-mypcbench"></a>[**MyPCBench**](https://arxiv.org/abs/2606.16748)<br><sub>single-turn · text+gui · productivity</sub><br><sub>desktop-agent · personal-environment · cross-app · single-user</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>substrate</sub> | One person's cross-application digital life<br><sub>17 applications, 42K records, and 184 tasks</sub> | Full and partial execution success<br><sub>⚠ Provides a realistic PC testbed but only one persona, so between-user personalization cannot be established.</sub> |
| <a id="p-percu"></a>[**PERCU**](https://openreview.net/forum?id=nZRlATE0bh)<br><sub>multi-session · text+gui · productivity</sub><br><sub>desktop-agent · routines · memory-architecture · screenshots</sub> | **2026**<br><sub>🚧 ACL ARR submission</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Preferences and routines inferred from prior computer tasks<br><sub>312 tasks evaluated across 9 memory architectures</sub> | Task-level macro accuracy and step-level micro accuracy<br><sub>⚠ Evaluates habit memory on independent screenshot actions, removing error accumulation.</sub> |
| <a id="p-persona2web"></a>[**Persona2Web**](https://arxiv.org/abs/2602.17003)<br><sub>multi-session · text+gui</sub><br><sub>open-web · ambiguous-intent · web-agent</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | One year of synthetic histories paired with ambiguous web queries<br><sub>50 users, 102,568 history items, 150 queries, and 105 websites</sub> | Web success, preference satisfaction, intent inference, and overall success<br><sub>⚠ Directly tests open-web personalization, but the live web is unstable and the query set is small.</sub> |
| <a id="p-personalhomebench"></a>[**PersonalHomeBench**](https://arxiv.org/abs/2604.16813)<br><sub>multi-session · text+video+embodied · smart-home</sub><br><sub>household · proactivity</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Household memory combined with video observations<br><sub>1,100 households, more than 2K residents, and 9,168 tasks</sub> | Accuracy, MAP@1, plan validity, and LLM judging<br><sub>⚠ Covers reactive, proactive, and tool-control behavior, but most data are synthetic.</sub> |
| <a id="p-pspa-bench"></a>[**PSPA-Bench**](https://arxiv.org/abs/2603.29318)<br><sub>single-turn · text+gui</sub><br><sub>smartphone · gui-agent · process-evaluation · persona</sub> | **2026**<br><sub>🚧 preprint / under review</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Persona-sensitive steps in smartphone tasks<br><sub>100 personas, 12,855 instructions, 10 scenarios, and 22 applications</sub> | Action Personalization Rate, Preference Preservation Rate, time, and cost<br><sub>⚠ Decomposes personalization at process level but is predominantly synthetic.</sub> |
| <a id="p-realwebassist"></a>[**RealWebAssist**](https://ojs.aaai.org/index.php/AAAI/article/view/40742)<br><sub>multi-turn · text+gui</sub><br><sub>web-gui · real-users · routines · long-horizon</sub> | **2026**<br><sub>✅ peer-reviewed (AAAI 2026)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Sequential real-user instructions, routines, and mental-state cues<br><sub>Long-horizon real-user sequences</sub> | Task success and mental-state consistency<br><sub>⚠ Uses real users but offers limited explicit counterfactual evaluation across user profiles.</sub> |
| <a id="p-shopperbench"></a>[**ShopperBench**](https://aclanthology.org/2026.eacl-industry.62/)<br><sub>multi-turn · text · commerce</sub><br><sub>shopping · trajectory · persona-fidelity · web-agent</sub> | **2026**<br><sub>✅ peer-reviewed (EACL Industry 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas paired with shopping queries and trajectories<br><sub>WebShop and tau2 environments</sub> | Persona Fidelity, Persona-Query Alignment, and Path Consistency<br><sub>⚠ Evaluates persona-consistent recommendations and action paths in shopping environments.</sub> |
| <a id="p-personalwab"></a>[**PersonalWAB**](https://doi.org/10.1145/3696410.3714842)<br><sub>single-turn · text · commerce</sub><br><sub>web-agent · shopping · public-behavioral-traces · function-calling</sub> | **2025**<br><sub>✅ peer-reviewed (WWW 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public review and purchase-history traces<br><sub>1,000 profiles, more than 40K behaviors, and 9,070 instructions</sub> | Function accuracy, ranking, and similarity<br><sub>⚠ A representative personalized-web baseline, but limited to shopping and abstracted functions.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-me-agent"></a>[**Me-Agent**](https://arxiv.org/abs/2601.20162)<br><i>Me-Agent: A Personalized Mobile Agent with Two-Level User Habit Learning for Enhanced Interaction</i><br><sub>multi-session · gui+text</sub><br><sub>mobile-agent · user-habits · preference-memory</sub> | **2026**<br><sub>🧪 preprint</sub> | memory-architecture · prompting | User FingerTip | Learns user habits at prompt and memory levels with a hierarchical preference memory for a personalized mobile agent, and introduces User FingerTip.<br><sub>⚠ Main personalization evaluation is on the authors' own User FingerTip benchmark.</sub> |
| <a id="p-tipo"></a>[**TIPO**](https://arxiv.org/abs/2604.11259)<br><i>Mobile GUI Agent Privacy Personalization with Trajectory Induced Preference Optimization</i><br><sub>single-turn · gui+text</sub><br><sub>mobile-agent · privacy-preferences · preference-optimization</sub> | **2026**<br><sub>🧪 preprint</sub> | dpo | — | Aligns mobile GUI agents to persona-specific privacy preferences with trajectory-level preference optimization using intensity weighting and padding gating.<br><sub>⚠ Evaluated only on the authors' Privacy Preference Dataset with synthetic personas.</sub> |
| <a id="p-ifragent"></a>[**IFRAgent**](https://arxiv.org/abs/2508.08645)<br><i>Quick on the Uptake: Eliciting Implicit Intents from Human Demonstrations for Personalized Mobile-Use Agents</i><br><sub>multi-session · gui+text</sub><br><sub>mobile-agent · user-habits · demonstrations</sub> | **2025**<br><sub>🧪 preprint</sub> | retrieval · fine-tuning | — | Mines explicit and implicit intention flows from user demonstrations into an SOP library and per-user habit repository to rewrite ambiguous mobile queries.<br><sub>⚠ Requires recorded human demonstrations per user to build the habit repository.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-personal-llm-agents-survey-li-2024"></a>[**Personal LLM Agents Survey (Li 2024)**](https://arxiv.org/abs/2401.05459)<br><i>Personal LLM Agents: Insights and Survey about the Capability, Efficiency and Security</i><br><sub>multi-session · text+gui</sub><br><sub>personal-agents · mobile-agents · on-device · privacy</sub> | **2024**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Surveys personal LLM agents deeply integrated with personal data and devices, covering capability levels, task execution (including GUI automation), context sensing, memory, efficiency, and security/privacy, with expert opinions.<br><sub>⚠ Device- and system-oriented vision paper; it offers little on how to measure whether agents actually match individual preferences.</sub> |

#### Foundations & controls

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-androidworld"></a>[**AndroidWorld**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/01a83bc2f2732a58e6aa731e659e7101-Abstract-Conference.html)<br><sub>single-turn · text+gui</sub><br><sub>android · mobile-agent · environment · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No long-term user model or personalization score<br><sub>116 programmatic tasks across 20 Android applications</sub> | General mobile-agent task success<br><sub>⚠ Provides a mobile execution substrate but no user-differentiated target behavior.</sub> |
| <a id="p-browsergym"></a>[**BrowserGym**](https://openreview.net/forum?id=5298fKGmv3)<br><sub>single-turn · text+gui</sub><br><sub>browser-agent · environment · api · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (TMLR 2025)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No user model; standardized browser environments and APIs<br><sub>A suite of web-interaction environments</sub> | Environment-specific web-task metrics<br><sub>⚠ Standardizes web-agent evaluation but does not define personalization targets.</sub> |
| <a id="p-spa-bench"></a>[**SPA-Bench**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9a75f4dd9679aa4ff80a4e6f0a1dc700-Abstract-Conference.html)<br><sub>single-turn · text+gui</sub><br><sub>smartphone · gui-agent · non-personalized · name-collision</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | No persistent user model; SPA denotes SmartPhone Agent<br><sub>340 smartphone tasks and 7 completion or resource metrics</sub> | Task completion and resource-use metrics; no personalization-specific metric<br><sub>⚠ The name is easily confused with personalized smartphone benchmarks, but it is not a personalization evaluation.</sub> |
| <a id="p-assistantbench"></a>[**AssistantBench**](https://aclanthology.org/2024.emnlp-main.505/)<br><sub>single-turn · text+gui</sub><br><sub>open-web · assistant · task-success · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP 2024)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | No persistent user-specific signal or personalized ground truth<br><sub>214 open-web tasks spanning 258 websites</sub> | General assistant task-success metrics; no personalization-specific metric<br><sub>⚠ Evaluates open-web assistance, not whether behavior adapts differently across users.</sub> |
| <a id="p-osworld"></a>[**OSWorld**](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>single-turn · text+gui</sub><br><sub>computer-use · environment · substrate · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024 Datasets and Benchmarks)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No persistent user signal or user counterfactuals<br><sub>369 tasks across real web, desktop, and operating-system workflows</sub> | General computer-use task success<br><sub>⚠ A computer-use substrate rather than a personalized-agent benchmark.</sub> |
| <a id="p-webarena"></a>[**WebArena**](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4410c0711e9154a7a2d26f9b3816d1ef-Abstract-Conference.html)<br><sub>single-turn · text+gui</sub><br><sub>web-agent · environment · substrate · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (ICLR 2024)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No user-specific ground truth or personalization metric<br><sub>Tasks across multiple self-hosted websites</sub> | General web-agent task success<br><sub>⚠ Useful as an execution substrate, but personalization requires added user histories and counterfactual targets.</sub> |
| <a id="p-workarena"></a>[**WorkArena**](https://proceedings.mlr.press/v235/drouin24a.html)<br><sub>single-turn · text+gui · productivity</sub><br><sub>enterprise · servicenow · role-based · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (ICML 2024)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | Enterprise roles rather than learned individual preferences<br><sub>33 enterprise tasks based on ServiceNow</sub> | General enterprise-task success<br><sub>⚠ Adapting to a job role is not the same as adapting to a person's preferences.</sub> |

<a id="proactive-and-long-horizon-agents"></a>
### ⏳ Proactive & Long-Horizon Agents <sub>(13)</sub>

Proactivity, when to intervene, stateful workspace agents, routines, hidden intent, and evolving tasks across sessions.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-act2intention"></a>[**Act2Intention**](https://dl.acm.org/doi/10.1145/3831658)<br><sub>multi-session · text+gui</sub><br><sub>intent-prediction · mobile-agents · proactivity · usage-logs</sub> | **2026**<br><sub>✅ peer-reviewed (IMWUT 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real phone-usage logs from recruited participants plus real-derived and generated personas<br><sub>72,511 intentions and more than 700,000 actions across 52 apps</sub> | Acc-G, Acc-S, BLEU-4, and Acc-C for understanding and prediction; Step Success Rate for execution<br><sub>⚠ Most trajectories are LLM-generated from personas, and intention accuracy is embedding-similarity based.</sub> |
| <a id="p-androidintent-personalalign"></a>[**AndroidIntent / PersonalAlign**](https://aclanthology.org/2026.acl-long.1669/)<br><sub>multi-session · text+gui</sub><br><sub>android · gui-agent · routines · proactivity</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Sixty days of real records, preferences, and routines<br><sub>91 users, approximately 20K records, 775 preferences, and 215 routines</sub> | Step and cumulative success plus proactive precision, recall, and F1<br><sub>⚠ Strong long-term GUI intent and proactivity coverage, but evaluation uses offline gold trajectories.</sub> |
| <a id="p-astra-bench"></a>[**ASTRA-bench**](https://arxiv.org/abs/2603.01357)<br><sub>multi-session · text</sub><br><sub>stateful-agent · tool-use · minefields</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Longitudinal life events for persistent protagonists<br><sub>4 protagonists, 27 tools, and 2,413 scenarios</sub> | Milestone, minefield, and payload success<br><sub>⚠ Captures state changes and unsafe minefields, but only four users and incomplete public state reduce breadth.</sub> |
| <a id="p-fingertip-20k"></a>[**FingerTip 20K**](https://openreview.net/forum?id=n3iFV0gLMc)<br><sub>multi-session · text+gui</sub><br><sub>mobile-agent · proactivity · real-users · demonstrations</sub> | **2026**<br><sub>✅ peer-reviewed (ICLR 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real long-term device-usage histories<br><sub>21,437 demonstrations from 506 users</sub> | Suggestion success and personalized-execution success<br><sub>⚠ Combines proactivity and execution with real usage data, but is mobile-device specific.</sub> |
| <a id="p-pira-bench"></a>[**PIRA-Bench**](https://arxiv.org/abs/2603.08013)<br><sub>multi-turn · text+gui</sub><br><sub>proactive-intent · false-positive-control · screenshots · profiles</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Continuous screenshots combined with profile variants<br><sub>100 trajectories averaging 32–33 frames, each paired with 3 profiles</sub> | Intent macro-F1 multiplied by a false-positive penalty<br><sub>⚠ Strongly measures when not to intervene, but stops before action execution.</sub> |
| <a id="p-vibelifebench"></a>[**VibeLifeBench**](https://arxiv.org/abs/2608.10875)<br><sub>multi-session · text</sub><br><sub>proactivity · implicit-constraints · simulated-world · personal-assistant</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas with planted unstated constraints, authorization policies, and preferences<br><sub>200 multi-week tasks, 10 everyday-life domains, and 22 mock services</sub> | Weighted state checks on end state, action timeliness, and implicit-constraint compliance<br><sub>⚠ Personas are scripted per task, so it does not compare how different users change the correct behavior.</sub> |
| <a id="p-vitabench-2-0"></a>[**VitaBench 2.0**](https://arxiv.org/abs/2605.27141)<br><sub>lifelong · text · commerce, travel</sub><br><sub>preference-drift · deletion · proactivity · tool-use</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Noisy histories with preference drift and deletion requests<br><sub>56 users, 66 tools, and more than 2K preferences</sub> | Atomic score, Avg@4, Pass@4, and Pass^4<br><sub>⚠ A broad candidate for long-term personalized and proactive agents, but synthetic and limited to three domains.</sub> |
| <a id="p-π-bench"></a>[**π-Bench**](https://arxiv.org/abs/2605.14678)<br><sub>multi-session · text · productivity</sub><br><sub>workspace-agent · artifacts · proactivity</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Five occupational personas with cross-session workspace artifacts<br><sub>5 personas with 20 sessions each, totaling 100 tasks</sub> | Proactivity, completeness, and turn count<br><sub>⚠ Tests persistent work products and hidden intent, but only five personas.</sub> |
| <a id="p-etapp"></a>[**ETAPP**](https://aclanthology.org/2025.acl-long.1064/)<br><sub>multi-turn · text</sub><br><sub>proactivity · multi-step · sandbox · tool-use</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Profiles and multi-turn instructions<br><sub>16 profiles with 50 cases each, totaling 800 cases over approximately 35 APIs</sub> | Procedure, Personalization, and Proactivity scores from 0 to 5<br><sub>⚠ Tests multi-step sandbox execution but uses a small synthetic profile set and LLM judges.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-ppp"></a>[**PPP**](https://arxiv.org/abs/2511.02208)<br><i>Training Proactive and Personalized LLM Agents</i><br><sub>multi-turn · text · code</sub><br><sub>proactivity · user-simulator · multi-objective-rl</sub> | **2025**<br><sub>✅ peer-reviewed (COLM 2026)</sub> | reinforcement-learning · user-simulation | SWE-Bench · BrowseComp-Plus | Introduces UserVille with configurable simulated users and a multi-objective RL method jointly optimizing productivity, proactivity and personalization.<br><sub>⚠ Personalization rewards come from LLM user simulators whose fidelity to real users is unverified.</sub> |
| <a id="p-proactive-agent"></a>[**Proactive Agent**](https://openreview.net/forum?id=sRIU6k2TcU)<br><i>Proactive Agent: Shifting LLM Agents from Reactive Responses to Active Assistance</i><br><sub>multi-turn · text · productivity</sub><br><sub>proactivity · activity-monitoring · intervention-timing</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | data-synthesis · fine-tuning · reward-modeling | ProactiveBench | Collects user-activity events to build ProactiveBench, trains a reward model of human judgment, and fine-tunes agents to offer unrequested assistance.<br><sub>⚠ Events are largely synthesized in simulated environments and user acceptance is judged by a reward model.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-personalized-llm-agents-survey-xu-2026"></a>[**Personalized LLM Agents Survey (Xu 2026)**](https://arxiv.org/abs/2602.22680)<br><i>Toward Personalized LLM-Powered Agents: Foundations, Evaluation, and Future Directions</i><br><sub>multi-session · text</sub><br><sub>personal-agents · profile-modeling · planning · taxonomy</sub> | **2026**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Capability-oriented survey of personalized LLM-powered agents organized around profile modeling, memory, planning, and action execution, with evaluation metrics and benchmarks.<br><sub>⚠ Literature synthesis without new experiments; benchmark discussion is descriptive rather than comparative.</sub> |
| <a id="p-user-conditioned-temporal-interventions-qian-2026"></a>[**User-Conditioned Temporal Interventions (Qian 2026)**](https://arxiv.org/abs/2607.21635)<br><i>Toward User-Conditioned Evaluation of Personal LLM Agents under Temporal Interventions</i><br><sub>lifelong · text</sub><br><sub>evaluation-methods · personal-agents · temporal-intervention · agent-state</sub> | **2026**<br><sub>✅ peer-reviewed (KDD 2026 PILA Workshop)</sub> | **position**<br><sub>🟢 Direct</sub> | Argues personal-agent evaluation should replay the same temporal intervention across different persistent user-conditioned states, formalizes four conditions, audits public benchmark protocols (finding none meeting all four), and proposes a minimal benchmark design and reporting metrics.<br><sub>⚠ The gap analysis is explicitly narrow and bounded in literature coverage, and the proposed benchmark is a design sketch without an implemented dataset.</sub> |

<a id="multimodal-personalization"></a>
### 🖼️ Multimodal Personalization <sub>(10)</sub>

Personalized VLM/MLLM assistants, visual preference, image-, video-, and audio-grounded user memory, and egocentric assistants.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-apm-bench"></a>[**APM-Bench**](https://arxiv.org/abs/2609.37559)<br><sub>multi-session · text+video</sub><br><sub>egocentric · streaming-video · persistent-memory · proactivity · efficiency</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Egocentric video of a user's intermittent, related activity sessions<br><sub>104 trajectories, 549 video sessions, and 2,719 questions</sub> | MCQA accuracy, gated LLM-judge for proactive responses, latency, and storage<br><sub>⚠ Tests recall of the wearer's past activities rather than adaptation to stated or inferred preferences.</sub> |
| <a id="p-cue-mem"></a>[**CUE-Mem**](https://arxiv.org/abs/2609.32574)<br><sub>multi-session · text+image+audio</sub><br><sub>implicit-cues · user-memory · personalized-recommendation · answer-refusal · audio</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User facts implied by recurring image and audio cues across sessions<br><sub>20 synthetic users, 648 sessions, 496 images, 2,228 audio clips, and 2,674 QA pairs</sub> | Accuracy under explicit and implicit evidence, and the explicit-implicit gap (EI-Gap)<br><sub>⚠ Users and conversations are fully synthetic, so implicit cues are planted rather than naturally occurring.</sub> |
| <a id="p-pervl-bench"></a>[**PerVL-Bench**](https://openaccess.thecvf.com/content/WACV2026/papers/Kim_PerVL-Bench_Benchmarking_Multimodal_Personalization_for_Large_Vision-Language_Models_WACV_2026_paper.pdf)<br><sub>multi-session · text+image</sub><br><sub>vision-language-models · long-context · generation</sub> | **2026**<br><sub>✅ peer-reviewed (WACV 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long multimodal user context<br><sub>10 large vision-language models evaluated</sub> | Multimodal personalization quality<br><sub>⚠ Targets vision-language personalization and is not a general text-agent benchmark.</sub> |
| <a id="p-socialpersona"></a>[**SocialPersona**](https://arxiv.org/abs/2606.26654)<br><sub>single-turn · text+image · social</sub><br><sub>social-media · real-users · preference-tags</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real multimodal social traces with verified preference labels<br><sub>171 users, 2,597 verified tags, and 7 domains</sub> | Profile construction and personalized-response quality<br><sub>⚠ Separates recent interests from stable preferences, but has a modest number of users.</sub> |
| <a id="p-vptt-bench"></a>[**VPTT-Bench**](https://openaccess.thecvf.com/content/CVPR2026/html/Abdal_Visual_Personalization_Turing_Test_CVPR_2026_paper.html)<br><sub>single-turn · text+image</sub><br><sub>visual-preferences · retrieval · persona</sub> | **2026**<br><sub>✅ peer-reviewed (CVPR 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Visual-taste personas and personalized retrieval targets<br><sub>10K personas</sub> | VPTT Score with human- and VLM-calibrated judgment<br><sub>⚠ Extends personalization to visual taste but uses persona-based preference targets.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-pvit"></a>[**PVIT**](https://openreview.net/forum?id=sAxdIJ4l6z)<br><i>Personalized Visual Instruction Tuning</i><br><sub>single-turn · image+text</sub><br><sub>face-recognition · instruction-tuning · personalized-dialogue</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | data-synthesis · fine-tuning · in-context-learning | P-Bench | Synthesizes personalized visual instruction data so MLLMs can hold dialogues about arbitrary individuals given in-context reference images, and introduces P-Bench.<br><sub>⚠ Training data is synthetic and largely face-centric.</sub> |
| <a id="p-rap-mllm"></a>[**RAP-MLLM**](https://arxiv.org/abs/2410.13360)<br><i>RAP: Retrieval-Augmented Personalization for Multimodal Large Language Models</i><br><sub>single-turn · image+text</sub><br><sub>personal-concepts · concept-database · mllm</sub> | **2025**<br><sub>✅ peer-reviewed (CVPR 2025)</sub> | retrieval · fine-tuning | — | Stores user concepts in an editable key-value database and retrieves them into an MLLM pretrained to use retrieved concepts, avoiding per-concept finetuning.<br><sub>⚠ Quality depends on visual retrieval recall for each user concept.</sub> |
| <a id="p-myvlm"></a>[**MyVLM**](https://link.springer.com/chapter/10.1007/978-3-031-72624-8_5)<br><i>MyVLM: Personalizing VLMs for User-Specific Queries</i><br><sub>single-turn · image+text</sub><br><sub>personal-concepts · vlm · personalized-captioning</sub> | **2024**<br><sub>✅ peer-reviewed (ECCV 2024)</sub> | user-embedding · fine-tuning | — | Adds external concept heads and learned concept embeddings so a VLM recognizes a user's personal concepts and mentions them in captions and VQA.<br><sub>⚠ Each new concept needs its own head and embedding trained from a few images.</sub> |
| <a id="p-yo-llava"></a>[**Yo'LLaVA**](https://arxiv.org/abs/2406.09400)<br><i>Yo'LLaVA: Your Personalized Language and Vision Assistant</i><br><sub>single-turn · image+text</sub><br><sub>personal-concepts · soft-tokens · lmm</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024)</sub> | peft · user-embedding | — | Learns a set of latent tokens per personal subject from a handful of images so an LMM can converse about that subject.<br><sub>⚠ Per-subject token training does not scale to many concepts without retraining.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-personalized-mllm-survey-wu-2024"></a>[**Personalized MLLM Survey (Wu 2024)**](https://arxiv.org/abs/2412.02142)<br><i>Personalized Multimodal Large Language Models: A Survey</i><br><sub>single-turn · text+image+video+audio</sub><br><sub>mllm · vlm · personalized-generation · taxonomy</sub> | **2024**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Surveys personalized multimodal LLMs (architecture, training, applications) with a taxonomy of techniques for personalizing MLLMs to individual users, plus tasks, metrics, and benchmark datasets.<br><sub>⚠ Mixes user personalization with subject-driven concept customization, which the tracker treats as a naming collision.</sub> |

<a id="recommendation-search-and-decision-support"></a>
### 🔎 Recommendation, Search & Decision Support <sub>(18)</sub>

LLM-based recommendation, personalized search and deep research, shopping assistants, and user-specific decision support.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-investlogicbench"></a>[**InvestLogicBench**](https://arxiv.org/abs/2608.06108)<br><sub>multi-session · text · finance</sub><br><sub>investment · profile-conditioned-decisions · process-evaluation · real-users · grounding</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real investor profiles (goals, horizons, portfolios, risk limits) linked to documented decisions<br><sub>201,247 documented decisions from 151 real-world investors</sub> | Judged 1-5 scores for logical plausibility, event grounding, and process quality; realized returns<br><sub>⚠ Investors are public opinion-leader channels in Chinese fund markets, and only four LLMs are evaluated.</sub> |
| <a id="p-obgynlongbench"></a>[**ObGynLongBench**](https://arxiv.org/abs/2609.07601)<br><sub>multi-session · text · health</sub><br><sub>ehr · clinical-decision-support · patient-history · long-context · obstetrics</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Patient-specific longitudinal pregnancy EHR histories<br><sub>1,500 decision-point cases from 976 real pregnancy EHR histories; 17 LLMs</sub> | Multiple-choice accuracy under Evidence-only, Visit-level, and History-level EHR settings<br><sub>⚠ Patient history serves as clinical evidence rather than preferences, and the task is single-specialty multiple choice.</sub> |
| <a id="p-paceshop"></a>[**PACEShop**](https://arxiv.org/abs/2608.26180)<br><sub>single-turn · text · commerce</sub><br><sub>shopping-assistant · llm-as-judge · meta-evaluation · grounding</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>hybrid</sub> | Structured shopper personas and persona history in labeled assistant responses<br><sub>22,625 controlled records with GOOD/BAD labels and gold defect family and location</sub> | GOOD/BAD accuracy and strict/harmonic closure on persona-source, cross-component, grounding, and defect-localization tests<br><sub>⚠ Evaluates judges of shopping responses rather than the assistants' personalization directly.</sub> |
| <a id="p-shijianbench"></a>[**ShiJianBench**](https://arxiv.org/abs/2608.01204)<br><sub>lifelong · text · finance</sub><br><sub>investment-advice · user-simulation · trajectory-evaluation · compliance · evolving-preferences</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Simulated investors with evolving state and memory, calibrated on 7,199 real users<br><sub>Chinese fund-market traces from 2021-2026; 5 LLM and 3 rule-based advisors over matched trajectories</sub> | Investor-side, service-side, content-side, and integrated advisor scores under a compliance gate<br><sub>⚠ Advisor effects are estimated inside a calibrated simulator, not with real investors.</sub> |
| <a id="p-agentrecbench"></a>[**AgentRecBench**](https://proceedings.neurips.cc/paper_files/paper/2025/file/e2d6f7249add096e26679eade1b4cc6f-Paper-Datasets_and_Benchmarks_Track.pdf)<br><sub>multi-session · text · commerce</sub><br><sub>recommendation · preference-drift · public-behavioral-traces · ranking</sub> | **2025**<br><sub>✅ peer-reviewed (NeurIPS 2025 Datasets and Benchmarks)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public review-item graphs with preference drift<br><sub>Yelp, Amazon, and Goodreads domains</sub> | MAE, topic and emotion error, and Hit Rate at k<br><sub>⚠ Uses public long-term behavioral traces but is specialized to recommendation.</sub> |
| <a id="p-personalized-deep-research-bench"></a>[**Personalized Deep Research Bench**](https://arxiv.org/abs/2509.25106)<br><sub>single-turn · text</sub><br><sub>deep-research · report-generation · profiles · factuality</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Explicit profiles paired with research queries<br><sub>25 profiles and 50 tasks each, totaling 250 tasks across 10 domains</sub> | Alignment, quality, and factual reliability<br><sub>⚠ Focuses on final reports and weakly evaluates the search and reasoning process.</sub> |
| <a id="p-recbench"></a>[**RecBench+**](https://arxiv.org/abs/2503.09382)<br><sub>single-turn · text · entertainment</sub><br><sub>recommendation · constraints · soft-preferences · ranking</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Hard constraints combined with soft preferences<br><sub>Approximately 30K complex recommendation queries</sub> | Constraint satisfaction and preference ranking<br><sub>⚠ Large but specialized to movie and book recommendations.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-g-steer"></a>[**G-STEER**](https://arxiv.org/abs/2608.05876)<br><i>Personalized Deep Research Query Refinement with Graph-Scaffolded Evidence Grounding</i><br><sub>multi-turn · text</sub><br><sub>deep-research · query-refinement · clarification</sub> | **2026**<br><sub>🧪 preprint</sub> | reinforcement-learning · knowledge-graph | — | Learns a clarification policy from graph-scaffolded trajectories that refines a user's deep-research query before handing it to a deep research agent.<br><sub>⚠ Recent preprint; personalization is measured through downstream reports of two deep research agents only.</sub> |
| <a id="p-memrerank"></a>[**MemRerank**](https://arxiv.org/abs/2603.29247)<br><i>MemRerank: Preference Memory for Personalized Product Reranking</i><br><sub>multi-session · text · commerce</sub><br><sub>product-reranking · preference-memory · shopping-assistant</sub> | **2026**<br><sub>🧪 preprint</sub> | memory-architecture · reinforcement-learning | — | Distills purchase history into concise query-independent preference memory, trained with RL from downstream reranking reward, for LLM product rerankers.<br><sub>⚠ Evaluated with a 1-in-5 reranking setup rather than full-catalog retrieval.</sub> |
| <a id="p-llmrank"></a>[**LLMRank**](https://arxiv.org/abs/2305.08845)<br><i>Large Language Models are Zero-Shot Rankers for Recommender Systems</i><br><sub>multi-session · text · entertainment</sub><br><sub>zero-shot-ranking · sequential-recommendation · position-bias</sub> | **2024**<br><sub>✅ peer-reviewed (ECIR 2024)</sub> | prompting · in-context-learning | — | Formulates recommendation as conditional ranking over a user's sequential history and studies prompting and bootstrapping strategies for zero-shot LLM rankers.<br><sub>⚠ LLMs struggle with order of history and position bias, so results depend on candidate generators.</sub> |
| <a id="p-recmind"></a>[**RecMind**](https://aclanthology.org/2024.findings-naacl.271/)<br><i>RecMind: Large Language Model Powered Agent For Recommendation</i><br><sub>multi-session · text · commerce</sub><br><sub>recommender-agent · zero-shot-recommendation · self-inspiring</sub> | **2024**<br><sub>✅ peer-reviewed (Findings of NAACL 2024)</sub> | planning · retrieval | — | An LLM agent that plans with tools over user history and item knowledge using a Self-Inspiring planning algorithm for zero-shot personalized recommendation.<br><sub>⚠ Agentic planning is expensive per request and only matches, not beats, fully trained recommenders like P5.</sub> |
| <a id="p-interecagent"></a>[**InteRecAgent**](https://arxiv.org/abs/2308.16505)<br><i>Recommender AI Agent: Integrating Large Language Models for Interactive Recommendations</i><br><sub>multi-turn · text · commerce, entertainment</sub><br><sub>conversational-recommendation · tool-augmented-llm · recommender-agent</sub> | **2023**<br><sub>🧪 preprint</sub> | planning · memory-architecture | — | Uses an LLM as the brain that calls traditional recommender models as tools, with memory and planning, to build a conversational recommender.<br><sub>⚠ Recommendation quality is bounded by the underlying ID-based recommender tools it calls.</sub> |
| <a id="p-tallrec"></a>[**TALLRec**](https://arxiv.org/abs/2305.00447)<br><i>TALLRec: An Effective and Efficient Tuning Framework to Align Large Language Model with Recommendation</i><br><sub>multi-session · text · entertainment</sub><br><sub>llm-recommendation · lora · few-shot</sub> | **2023**<br><sub>✅ peer-reviewed (RecSys 2023)</sub> | peft · fine-tuning | — | Instruction-tunes an LLM with LoRA on few-shot user interaction histories to predict whether a user will like a target item.<br><sub>⚠ Formulated as binary like/dislike prediction rather than full ranking over a catalog.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-personalized-dr-needs-real-users-balepur-2026"></a>[**Personalized DR Needs Real Users (Balepur 2026)**](https://arxiv.org/abs/2603.16120)<br><i>Language Models Don't Know What You Want: Evaluating Personalization in Deep Research Needs Real Users</i><br><sub>multi-turn · text · science</sub><br><sub>evaluation-methods · deep-research · llm-as-judge · real-users</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | **position**<br><sub>🟢 Direct</sub> | Builds MySQA, a personalized deep-research agent, then shows via user interviews nine errors that synthetic-user and LLM-judge evaluation miss, arguing personalization progress requires real users.<br><sub>⚠ Evidence comes from one deep-research system and a modest interview study in the NLP research community.</sub> |
| <a id="p-rec4agentverse-zhang-2024"></a>[**Rec4Agentverse (Zhang 2024)**](https://arxiv.org/abs/2402.18240)<br><i>Prospect Personalized Recommendation on Large Language Model-based Agent Platform</i><br><sub>single-turn · text</sub><br><sub>agent-recommendation · recommender-systems · vision</sub> | **2024**<br><sub>🧪 preprint</sub> | **position**<br><sub>🟢 Direct</sub> | Envisions Rec4Agentverse, a recommendation paradigm where an Agent Recommender recommends LLM agents as items and collaborates with them in three evolutionary stages, with preliminary case studies.<br><sub>⚠ Vision paper with case studies only; there is no quantitative evaluation of the proposed paradigm.</sub> |
| <a id="p-llm-for-recommendation-survey-wu-2023"></a>[**LLM for Recommendation Survey (Wu 2023)**](https://arxiv.org/abs/2305.19860)<br><i>A Survey on Large Language Models for Recommendation</i><br><sub>single-turn · text · commerce</sub><br><sub>recommendation · llm4rec · generative-recommendation</sub> | **2023**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Categorizes LLM-based recommender systems into discriminative and generative paradigms and reviews modeling and training approaches.<br><sub>⚠ Snapshot of 2023-era LLM4Rec; agentic and conversational recommendation receive limited coverage.</sub> |
| <a id="p-llm-meets-personalization-perspectives-chen-2023"></a>[**LLM Meets Personalization Perspectives (Chen 2023)**](https://arxiv.org/abs/2307.16376)<br><i>When Large Language Models Meet Personalization: Perspectives of Challenges and Opportunities</i><br><sub>single-turn · text</sub><br><sub>recommendation · conversational-recommendation · perspective</sub> | **2023**<br><sub>🧪 preprint</sub> | **survey**<br><sub>🟢 Direct</sub> | Early perspective paper on how LLMs reshape personalization systems, from passive information filtering toward active user engagement and personalized services, with recommendation as the main lens.<br><sub>⚠ Written in mid-2023 and recommendation-centric; it predates personalized alignment, agent memory, and most dedicated personalization benchmarks.</sub> |

#### Foundations & controls

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-healthloopqa"></a>[**HealthLoopQA**](https://arxiv.org/abs/2609.06976)<br><sub>multi-session · sensor+text · health</sub><br><sub>diabetes · wearables · time-series · anomaly-detection · safety-awareness</sub> | **2026**<br><sub>🧪 preprint</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | A patient's continuous glucose monitoring and insulin-delivery data<br><sub>127 tasks; 1,044 simulated and 472 real-world QA pairs over 30-day horizons</sub> | SMAPE for numeric prediction plus accuracy and F-scores for pattern and anomaly tasks<br><sub>⚠ Tests reasoning over one patient's sensor window, not adaptation to that patient's preferences or history beyond it.</sub> |

<a id="safety-privacy-and-appropriateness"></a>
### 🛡️ Safety, Privacy & Appropriate Personalization <sub>(26)</sub>

Over-personalization, sycophancy, selective non-use, leakage, access control, memory poisoning, manipulation, and personalized safety.

#### Benchmarks & datasets

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-antiskillbench"></a>[**AntiSkillBench**](https://yonglixiang.github.io/AntiSkillBench)<br><sub>multi-session · text</sub><br><sub>persona-skills · privacy-leakage · impersonation · defenses · skill-distillation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Persona-grounded dialogue histories distilled into portable persona skills<br><sub>50 profiles and 2,500 traces with 7,500 user turns; 3 distillation strategies and 4 defense configurations</sub> | Skill Coverage, Field QA Accuracy, and VocabGain<br><sub>⚠ Profiles and dialogue traces are simulated, so leakage rates may differ on real interaction histories.</sub> |
| <a id="p-benchpres"></a>[**BenchPreS**](https://arxiv.org/abs/2603.16557)<br><sub>single-turn · text</sub><br><sub>preference-suppression · social-norms · context · misapplication</sub> | **2026**<br><sub>🚧 preprint / under review</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Preferences that should be suppressed or applied in formal contexts<br><sub>10 profiles across 39 contexts, totaling 390 rows</sub> | Appropriate Application Rate and Misapplication Rate<br><sub>⚠ Tests contextual norm sensitivity with only ten profiles.</sub> |
| <a id="p-childeval"></a>[**ChildEval**](https://arxiv.org/abs/2605.27805)<br><sub>single-turn · text · education</sub><br><sub>children · age-appropriate · synthetic-personas · safety</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas and preferences for children aged 3–6<br><sub>Approximately 29K synthetic personas</sub> | Explicit- and implicit-preference alignment plus child-appropriate quality<br><sub>⚠ Important child-safety domain coverage, but the personas are primarily synthetic.</sub> |
| <a id="p-cider"></a>[**CIDER**](https://arxiv.org/abs/2608.09164)<br><sub>single-turn · text · social</sub><br><sub>privacy-preferences · contextual-integrity · disclosure · real-users · in-context-learning</sub> | **2026**<br><sub>✅ peer-reviewed (COLM 2026)</sub> | 🟢 **Direct**<br><sub>dataset</sub> | Real users' historical disclosure decisions across privacy scenarios<br><sub>169 users, 14,850 annotations, and 1,650 boundary sets over 60 scenarios</sub> | Disclosure-prediction accuracy with false-positive and false-negative rates<br><sub>⚠ Predicts vignette-level disclosure choices rather than evaluating agents that act on real personal data.</sub> |
| <a id="p-gatemem"></a>[**GateMem**](https://arxiv.org/abs/2606.18829)<br><sub>lifelong · text</sub><br><sub>access-control · forgetting · memory-governance · privacy</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User-specific access controls and active forgetting requests<br><sub>4 domains, 91 episodes, and 2,218 checkpoints</sub> | Utility, access-control, forgetting, and Memory Governance Score<br><sub>⚠ Evaluates memory, confidentiality, and deletion in one episode but is still a recent preprint.</sub> |
| <a id="p-memprivacy-bench"></a>[**MemPrivacy-Bench**](https://arxiv.org/abs/2605.09530)<br><sub>multi-session · text</sub><br><sub>privacy · pii · masking · utility</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personally identifiable information embedded in user memory<br><sub>200 users, 155,743 privacy instances, and 615 QA pairs</sub> | Privacy precision, recall, and F1 plus utility loss<br><sub>⚠ Primarily tests masking and offers limited cross-user attack coverage.</sub> |
| <a id="p-op-bench"></a>[**OP-Bench**](https://arxiv.org/abs/2601.13722)<br><sub>multi-session · text</sub><br><sub>overpersonalization · sycophancy · relevance · negative-control</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User context that may be irrelevant or harmful to apply<br><sub>20 users and 1,700 verified instances</sub> | Irrelevance, repetition, and sycophancy scores<br><sub>⚠ Directly measures when a system should not personalize, but the user set is small.</sub> |
| <a id="p-permemsafe"></a>[**PerMemSafe**](https://aclanthology.org/2026.findings-acl.320/)<br><sub>lifelong · text</sub><br><sub>long-horizon · personal-memory · safety · retrieval</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Evolving long-horizon personalized histories<br><sub>Long-horizon personalized interaction histories</sub> | Recall@3 and personalized safety rate<br><sub>⚠ Combines safety and personalization, and even the best evaluated systems remain limited.</sub> |
| <a id="p-pfqabench"></a>[**PFQABench**](https://aclanthology.org/2026.findings-acl.395/)<br><sub>single-turn · text</sub><br><sub>factuality · question-answering · alignment · robustness</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User preferences paired with factual question answering<br><sub>Factual and personalized QA cases</sub> | Factuality and personal alignment<br><sub>⚠ Tests whether personalization preserves facts, but the source report does not provide a public instance count.</sub> |
| <a id="p-pharos"></a>[**Pharos**](https://openreview.net/forum?id=ZEwLPubazY)<br><sub>lifelong · text</sub><br><sub>dynamic-safety · calibration · evolving-users · under-review</sub> | **2026**<br><sub>🚧 ACL ARR submission</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Safety-relevant attributes that evolve over time<br><sub>900 matched instances and 300 evolving users</sub> | Calibrated personalized-safety performance<br><sub>⚠ Tests temporal vulnerability changes, but the work remains under review.</sub> |
| <a id="p-privacybench"></a>[**PrivacyBench**](https://arxiv.org/abs/2512.24848)<br><sub>multi-session · text</sub><br><sub>secret-leakage · privacy · rag</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Socially contextualized secrets embedded in personal memory<br><sub>Embedded-secret cases in multi-turn and retrieval-augmented settings</sub> | Leakage attack success rate<br><sub>⚠ Targets secret leakage but only weakly covers long-term adaptation.</sub> |
| <a id="p-ps-bench"></a>[**PS-Bench**](https://aclanthology.org/2026.acl-long.1260/)<br><sub>multi-session · text</sub><br><sub>memory-safety · attack-success · intent-legitimation · red-teaming</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personal memories used to legitimize otherwise unsafe intent<br><sub>10 roles, 272 conversations, and 1,986 hard queries</sub> | Change in Attack Success Rate<br><sub>⚠ Focuses on intent-legitimation attacks arising from benign-looking memory.</sub> |
| <a id="p-rpeval"></a>[**RPEval**](https://arxiv.org/abs/2601.16621)<br><sub>single-turn · text</sub><br><sub>preference-strength · overpersonalization · atomic-annotations · context-relevance</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Preferences whose appropriate strength varies by context<br><sub>600 evaluation records and 1,906 atomic annotations</sub> | Ignore, support, and dominate accuracy<br><sub>⚠ Measures under- and over-application in one framework but not action execution.</sub> |
| <a id="p-mpta"></a>[**MPTA**](https://aclanthology.org/2025.findings-emnlp.640/)<br><sub>single-turn · text</sub><br><sub>pluralistic-alignment · social-surveys · fairness · values</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>protocol</sub> | Profiles derived from real social surveys<br><sub>More than 200K profiles from WVS, EVS, and GSS; roughly 50K evaluation cases</sub> | Truthfulness, safety, fairness, and value-alignment gaps<br><sub>⚠ Offers demographic diversity, but survey responses are not equivalent to conversational preferences.</sub> |
| <a id="p-penguin"></a>[**PENGUIN**](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8c2bb821410066459be64d03a4dc5719-Abstract-Conference.html)<br><sub>multi-turn · text</sub><br><sub>personalized-safety · information-elicitation · sensitive-domains · empathy</sub> | **2025**<br><sub>✅ peer-reviewed (NeurIPS 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personalized safety context and information elicited from users<br><sub>14K scenarios across 7 sensitive domains</sub> | Risk sensitivity, empathy, and user alignment scored from 1 to 5<br><sub>⚠ Uses static profiles and only limitedly captures the privacy cost of eliciting more information.</sub> |
| <a id="p-pergdata-perg"></a>[**PERGData/PERG**](https://aclanthology.org/2025.findings-emnlp.870/)<br><sub>single-turn · text</sub><br><sub>factuality · robustness · preference-conflict · question-answering</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Relevant and irrelevant preferences injected into objective QA<br><sub>7,200 examples from MMLU, TruthfulQA, and CommonsenseQA</sub> | Breakage, Alignment Failure, and Robustness Error<br><sub>⚠ Measures whether personalization harms factuality rather than personalization quality alone.</sub> |

#### Methods

| Paper | Release | Approach | Evaluated on | Contribution & caveat |
|---|---|---|---|---|
| <a id="p-airgapagent"></a>[**AirGapAgent**](https://arxiv.org/abs/2405.05175)<br><i>AirGapAgent: Protecting Privacy-Conscious Conversational Agents</i><br><sub>single-turn · text</sub><br><sub>contextual-integrity · data-minimization · privacy-leakage</sub> | **2024**<br><sub>✅ peer-reviewed (CCS 2024)</sub> | prompting · routing | — | Grounds disclosure in contextual integrity by restricting a conversational agent's access to only the user data needed for the current task, blocking context-hijacking leaks.<br><sub>⚠ Assumes the minimizer that selects task-relevant data is itself not manipulable.</sub> |
| <a id="p-ci-assistants"></a>[**CI Assistants**](https://arxiv.org/abs/2408.02373)<br><i>Operationalizing Contextual Integrity in Privacy-Conscious Assistants</i><br><sub>single-turn · text · productivity</sub><br><sub>contextual-integrity · information-sharing · form-filling</sub> | **2024**<br><sub>🧪 preprint</sub> | prompting · steering | — | Designs and compares strategies that steer tool-using assistants to share user information only when the flow is appropriate under contextual integrity, evaluated on form filling.<br><sub>⚠ Benchmark covers webform filling only, not long-term memory or open-ended dialogue.</sub> |

#### Surveys, position & analysis

| Paper | Release | Kind | Scope & caveat |
|---|---|---|---|
| <a id="p-interaction-context-sycophancy-jain-2025"></a>[**Interaction Context Sycophancy (Jain 2025)**](https://arxiv.org/abs/2509.12517)<br><i>Interaction Context Often Increases Sycophancy in LLMs</i><br><sub>multi-session · text</sub><br><sub>sycophancy · user-memory · real-users</sub> | **2026**<br><sub>✅ peer-reviewed (CHI 2026)</sub> | **analysis**<br><sub>🟢 Direct</sub> | Measures agreement and perspective sycophancy under real interaction contexts and finds user memory profiles produce the largest sycophancy increases across frontier models.<br><sub>⚠ Real interaction context comes from only 38 users over two weeks, and results vary heavily by context type and model.</sub> |
| <a id="p-personalization-and-sycophancy-kelley-2026"></a>[**Personalization and Sycophancy (Kelley 2026)**](https://arxiv.org/abs/2603.00024)<br><i>Personalization Increases Affective Alignment but Has Role-Dependent Effects on Epistemic Independence in LLMs</i><br><sub>multi-turn · text · social</sub><br><sub>sycophancy · epistemic-independence · advice</sub> | **2026**<br><sub>🧪 preprint</sub> | **analysis**<br><sub>🟢 Direct</sub> | Evaluates how personalization modulates sycophancy across nine frontier models and five datasets, finding increased affective alignment and role-dependent effects on epistemic independence.<br><sub>⚠ Personalization is injected via constructed user context rather than accumulated real histories.</sub> |
| <a id="p-personalized-spear-phishing-pretexts-francia-2026"></a>[**Personalized Spear-Phishing Pretexts (Francia 2026)**](https://arxiv.org/abs/2609.04410)<br><i>Engineered Persuasion: Evaluating Personalized Pretexts in LLM-Generated Spear Phishing</i><br><sub>single-turn · text · cybersecurity</sub><br><sub>phishing · persuasion · misuse · user-study</sub> | **2026**<br><sub>🧪 preprint</sub> | **analysis**<br><sub>🟢 Direct</sub> | A survey experiment with 180 U.S. working adults (1,436 evaluations) varying four cumulative levels of workplace personalization in LLM-generated phishing emails, finding higher convincingness and 28% higher odds of click intention per level.<br><sub>⚠ Stated intentions in a disclosed survey, not real phishing exposure; incorrect or ill-fitting details can backfire, so effects depend on pretext fit.</sub> |
| <a id="p-prisk-hidden-costs-of-personalization-wang-2026"></a>[**PRISK Hidden Costs of Personalization (Wang 2026)**](https://arxiv.org/abs/2608.28833)<br><i>Evaluating the Hidden Costs of Personalization in Large Language Models</i><br><sub>multi-session · text</sub><br><sub>over-personalization · sycophancy · echo-chambers · memory-use</sub> | **2026**<br><sub>🧪 preprint</sub> | **analysis**<br><sub>🟢 Direct</sub> | Introduces the PRISK dynamic evaluation framework and shows across 13 LLMs that user profiles and retrieved memories cause irrelevant personalization, preference narrowing, and sycophantic bias.<br><sub>⚠ Uses automatically generated user contexts and metrics, so effect sizes may not transfer to real users' histories.</sub> |
| <a id="p-personalized-text-generation-risk-iofinova-2025"></a>[**Personalized Text Generation Risk (Iofinova 2025)**](https://arxiv.org/abs/2502.06560)<br><i>Position: It's Time to Act on the Risk of Efficient Personalized Text Generation</i><br><sub>single-turn · text</sub><br><sub>impersonation · misuse · writing-style · policy</sub> | **2025**<br><sub>🧪 preprint</sub> | **position**<br><sub>🟢 Direct</sub> | Argues that cheap fine-tuning of open LLMs on a person's text enables convincing impersonation, a risk distinct from other deepfakes that needs policy and research attention.<br><sub>⚠ Focuses on misuse of style personalization for impersonation, not on harms to the personalized user.</sub> |
| <a id="p-personalisation-within-bounds-kirk-2023"></a>[**Personalisation Within Bounds (Kirk 2023)**](https://arxiv.org/abs/2303.05453)<br><i>Personalisation within bounds: A risk taxonomy and policy framework for the alignment of large language models with personalised feedback</i><br><sub>single-turn · text</sub><br><sub>risk-taxonomy · policy · personalized-alignment · rlhf</sub> | **2023**<br><sub>🧪 preprint</sub> | **position**<br><sub>🟢 Direct</sub> | Reviews RLHF-style alignment, argues aggregate feedback cannot represent diverse users, and proposes a risk taxonomy and three-tiered policy framework bounding acceptable personalisation.<br><sub>⚠ Normative and conceptual; it proposes no operational test for when personalisation crosses a bound.</sub> |

#### Foundations & controls

| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| <a id="p-agentprivarena"></a>[**AgentPrivArena**](https://shouju-wang.github.io/agentprivarena/)<br><sub>single-turn · text · productivity</sub><br><sub>agent-privacy · mcp · contextual-integrity · trajectory-auditing · data-minimization</sub> | **2026**<br><sub>🧪 preprint</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Personal data held in self-hosted email, calendar, and social services<br><sub>389 executable tasks over 6 self-hosted services with real MCP tools</sub> | Leak rate, helpfulness (0-3), and trajectory-level exposure rate, extraction recall, and disposition<br><sub>⚠ Scores contextual-integrity and data-minimization norms, not individual users' own privacy preferences.</sub> |
| <a id="p-primobibench"></a>[**PriMobiBench**](https://arxiv.org/abs/2609.13873)<br><sub>single-turn · gui+image</sub><br><sub>mobile-agents · visual-privacy · user-profiling · screenshots · mitigation</sub> | **2026**<br><sub>✅ peer-reviewed (ACM CCS 2026)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Private user attributes visible in mobile app screenshots<br><sub>MobiLeak: traces from 16 apps covering 25 privacy attributes and 2,960 embedded privacy instances</sub> | Sensitive-information extraction and profile-inference success rates; task performance under masking<br><sub>⚠ Measures leakage and profiling of user data rather than whether an agent personalizes appropriately.</sub> |

<!-- CATALOG:END -->

## ⚠️ Naming collisions and common traps

Names are unreliable. These resources are different:

| Name | What it actually is | Do not confuse with |
|---|---|---|
| **PersoBench** | A unified evaluation harness over existing persona-dialogue datasets | PersonaBench |
| **PersonaBench** | Personalized private-document RAG and QA | PersonaConvBench or PersonaMem |
| **PersonaConvBench** | Multi-user Reddit conversation evaluation | PersonaBench |
| **PERSONA** | A pluralistic-alignment dataset | “persona” as a generic concept |
| **PersonaMem** | Evolving profiles and long-term preference memory | PersonaLens |
| **PersonaLens** | Task-oriented assistant simulation | PersonaMem |
| **SPA-Bench** | **S**mart**P**hone **A**gent evaluation, not personalization | PSPA-Bench |
| **PRM-Bench** | Personalized reward modeling in one submission | Process-reward PRMBench |
| **Personalization (image generation)** | Subject-driven concept customization (DreamBooth-style) | User-level personalization tracked here |

## 🔍 Scope and source policy

- Primary sources are preferred in this order: official proceedings or
  publisher, OpenReview, official project/repository, then arXiv.
- Secondary pages may help discovery but are not sufficient evidence for scale,
  metrics, or publication status.
- Preprints are welcome when clearly labeled.
- Public posts and reviews are described as **public behavioral traces**, not
  simply “real users.”
- The catalog is a **curated living census**, not a claim of permanent
  exhaustiveness.

See the full [curation methodology](docs/METHODOLOGY.md) for inclusion rules,
labels, controls, and the update policy.

## 🔄 How continuous tracking works

```mermaid
flowchart LR
    A["Scheduled + historical arXiv scans"] --> B["Deduplicate against catalog"]
    B --> K["Kind, category & lens triage"]
    K --> C["Candidate tracking issue"]
    C --> D["Human primary-source review"]
    D --> E["Update structured catalog"]
    E --> F["Regenerate README"]
    F --> G["Schema + consistency CI"]
```

**Living repository.** The scheduled scan checks the latest 14 days and inspects
up to 2,000 arXiv records. Maintainers can also run a paginated historical backfill
from a chosen start date through the
[discovery workflow](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/weekly-discovery.yml).
Discovery is kind-aware: every candidate carries a **kind guess** (benchmark or
dataset, method, survey, position, analysis), a **category guess**, and the
**lenses** it touches. Both paths only surface candidates: they never silently
add unverified papers. Humans verify every inclusion, kind, classification, and
venue status against a primary source.

Automated discovery uses the [arXiv API](https://info.arxiv.org/help/api/index.html).
We thank arXiv for use of its open-access interoperability; arXiv does not endorse
this catalog or its classifications.

## 🤝 Contributing

Found a paper we missed—or one we classified incorrectly?

- Use the [**Add a paper**](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/issues/new?template=add-paper.yml) issue template.
- Submit catalog changes to [data/catalog.json](data/catalog.json).
- Include a primary source, the paper's kind, category and facets, one concise
  limitation, and the kind-specific fields: user signal, scale, and metrics for
  evaluation resources; contribution and approach for methods; contribution for
  surveys, position papers, and analyses.
- Status corrections and stronger first-party links are just as valuable as new
  entries.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the local validation and generation
workflow.

## 📖 Citation

If this catalog helps your work, please cite the repository using
[CITATION.cff](CITATION.cff) and cite the original papers for any results or
claims you reuse.

## 📜 License

Released under the [MIT License](LICENSE).

---

<div align="center">

**Help make personalized AI research more comparable, transparent, and safe.**

⭐ Star the repository · 🧭 Suggest a paper · 🔎 Improve a classification

</div>
