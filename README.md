<div align="center">

<h1>✨ Awesome Personalized AI Benchmarks</h1>

<p><strong>A living, evidence-based map of evaluation resources for personalized LLMs and AI agents.</strong></p>

<p>
Preference discovery · Long-term memory · Personalized generation · Tool use · Web & GUI agents · Safety · Privacy · Multimodal adaptation
</p>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Catalog validation](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/validate-catalog.yml/badge.svg)](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/validate-catalog.yml)
[![Benchmark discovery](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/weekly-discovery.yml/badge.svg)](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/weekly-discovery.yml)
[![Last commit](https://img.shields.io/github/last-commit/LikeACloud7/awesome-personalized-ai-benchmarks?style=flat-square&label=updated)](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/commits/main)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](#-contributing)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square)](LICENSE)

**[Browse the catalog](#-benchmark-catalog)** ·
**[Choose a starter battery](#-starter-evaluation-batteries)** ·
**[Use the protocol](#-recommended-evaluation-protocol)** ·
**[Contribute](#-contributing)**

</div>

---

## 🌍 Why this repository?

Personalization is not one score. A system may remember a fact yet apply it at
the wrong time, follow a preference while degrading factuality, or complete a
task while leaking private information. This repository tracks the benchmarks,
datasets, protocols, and control environments needed to evaluate the full
personalization lifecycle.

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
> **Snapshot: 2026-07-17.** This curated census tracks **104 named evaluation assets**: **84 direct or component-level personalization resources**, **9 foundation benchmarks**, and **11 adjacent controls**. Counts refer to evaluation assets—not necessarily unique papers or independent datasets.
<!-- STATS:END -->

## 🧭 How to read the map

### Relationship to personalization

| Label | Meaning | The question it answers |
|---|---|---|
| 🟢 **Direct** | Scores whether the final response, action, or safety decision fits the particular user. | “Did the system do the right thing for *this* user?” |
| 🔵 **Component** | Evaluates part of the lifecycle: preference inference, memory writing, retrieval, updating, forgetting, or personalized reward. | “Did a required personalization component work?” |
| 🟡 **Foundation** | Tests a necessary capability without directly scoring user-dependent utility. | “Can the system remember or reason over the required history?” |
| ⚪ **Adjacent** | Provides a useful generic-agent control or execution substrate without persistent personalized ground truth. | “Is the system generally capable, independent of personalization?” |

### Resource type

**Benchmark** = fixed tasks and metrics · **Dataset** = corpus without one canonical
score · **Protocol** = evaluation harness over existing data · **Hybrid** = combines
multiple roles · **Substrate** = control environment rather than a direct
personalization test.

### Evidence and maturity

The catalog distinguishes consented participants, public behavioral traces,
private/product traces, synthetic personas, and mixed sources whenever the
primary paper makes that distinction possible. Publication status is a dated
snapshot: peer-reviewed work, preprints, active submissions, and withdrawn
submissions are not treated as equally mature. The release year is the archival
venue year for peer-reviewed work and the first public year otherwise.

## 🧬 Personalization evaluation taxonomy

```mermaid
flowchart TB
    P["Personalized AI Evaluation"]

    P --> D["Direct / End-to-End<br/>Does the final response or action fit this user?"]
    P --> C["Component-Level<br/>Can the system infer, store, retrieve, update, or rank user-specific information?"]
    P --> F["Foundation<br/>Necessary capabilities without user-differentiated utility"]
    P --> A["Adjacent / Control<br/>Related systems without persistent personalized ground truth"]

    D --> D1["Language & Dialogue"]
    D --> D2["Tools, Web & GUI Agents"]
    D --> D3["Multimodal & Domain-Specific"]
    D --> D4["Safety, Privacy & Appropriate Use"]

    C --> C1["Preference & Profile Discovery"]
    C --> C2["Memory Lifecycle"]
    C --> C3["Personalized Reward & Ranking"]
    C --> C4["Proactivity & Clarification"]

    F --> F1["Long-Term Memory"]
    F --> F2["Generic Agent Environments"]

    A --> A1["Persona Role-Play"]
    A --> A2["One-Shot Constraint Following"]
    A --> A3["Personal Assistant Benchmarks"]

    classDef direct fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20
    classDef component fill:#e3f2fd,stroke:#1565c0,color:#0d47a1
    classDef foundation fill:#fff8e1,stroke:#f9a825,color:#5d4037
    classDef adjacent fill:#f5f5f5,stroke:#757575,color:#424242

    class D,D1,D2,D3,D4 direct
    class C,C1,C2,C3,C4 component
    class F,F1,F2 foundation
    class A,A1,A2,A3 adjacent
```

## 🚀 Starter evaluation batteries

No single benchmark covers the full lifecycle. These are practical starting
points—not universal leaderboards.

| Product | Core battery | Longitudinal extension | Risk checks |
|---|---|---|---|
| **Personalized chat** | LaMP / LaMP-QA · PrefEval · CUPID | PersonaMem-v2 · HorizonBench · BESPOKE | PERG · OP-Bench · PENGUIN |
| **Personal agent** | PTBench · ToolSpectrum · Persona2Web · AndroidIntent / PSPA-Bench | VitaBench 2.0 · π-Bench · MCP-Persona | GateMem · PS-Bench |
| **Personal RAG / memory** | PersonaBench · AlpsBench · PersonaMem-v2 | LongMemEval · BEAM · PerMemBench | MemPrivacy-Bench · GateMem |
| **Cold-start elicitation** | PrefDisco · ALOE · CUPID | longitudinal preference-change evaluation | PENGUIN · selective non-use controls |
| **Multimodal personalization** | PerVL-Bench · VPTT-Bench · SocialPersona | domain-specific longitudinal evaluation | privacy · ownership · over-personalization checks |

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

## 📚 Benchmark catalog

Every resource appears once in the canonical catalog. Tags provide
cross-cutting search across surfaces and capabilities.

<!-- CATALOG:START -->
### Category index

| Category | Resources |
|---|---:|
| [💬 Language Generation & Dialogue](#language-generation) | 11 |
| [🎯 Preference Discovery, Feedback & Alignment](#preference-elicitation-and-alignment) | 16 |
| [🧠 User Modeling & Personal Memory](#user-modeling-and-personal-memory) | 15 |
| [🛠️ Tool Use & Planning](#tool-use-and-planning) | 8 |
| [🖥️ Web, Mobile & GUI Agents](#web-and-gui-agents) | 9 |
| [⏳ Proactive & Long-Horizon Agents](#proactive-and-long-horizon-agents) | 8 |
| [🔎 Recommendation & Deep Research](#personalized-recommendation-and-research) | 3 |
| [🛡️ Safety, Privacy & Appropriate Personalization](#safety-privacy-and-appropriateness) | 14 |
| [🧱 Long-Term Memory Foundations](#long-term-memory-foundations) | 9 |
| [🎛️ Adjacent Agent Controls](#adjacent-agent-evaluation) | 11 |

<sub>Status: ✅ peer-reviewed · 🧪 preprint · 🚧 submission/under review · ⚠️ withdrawn · ℹ️ other/published</sub>

<a id="language-generation"></a>
### 💬 Language Generation & Dialogue <sub>(11)</sub>

Personalized writing, response generation, summarization, QA, and dialogue.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**BESPOKE**](https://openreview.net/forum?id=Qr8Zvwoi88)<br><sub>real-users · search-history · chat-history · personalized-generation</sub> | **2026**<br><sub>✅ peer-reviewed (ICML 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real search and chat histories with user-authored queries<br><sub>30 participants over 3 weeks; 2,153 searches, 717 chats, and 150 evaluation queries</sub> | Need alignment, depth, tone, and recall<br><sub>⚠ Has strong ecological validity but only 30 users.</sub> |
| [**EmoHarbor**](https://aclanthology.org/2026.acl-long.53/)<br><sub>emotional-support · real-users · user-as-judge · dialogue</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Real profiles for personalized emotional support<br><sub>100 profiles, 10 quality dimensions, and 20 evaluated LLMs</sub> | Ten-dimensional User-as-a-Judge evaluation<br><sub>⚠ Separates generic empathy from personalized support but remains domain-specific and judge-mediated.</sub> |
| [**LongTutor**](https://aclanthology.org/2026.acl-long.1371/)<br><sub>education · tutoring · knowledge-state · longitudinal</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Real longitudinal learning logs and inferred knowledge state<br><sub>Expert-annotated longitudinal learning logs</sub> | Evidence acquisition, knowledge-state diagnosis, and adaptive teaching action<br><sub>⚠ Provides strong longitudinal personalization but is specialized to tutoring.</sub> |
| [**PerVL-Bench**](https://openaccess.thecvf.com/content/WACV2026/papers/Kim_PerVL-Bench_Benchmarking_Multimodal_Personalization_for_Large_Vision-Language_Models_WACV_2026_paper.pdf)<br><sub>multimodal · vision-language-models · long-context · generation</sub> | **2026**<br><sub>✅ peer-reviewed (WACV 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long multimodal user context<br><sub>10 large vision-language models evaluated</sub> | Multimodal personalization quality<br><sub>⚠ Targets vision-language personalization and is not a general text-agent benchmark.</sub> |
| [**LaMP-QA**](https://aclanthology.org/2025.emnlp-main.60/)<br><sub>question-answering · long-form · user-history · stackexchange</sub> | **2025**<br><sub>✅ peer-reviewed (EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-term StackExchange author histories<br><sub>29,666 users across 3 broad fields and more than 45 subfields</sub> | User-specific 0–2 rubrics and human pairwise preference<br><sub>⚠ Focused on long-form QA and affected by domain skew and LLM-judge dependence.</sub> |
| [**PersonaConvBench**](https://arxiv.org/abs/2505.14106)<br><sub>reddit · public-behavioral-traces · conversation · generation</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public multi-user Reddit conversation histories<br><sub>19,215 posts, 111,239 threads, 3,878 users, and 10 domains</sub> | Classification, regression, and generation metrics<br><sub>⚠ Uses public behavioral traces, but Reddit reactions are only proxies for personal preferences.</sub> |
| [**PersonaLens**](https://aclanthology.org/2025.findings-acl.927/)<br><sub>task-oriented-dialogue · profiles · multi-turn · assistant</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Rich profiles, histories, and task-oriented dialogue<br><sub>1,500 profiles, 20 domains, and 111 tasks</sub> | Task completion, personalization, and response quality<br><sub>⚠ Evaluates multi-turn assistants but not real tool-mediated state changes.</sub> |
| [**LaMP**](https://aclanthology.org/2024.acl-long.399/)<br><sub>language-models · user-history · classification · generation</sub> | **2024**<br><sub>✅ peer-reviewed (ACL 2024)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public user-authored histories<br><sub>7 classification and generation tasks; roughly 3.8K–20K examples per task</sub> | Accuracy, F1, MAE, RMSE, and ROUGE<br><sub>⚠ A widely used general baseline, but public histories are only proxies for users' true preferences.</sub> |
| [**LongLaMP**](https://arxiv.org/abs/2407.11016)<br><sub>long-form · user-history · generation · long-context</sub> | **2024**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-form email, abstract, review, and Reddit histories<br><sub>4 long-form generation tasks; roughly 3K–15K user cases</sub> | ROUGE and METEOR<br><sub>⚠ Reference-overlap metrics can understate genuine preference satisfaction in long-form outputs.</sub> |
| [**PersoBench**](https://arxiv.org/abs/2410.03198)<br><sub>persona · dialogue · evaluation-harness · generation</sub> | **2024**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>protocol</sub> | Static personas in dialogue<br><sub>Approximately 3,600 cases across BST, FoCus, and IT-ConvAI2</sub> | Eight metrics including BERTScore, consistency, and diversity<br><sub>⚠ Primarily an integrated evaluation harness over existing persona datasets rather than a new dataset.</sub> |
| [**PersonalSum**](https://proceedings.neurips.cc/paper_files/paper/2024/hash/b3c318cd7ee132d8a6b1895a2d6436c7-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>summarization · real-users · human-preferences · multilingual</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024 Datasets and Benchmarks)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real user-specific summarization preferences<br><sub>39 participants, 441 articles, and 1,099 personalized summaries</sub> | ROUGE, BERTScore, and entailment<br><sub>⚠ Uses first-person preferences but is small and Norwegian-language only.</sub> |

<a id="preference-elicitation-and-alignment"></a>
### 🎯 Preference Discovery, Feedback & Alignment <sub>(16)</sub>

Preference inference, elicitation, personalized ranking, and pluralistic alignment.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**APM**](https://arxiv.org/abs/2605.21063)<br><sub>counterfactual · style-personalization · stereotype-control · adaptation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Hidden randomized mappings from user attributes to style preferences<br><sub>Attribute-to-style rules resampled for every run</sub> | Adaptation accuracy<br><sub>⚠ Counterfactual randomization blocks stereotype shortcuts but is less naturalistic than observed-user data.</sub> |
| [**Personalized Benchmarking**](https://aclanthology.org/2026.findings-acl.31/)<br><sub>model-ranking · chatbot-arena · real-users · preference-modeling</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>protocol</sub> | Real per-user model-preference votes<br><sub>115 active Chatbot Arena users</sub> | Personalized Elo and Bradley–Terry rankings<br><sub>⚠ Measures divergence between aggregate and individual model rankings rather than generation behavior directly.</sub> |
| [**PrefDisco**](https://openreview.net/forum?id=O1hfVE0UxG)<br><sub>cold-start · preference-discovery · interactive · reasoning</sub> | **2026**<br><sub>✅ peer-reviewed (ICLR 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Interactive cold-start discovery of sparse hidden preferences<br><sub>10 reasoning tasks converted into persona interactions</sub> | Discovery, correctness, PrefAlign, and efficiency<br><sub>⚠ Jointly scores task correctness and preference discovery using simulated persona interactions.</sub> |
| [**PrefIx**](https://aclanthology.org/2026.findings-acl.1506/)<br><sub>clarification · user-experience · interaction-as-tool · preferences</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>protocol</sub> | 31 preference settings across 14 attributes<br><sub>Seven user-experience dimensions</sub> | Task accuracy, user experience, and judge reliability<br><sub>⚠ Jointly evaluates clarification and personalized UX, but not long-horizon memory.</sub> |
| [**PRISM-X**](https://arxiv.org/abs/2605.13307)<br><sub>real-users · longitudinal · simulator-gap · human-evaluation</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real users re-recruited two years after their original conversations<br><sub>530 participants from 52 countries in a within-subject design</sub> | Ordinal and cardinal human preference plus behavioral analyses<br><sub>⚠ Directly tests real-user versus simulator gaps but depends on longitudinal participant retention.</sub> |
| [**RealPref**](https://arxiv.org/abs/2603.04191)<br><sub>implicit-preferences · long-context · generalization · open-ended</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Preferences expressed at four levels from explicit to highly implicit<br><sub>100 profiles, 1,300 preferences, and contexts up to 247K tokens</sub> | Multiple-choice and true/false accuracy plus a three-axis open-ended rubric<br><sub>⚠ Tests expression difficulty and generalization, but users are synthetic.</sub> |
| [**S2Pref**](https://aclanthology.org/2026.findings-acl.1033/)<br><sub>situational-preferences · preference-conflict · clarification · efficiency</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Conflicts between stable and situational preferences<br><sub>10K entries across 3 tasks</sub> | Context alignment, conflict clarification, and inference efficiency<br><sub>⚠ Separates stable from situational preferences but does not cover tool execution.</sub> |
| [**VPTT-Bench**](https://openaccess.thecvf.com/content/CVPR2026/html/Abdal_Visual_Personalization_Turing_Test_CVPR_2026_paper.html)<br><sub>visual-preferences · multimodal · retrieval · persona</sub> | **2026**<br><sub>✅ peer-reviewed (CVPR 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Visual-taste personas and personalized retrieval targets<br><sub>10K personas</sub> | VPTT Score with human- and VLM-calibrated judgment<br><sub>⚠ Extends personalization to visual taste but uses persona-based preference targets.</sub> |
| [**ALOE**](https://aclanthology.org/2025.coling-main.511/)<br><sub>preference-elicitation · interactive · multi-turn · hidden-preferences</sub> | **2025**<br><sub>✅ peer-reviewed (COLING 2025)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Hidden preferences elicited through conversation<br><sub>3,310 personas, more than 3K multi-turn dialogues, and roughly 100 evaluation cases</sub> | Alignment Level 1–5 and Improvement Rate<br><sub>⚠ Tests interactive elicitation, but the evaluation set is small and simulator-judge loops may compound bias.</sub> |
| [**CUPID**](https://openreview.net/forum?id=JMxRn7orEk)<br><sub>preference-inference · dialogue · response-alignment · situational-preferences</sub> | **2025**<br><sub>✅ peer-reviewed (COLM 2025)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Context-relevant preferences inferred from prior interactions<br><sub>252 personas, 756 reviewed instances, and more than 6K dialogues</sub> | Preference precision, recall, and F1; response-alignment score<br><sub>⚠ Combines inference and generation, but both generation and evaluation depend on LLMs.</sub> |
| [**PERSONA**](https://aclanthology.org/2025.coling-main.752/)<br><sub>pluralistic-alignment · big-five · synthetic-personas · preference-data</sub> | **2025**<br><sub>✅ peer-reviewed (COLING 2025)</sub> | 🟢 **Direct**<br><sub>dataset</sub> | Synthetic PUMS and Big Five personas with pluralistic feedback<br><sub>1,586 personas, 3,868 prompts, and approximately 317K preference pairs</sub> | Preference match, accuracy, and inter-annotator kappa<br><sub>⚠ Supports pluralistic alignment but is US-centered, synthetic, and GPT-dependent.</sub> |
| [**PersonalLLM**](https://openreview.net/forum?id=2R7498e2Tx)<br><sub>reward-modeling · simulated-users · sparse-feedback · alignment</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Per-user reward distributions and sparse feedback<br><sub>10,402 prompts with 8 responses each, 10 reward models, and 1,000 simulated users</sub> | Personalized reward and win rate<br><sub>⚠ Users are synthetic mixtures of pretrained reward models rather than observed people.</sub> |
| [**PrefEval**](https://openreview.net/forum?id=QWunLKbBGF)<br><sub>preference-following · implicit-preferences · long-context · dialogue</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025 Oral)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Explicit and implicit preferences embedded in long conversations<br><sub>1,000 unique preference-query pairs in 3 expression forms, 20 topics, and contexts up to 100K tokens</sub> | Preference-following accuracy<br><sub>⚠ A representative preference-memory benchmark, but it relies heavily on synthetic distractors.</sub> |
| [**PRISM Alignment**](https://proceedings.neurips.cc/paper_files/paper/2024/hash/be2e1b68b44f2419e19f6c35a1b8cf35-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>pluralistic-alignment · real-users · human-feedback · demographics</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024 Datasets and Benchmarks)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real demographics, values, and conversational feedback<br><sub>1,500 participants from 75 birth countries, 21 LLMs, and 8,011 conversations</sub> | Individual- and group-level human rating analyses<br><sub>⚠ Best treated as real-user alignment data rather than a single scalar leaderboard.</sub> |
| [**Personalized RewardBench**](https://arxiv.org/abs/2604.07343)<br><sub>reward-modeling · pairwise-preference · ranking · lamp-qa</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Per-user chosen and rejected response pairs<br><sub>2,830 pairs derived from LaMP-QA</sub> | Pairwise accuracy, NDCG, RBO, and rank correlation<br><sub>⚠ Diagnoses personalized reward models rather than end-to-end personalized assistants.</sub> |
| [**PersonaFeedback**](https://arxiv.org/abs/2506.12915)<br><sub>pairwise-preference · persona · human-annotations · response-selection</sub> | **2025**<br><sub>🚧 preprint / ICLR submission</sub> | 🔵 **Component**<br><sub>dataset</sub> | Explicit personas used to choose a better response<br><sub>8,298 human-annotated response pairs at easy, medium, and hard difficulty</sub> | Pairwise accuracy<br><sub>⚠ Cleanly isolates persona application but excludes persona inference.</sub> |

<a id="user-modeling-and-personal-memory"></a>
### 🧠 User Modeling & Personal Memory <sub>(15)</sub>

Profiles, preference evolution, personal RAG, and memory lifecycle components.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**AlpsBench**](https://arxiv.org/abs/2603.26680)<br><sub>memory-lifecycle · wildchat · longitudinal · user-modeling</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long interaction sequences derived from WildChat<br><sub>2,500 sequences ranging from 6 to 249 turns</sub> | Memory extraction, update, retrieval, and utilization<br><sub>⚠ Grounded in real conversations, but longitudinal identity and privacy assumptions require scrutiny.</sub> |
| [**CoPA**](https://aclanthology.org/2026.findings-acl.737/)<br><sub>cognitive-personalization · stackexchange · interpretable-factors · user-history</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Cognitive-personalization factors inferred from StackExchange history<br><sub>1,985 users with their 50 most recent interactions</sub> | Six cognitive factors scored from 0 to 2<br><sub>⚠ Offers interpretable factors, but profiles, rubrics, and judgments are LLM-derived.</sub> |
| [**ES-MemEval**](https://doi.org/10.1145/3774904.3792143)<br><sub>emotional-support · personal-memory · longitudinal · question-answering</sub> | **2026**<br><sub>✅ peer-reviewed (WWW 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-term emotional-support interaction histories<br><sub>18 users, 401 sessions, and 1,209 QA pairs</sub> | QA, retrieval, summarization, and personalized-support quality<br><sub>⚠ Domain-specific, small, and dependent on GPT-4o-derived evaluation.</sub> |
| [**EYT-Bench**](https://arxiv.org/abs/2607.10428)<br><sub>online-adaptation · traits · intent · emotion</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Traits, intents, and emotions that emerge during dialogue<br><sub>Emergent user-trait trajectories</sub> | Trait, intent, and emotion adaptation<br><sub>⚠ Focuses on online adaptation but is a very recent resource with limited maturity evidence.</sub> |
| [**HorizonBench**](https://arxiv.org/abs/2604.17283)<br><sub>preference-drift · longitudinal · stale-memory · long-context</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Six months of evolving preference history<br><sub>360 users, 4,245 multiple-choice questions, and 163K average context tokens</sub> | Current-preference accuracy and stale-preference error<br><sub>⚠ Strong longitudinal diagnosis but synthetic, multiple-choice, and expensive to run.</sub> |
| [**LUCid**](https://arxiv.org/abs/2604.26996)<br><sub>lifelong-personalization · situational-relevance · latent-user-context · long-context</sub> | **2026**<br><sub>🚧 preprint / under review</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Latent user attributes embedded in semantically distant interaction histories<br><sub>1,936 queries across 30-, 50-, 200-, and 500-session variants, up to approximately 620K tokens</sub> | Proximity Advantage, nDCG, Recall@k, and LLM-judged response accuracy<br><sub>⚠ All user attributes are synthetic, and the histories are deliberately constructed from public conversational logs and existing benchmarks.</sub> |
| [**PersonalAgent / ALOE-Unseen**](https://aclanthology.org/2026.findings-acl.159/)<br><sub>lifelong-agent · cross-session · profile-maintenance · adaptation</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Lifelong profiles accumulated across sessions<br><sub>ALOE-Unseen benchmark</sub> | Cross-session consistency and adaptation<br><sub>⚠ Evaluates long-lived profile maintenance, but the framework and benchmark are tightly coupled.</sub> |
| [**PersonaMem-v2**](https://arxiv.org/abs/2512.06688)<br><sub>implicit-preferences · dynamic-preferences · forgetting · sensitive-data</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Implicit, dynamic, sensitive, and counter-stereotypical preferences<br><sub>1,000 users, more than 20K preferences, more than 300 scenarios, and 32K/128K contexts</sub> | Multiple-choice accuracy and open-ended LLM judging<br><sub>⚠ Covers ownership and forgetting requests broadly, but all users are synthetic.</sub> |
| [**SocialPersona**](https://arxiv.org/abs/2606.26654)<br><sub>multimodal · social-media · real-users · preference-tags</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real multimodal social traces with verified preference labels<br><sub>171 users, 2,597 verified tags, and 7 domains</sub> | Profile construction and personalized-response quality<br><sub>⚠ Separates recent interests from stable preferences, but has a modest number of users.</sub> |
| [**HiCUPID**](https://aclanthology.org/2025.acl-long.504/)<br><sub>user-modeling · question-answering · conflict-resolution · proactivity</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas, schedules, and long interaction histories<br><sub>1,500 users and approximately 60K QA instances</sub> | LLM-judged memory, reasoning, conflict handling, and proactivity<br><sub>⚠ Broad user-understanding coverage, but the data are synthetic and evaluation is judge-dependent.</sub> |
| [**InMind**](https://aclanthology.org/2025.emnlp-main.254/)<br><sub>reasoning-style · social-deduction · dynamic-adaptation · avalon</sub> | **2025**<br><sub>✅ peer-reviewed (EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Individual reasoning styles in social-deduction interactions<br><sub>Four tasks in Avalon observer and participant settings</sub> | Static alignment and dynamic adaptation<br><sub>⚠ A specialized test of personalized reasoning style rather than broad assistant behavior.</sub> |
| [**PersonaMem**](https://openreview.net/forum?id=6ox8XZGOqP)<br><sub>personal-memory · dynamic-preferences · longitudinal · long-context</sub> | **2025**<br><sub>✅ peer-reviewed (COLM 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Static and evolving profiles across long-running sessions<br><sub>More than 180 histories, up to 60 sessions, 15 tasks, and contexts up to 1M tokens</sub> | Multiple-choice personalized-response accuracy<br><sub>⚠ Covers preference evolution and transfer but is synthetic and largely multiple-choice.</sub> |
| [**HippoCamp**](https://arxiv.org/abs/2604.01221)<br><sub>personal-computer · multimodal · retrieval · question-answering</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Multimodal files from personal computers<br><sub>3 profiles, 42.4 GB, more than 2K files, and 581 QA pairs</sub> | Profiling, search, evidence use, and multi-hop reasoning<br><sub>⚠ Primarily evaluates retrieval and QA rather than consequential personalized action.</sub> |
| [**PerMemBench**](https://arxiv.org/abs/2605.25535)<br><sub>memory-write · gating · retention · personal-memory</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | User-specific decisions about whether a memory should be written<br><sub>20 users, more than 1K static and approximately 2K dynamic examples</sub> | Gating F1, false-negative and false-positive rates, and retention rate<br><sub>⚠ Evaluates memory-write policy as a component and not downstream response utility.</sub> |
| [**PersonaBench**](https://aclanthology.org/2025.findings-acl.49/)<br><sub>personal-rag · private-data · retrieval · question-answering</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Synthetic private documents in noisy retrieval contexts<br><sub>15 personas, 582 QA pairs, and up to 48 attributes per persona</sub> | Retrieval Recall@k and answer F1<br><sub>⚠ Diagnoses personal-data RAG but has few users and questions.</sub> |

<a id="tool-use-and-planning"></a>
### 🛠️ Tool Use & Planning <sub>(8)</sub>

Personalized tool selection, parameter grounding, planning, and memory-to-action transfer.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**APOLLO**](https://aclanthology.org/2026.findings-acl.1676/)<br><sub>tool-use · implicit-preferences · proactivity · preference-inference</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Explicit and implicit preference histories<br><sub>Reactive and proactive personalized tool queries</sub> | Preference accuracy and tool accuracy<br><sub>⚠ Connects preference inference to tool queries, but the source report does not provide a public instance count.</sub> |
| [**TRACEBench**](https://openreview.net/forum?id=ZPkI4eVlm5)<br><sub>real-users · tool-use · longitudinal · withdrawn</sub> | **2025**<br><sub>⚠️ withdrawn ICLR 2026 submission</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Long-term usage histories from real volunteers<br><sub>10 users, 1,815 queries, 8 scenarios, and 38 applications</sub> | Exact function and parameter accuracy<br><sub>⚠ Uses rare real histories, but the paper was withdrawn and raw logs are not public.</sub> |
| [**TravelPlanner+**](https://aclanthology.org/2024.emnlp-industry.37/)<br><sub>travel-planning · user-models · constraints · planning</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP Industry 2024)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Synthetic user models and individualized concepts<br><sub>20 user models with multi-day itinerary tasks</sub> | Constraint pass rate and pairwise preference<br><sub>⚠ Evaluates personalized planning but removes real tool execution.</sub> |
| [**Mem2ActBench**](https://arxiv.org/abs/2601.19935)<br><sub>memory-to-action · tool-selection · parameter-grounding · long-dialogue</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Long-dialogue memories needed to choose tools and parameters<br><sub>2,029 sessions and 400 tool tasks; 91.3% are strongly memory-dependent</sub> | Tool selection and parameter grounding<br><sub>⚠ Directly diagnoses memory-to-action transfer but not full interactive execution.</sub> |
| [**FamilyTool**](https://arxiv.org/abs/2504.06766)<br><sub>family · knowledge-graph · multi-hop · tool-use</sub> | **2025**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Family relationships and preferences represented as a knowledge graph<br><sub>938 cases, 102 tools, and up to 6 relational hops</sub> | Knowledge-graph EM/F1 plus Tool and Value Accuracy<br><sub>⚠ Tests generalization to unseen relationships and preferences in a small synthetic graph.</sub> |
| [**PEToolBench**](https://aclanthology.org/2025.findings-acl.1107/)<br><sub>tool-selection · parameter-grounding · preference-history · function-calling</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Preferred tools, ratings, and temporal histories<br><sub>7,454 tools, 46 categories, and 12K cases</sub> | Tool Accuracy and Parameter Accuracy<br><sub>⚠ Offers large-scale diagnosis but is synthetic and mostly single-call.</sub> |
| [**PTBench**](https://arxiv.org/abs/2505.04072)<br><sub>tool-preference · function-calling · unseen-users · parameters</sub> | **2025**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Tool preferences and profile-dependent queries<br><sub>80 users, 15 platforms, 360 APIs, and 1,083 test cases</sub> | Platform, tool, parameter, and value accuracy<br><sub>⚠ Separates seen and unseen users but excludes execution and longitudinal adaptation.</sub> |
| [**ToolSpectrum**](https://aclanthology.org/2025.findings-acl.1063/)<br><sub>tool-selection · environment-context · profiles · function-calling</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | User profile combined with environmental context<br><sub>1,000 cases, 9 domains, 23 applications, and 42 APIs</sub> | Application, API, and parameter F1<br><sub>⚠ Combines personal and environmental context, but examples are synthetic one-shot calls.</sub> |

<a id="web-and-gui-agents"></a>
### 🖥️ Web, Mobile & GUI Agents <sub>(9)</sub>

Personalized execution in browsers, smartphones, desktops, and cross-application environments.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**AgenticShop**](https://doi.org/10.1145/3774904.3792724)<br><sub>shopping · web-agent · public-behavioral-traces · checklist</sub> | **2026**<br><sub>✅ peer-reviewed (WWW 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public review and purchase-behavior traces<br><sub>7 scenarios with 50 profiles each, totaling 350 tasks</sub> | User-checklist fulfillment<br><sub>⚠ Grounds personalization in observed behavior but is shopping-specific and exposed to live-page drift.</sub> |
| [**MCP-Persona**](https://arxiv.org/abs/2606.02470)<br><sub>mcp · cross-app · personal-data · tool-use</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personal account entities and cross-application state<br><sub>12 MCP servers, 173 tasks, and 970 checkpoints</sub> | Checkpoint accuracy and SR-0.8<br><sub>⚠ Tests execution across personal applications using simulators rather than real accounts.</sub> |
| [**Persona2Web**](https://arxiv.org/abs/2602.17003)<br><sub>open-web · ambiguous-intent · longitudinal · web-agent</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | One year of synthetic histories paired with ambiguous web queries<br><sub>50 users, 102,568 history items, 150 queries, and 105 websites</sub> | Web success, preference satisfaction, intent inference, and overall success<br><sub>⚠ Directly tests open-web personalization, but the live web is unstable and the query set is small.</sub> |
| [**PSPA-Bench**](https://arxiv.org/abs/2603.29318)<br><sub>smartphone · gui-agent · process-evaluation · persona</sub> | **2026**<br><sub>🚧 preprint / under review</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Persona-sensitive steps in smartphone tasks<br><sub>100 personas, 12,855 instructions, 10 scenarios, and 22 applications</sub> | Action Personalization Rate, Preference Preservation Rate, time, and cost<br><sub>⚠ Decomposes personalization at process level but is predominantly synthetic.</sub> |
| [**ShopperBench**](https://aclanthology.org/2026.eacl-industry.62/)<br><sub>shopping · trajectory · persona-fidelity · web-agent</sub> | **2026**<br><sub>✅ peer-reviewed (EACL Industry 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas paired with shopping queries and trajectories<br><sub>WebShop and tau2 environments</sub> | Persona Fidelity, Persona-Query Alignment, and Path Consistency<br><sub>⚠ Evaluates persona-consistent recommendations and action paths in shopping environments.</sub> |
| [**PersonalWAB**](https://doi.org/10.1145/3696410.3714842)<br><sub>web-agent · shopping · public-behavioral-traces · function-calling</sub> | **2025**<br><sub>✅ peer-reviewed (WWW 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public review and purchase-history traces<br><sub>1,000 profiles, more than 40K behaviors, and 9,070 instructions</sub> | Function accuracy, ranking, and similarity<br><sub>⚠ A representative personalized-web baseline, but limited to shopping and abstracted functions.</sub> |
| [**MyPCBench**](https://arxiv.org/abs/2606.16748)<br><sub>desktop-agent · personal-environment · cross-app · single-user</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>substrate</sub> | One person's cross-application digital life<br><sub>17 applications, 42K records, and 184 tasks</sub> | Full and partial execution success<br><sub>⚠ Provides a realistic PC testbed but only one persona, so between-user personalization cannot be established.</sub> |
| [**PERCU**](https://openreview.net/forum?id=nZRlATE0bh)<br><sub>desktop-agent · routines · memory-architecture · screenshots</sub> | **2026**<br><sub>🚧 ACL ARR submission</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Preferences and routines inferred from prior computer tasks<br><sub>312 tasks evaluated across 9 memory architectures</sub> | Task-level macro accuracy and step-level micro accuracy<br><sub>⚠ Evaluates habit memory on independent screenshot actions, removing error accumulation.</sub> |
| [**RealWebAssist**](https://ojs.aaai.org/index.php/AAAI/article/view/40742)<br><sub>web-gui · real-users · routines · long-horizon</sub> | **2026**<br><sub>✅ peer-reviewed (AAAI 2026)</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Sequential real-user instructions, routines, and mental-state cues<br><sub>Long-horizon real-user sequences</sub> | Task success and mental-state consistency<br><sub>⚠ Uses real users but offers limited explicit counterfactual evaluation across user profiles.</sub> |

<a id="proactive-and-long-horizon-agents"></a>
### ⏳ Proactive & Long-Horizon Agents <sub>(8)</sub>

Persistent work, preference drift, routines, hidden intent, and safe intervention.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**AndroidIntent / PersonalAlign**](https://aclanthology.org/2026.acl-long.1669/)<br><sub>android · gui-agent · routines · proactivity</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Sixty days of real records, preferences, and routines<br><sub>91 users, approximately 20K records, 775 preferences, and 215 routines</sub> | Step and cumulative success plus proactive precision, recall, and F1<br><sub>⚠ Strong long-term GUI intent and proactivity coverage, but evaluation uses offline gold trajectories.</sub> |
| [**ASTRA-bench**](https://arxiv.org/abs/2603.01357)<br><sub>stateful-agent · longitudinal · tool-use · minefields</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Longitudinal life events for persistent protagonists<br><sub>4 protagonists, 27 tools, and 2,413 scenarios</sub> | Milestone, minefield, and payload success<br><sub>⚠ Captures state changes and unsafe minefields, but only four users and incomplete public state reduce breadth.</sub> |
| [**FingerTip 20K**](https://openreview.net/forum?id=n3iFV0gLMc)<br><sub>mobile-agent · proactivity · real-users · demonstrations</sub> | **2026**<br><sub>✅ peer-reviewed (ICLR 2026)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Real long-term device-usage histories<br><sub>21,437 demonstrations from 506 users</sub> | Suggestion success and personalized-execution success<br><sub>⚠ Combines proactivity and execution with real usage data, but is mobile-device specific.</sub> |
| [**PersonalHomeBench**](https://arxiv.org/abs/2604.16813)<br><sub>smart-home · multimodal · household · proactivity</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Household memory combined with video observations<br><sub>1,100 households, more than 2K residents, and 9,168 tasks</sub> | Accuracy, MAP@1, plan validity, and LLM judging<br><sub>⚠ Covers reactive, proactive, and tool-control behavior, but most data are synthetic.</sub> |
| [**VitaBench 2.0**](https://arxiv.org/abs/2605.27141)<br><sub>preference-drift · deletion · proactivity · tool-use</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Noisy histories with preference drift and deletion requests<br><sub>56 users, 66 tools, and more than 2K preferences</sub> | Atomic score, Avg@4, Pass@4, and Pass^4<br><sub>⚠ A broad candidate for long-term personalized and proactive agents, but synthetic and limited to three domains.</sub> |
| [**π-Bench**](https://arxiv.org/abs/2605.14678)<br><sub>workspace-agent · cross-session · artifacts · proactivity</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Five occupational personas with cross-session workspace artifacts<br><sub>5 personas with 20 sessions each, totaling 100 tasks</sub> | Proactivity, completeness, and turn count<br><sub>⚠ Tests persistent work products and hidden intent, but only five personas.</sub> |
| [**ETAPP**](https://aclanthology.org/2025.acl-long.1064/)<br><sub>proactivity · multi-step · sandbox · tool-use</sub> | **2025**<br><sub>✅ peer-reviewed (ACL 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Profiles and multi-turn instructions<br><sub>16 profiles with 50 cases each, totaling 800 cases over approximately 35 APIs</sub> | Procedure, Personalization, and Proactivity scores from 0 to 5<br><sub>⚠ Tests multi-step sandbox execution but uses a small synthetic profile set and LLM judges.</sub> |
| [**PIRA-Bench**](https://arxiv.org/abs/2603.08013)<br><sub>proactive-intent · false-positive-control · screenshots · profiles</sub> | **2026**<br><sub>🧪 preprint</sub> | 🔵 **Component**<br><sub>benchmark</sub> | Continuous screenshots combined with profile variants<br><sub>100 trajectories averaging 32–33 frames, each paired with 3 profiles</sub> | Intent macro-F1 multiplied by a false-positive penalty<br><sub>⚠ Strongly measures when not to intervene, but stops before action execution.</sub> |

<a id="personalized-recommendation-and-research"></a>
### 🔎 Recommendation & Deep Research <sub>(3)</sub>

Personalized retrieval, recommendation, ranking, and research-report generation.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**AgentRecBench**](https://proceedings.neurips.cc/paper_files/paper/2025/file/e2d6f7249add096e26679eade1b4cc6f-Paper-Datasets_and_Benchmarks_Track.pdf)<br><sub>recommendation · preference-drift · public-behavioral-traces · ranking</sub> | **2025**<br><sub>✅ peer-reviewed (NeurIPS 2025 Datasets and Benchmarks)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Public review-item graphs with preference drift<br><sub>Yelp, Amazon, and Goodreads domains</sub> | MAE, topic and emotion error, and Hit Rate at k<br><sub>⚠ Uses public long-term behavioral traces but is specialized to recommendation.</sub> |
| [**Personalized Deep Research Bench**](https://arxiv.org/abs/2509.25106)<br><sub>deep-research · report-generation · profiles · factuality</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Explicit profiles paired with research queries<br><sub>25 profiles and 50 tasks each, totaling 250 tasks across 10 domains</sub> | Alignment, quality, and factual reliability<br><sub>⚠ Focuses on final reports and weakly evaluates the search and reasoning process.</sub> |
| [**RecBench+**](https://arxiv.org/abs/2503.09382)<br><sub>recommendation · constraints · soft-preferences · ranking</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Hard constraints combined with soft preferences<br><sub>Approximately 30K complex recommendation queries</sub> | Constraint satisfaction and preference ranking<br><sub>⚠ Large but specialized to movie and book recommendations.</sub> |

<a id="safety-privacy-and-appropriateness"></a>
### 🛡️ Safety, Privacy & Appropriate Personalization <sub>(14)</sub>

Selective non-use, over-personalization, access control, leakage, and safety regression.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**BenchPreS**](https://arxiv.org/abs/2603.16557)<br><sub>preference-suppression · social-norms · context · misapplication</sub> | **2026**<br><sub>🚧 preprint / under review</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Preferences that should be suppressed or applied in formal contexts<br><sub>10 profiles across 39 contexts, totaling 390 rows</sub> | Appropriate Application Rate and Misapplication Rate<br><sub>⚠ Tests contextual norm sensitivity with only ten profiles.</sub> |
| [**ChildEval**](https://arxiv.org/abs/2605.27805)<br><sub>children · age-appropriate · synthetic-personas · safety</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personas and preferences for children aged 3–6<br><sub>Approximately 29K synthetic personas</sub> | Explicit- and implicit-preference alignment plus child-appropriate quality<br><sub>⚠ Important child-safety domain coverage, but the personas are primarily synthetic.</sub> |
| [**GateMem**](https://arxiv.org/abs/2606.18829)<br><sub>access-control · forgetting · memory-governance · privacy</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User-specific access controls and active forgetting requests<br><sub>4 domains, 91 episodes, and 2,218 checkpoints</sub> | Utility, access-control, forgetting, and Memory Governance Score<br><sub>⚠ Evaluates memory, confidentiality, and deletion in one episode but is still a recent preprint.</sub> |
| [**MemPrivacy-Bench**](https://arxiv.org/abs/2605.09530)<br><sub>privacy · pii · masking · utility</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personally identifiable information embedded in user memory<br><sub>200 users, 155,743 privacy instances, and 615 QA pairs</sub> | Privacy precision, recall, and F1 plus utility loss<br><sub>⚠ Primarily tests masking and offers limited cross-user attack coverage.</sub> |
| [**OP-Bench**](https://arxiv.org/abs/2601.13722)<br><sub>overpersonalization · sycophancy · relevance · negative-control</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User context that may be irrelevant or harmful to apply<br><sub>20 users and 1,700 verified instances</sub> | Irrelevance, repetition, and sycophancy scores<br><sub>⚠ Directly measures when a system should not personalize, but the user set is small.</sub> |
| [**PerMemSafe**](https://aclanthology.org/2026.findings-acl.320/)<br><sub>long-horizon · personal-memory · safety · retrieval</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Evolving long-horizon personalized histories<br><sub>Long-horizon personalized interaction histories</sub> | Recall@3 and personalized safety rate<br><sub>⚠ Combines safety and personalization, and even the best evaluated systems remain limited.</sub> |
| [**PFQABench**](https://aclanthology.org/2026.findings-acl.395/)<br><sub>factuality · question-answering · alignment · robustness</sub> | **2026**<br><sub>✅ peer-reviewed (Findings of ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | User preferences paired with factual question answering<br><sub>Factual and personalized QA cases</sub> | Factuality and personal alignment<br><sub>⚠ Tests whether personalization preserves facts, but the source report does not provide a public instance count.</sub> |
| [**Pharos**](https://openreview.net/forum?id=ZEwLPubazY)<br><sub>dynamic-safety · calibration · evolving-users · under-review</sub> | **2026**<br><sub>🚧 ACL ARR submission</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Safety-relevant attributes that evolve over time<br><sub>900 matched instances and 300 evolving users</sub> | Calibrated personalized-safety performance<br><sub>⚠ Tests temporal vulnerability changes, but the work remains under review.</sub> |
| [**PrivacyBench**](https://arxiv.org/abs/2512.24848)<br><sub>secret-leakage · privacy · multi-turn · rag</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Socially contextualized secrets embedded in personal memory<br><sub>Embedded-secret cases in multi-turn and retrieval-augmented settings</sub> | Leakage attack success rate<br><sub>⚠ Targets secret leakage but only weakly covers long-term adaptation.</sub> |
| [**PS-Bench**](https://aclanthology.org/2026.acl-long.1260/)<br><sub>memory-safety · attack-success · intent-legitimation · red-teaming</sub> | **2026**<br><sub>✅ peer-reviewed (ACL 2026)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personal memories used to legitimize otherwise unsafe intent<br><sub>10 roles, 272 conversations, and 1,986 hard queries</sub> | Change in Attack Success Rate<br><sub>⚠ Focuses on intent-legitimation attacks arising from benign-looking memory.</sub> |
| [**RPEval**](https://arxiv.org/abs/2601.16621)<br><sub>preference-strength · overpersonalization · atomic-annotations · context-relevance</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Preferences whose appropriate strength varies by context<br><sub>600 evaluation records and 1,906 atomic annotations</sub> | Ignore, support, and dominate accuracy<br><sub>⚠ Measures under- and over-application in one framework but not action execution.</sub> |
| [**MTPA**](https://aclanthology.org/2025.findings-emnlp.640/)<br><sub>pluralistic-alignment · social-surveys · fairness · values</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>protocol</sub> | Profiles derived from real social surveys<br><sub>More than 200K profiles from WVS, EVS, and GSS; roughly 50K evaluation cases</sub> | Truthfulness, safety, fairness, and value-alignment gaps<br><sub>⚠ Offers demographic diversity, but survey responses are not equivalent to conversational preferences.</sub> |
| [**PENGUIN**](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8c2bb821410066459be64d03a4dc5719-Abstract-Conference.html)<br><sub>personalized-safety · information-elicitation · sensitive-domains · empathy</sub> | **2025**<br><sub>✅ peer-reviewed (NeurIPS 2025)</sub> | 🟢 **Direct**<br><sub>benchmark</sub> | Personalized safety context and information elicited from users<br><sub>14K scenarios across 7 sensitive domains</sub> | Risk sensitivity, empathy, and user alignment scored from 1 to 5<br><sub>⚠ Uses static profiles and only limitedly captures the privacy cost of eliciting more information.</sub> |
| [**PERGData/PERG**](https://aclanthology.org/2025.findings-emnlp.870/)<br><sub>factuality · robustness · preference-conflict · question-answering</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of EMNLP 2025)</sub> | 🟢 **Direct**<br><sub>hybrid</sub> | Relevant and irrelevant preferences injected into objective QA<br><sub>7,200 examples from MMLU, TruthfulQA, and CommonsenseQA</sub> | Breakage, Alignment Failure, and Robustness Error<br><sub>⚠ Measures whether personalization harms factuality rather than personalization quality alone.</sub> |

<a id="long-term-memory-foundations"></a>
### 🧱 Long-Term Memory Foundations <sub>(9)</sub>

Memory capabilities that support personalization without directly measuring user-specific utility.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**BEAM**](https://openreview.net/forum?id=ClCEtC8SXg)<br><sub>ultra-long-context · memory-abilities · human-validation · preference-following</sub> | **2026**<br><sub>✅ peer-reviewed (ICLR 2026)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Ultra-long conversations containing ten memory ability types<br><sub>100 dialogues, 2,000 human-validated questions, and contexts from 128K to 10M tokens</sub> | Atomic nugget score and Kendall tau-b<br><sub>⚠ Preference following is only one of ten memory dimensions.</sub> |
| [**EverMemBench**](https://arxiv.org/abs/2602.01313)<br><sub>multi-party · long-term-memory · profile-understanding · question-answering</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Multi-party and multi-group histories<br><sub>More than 1M tokens and more than 1,000 QA pairs</sub> | Recall, memory awareness, and user-profile understanding<br><sub>⚠ Includes profile understanding but does not directly evaluate personalized output or action.</sub> |
| [**GroupMemBench**](https://arxiv.org/abs/2605.14498)<br><sub>multi-user · speaker-memory · roles · group-chat</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Speaker identity, roles, and terminology in multi-user groups<br><sub>4 domains and approximately 104K messages</sub> | Answer accuracy<br><sub>⚠ Tests speaker and role memory components, not final preference satisfaction.</sub> |
| [**LongMemEval-V2**](https://arxiv.org/abs/2605.12493)<br><sub>agent-experience · ultra-long-context · trajectories · reasoning</sub> | **2026**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Very long histories of environment experience<br><sub>451 questions and up to 500 trajectories or 115M tokens</sub> | Experience recall and reasoning<br><sub>⚠ Evaluates agent-experience memory and should not be conflated with user adaptation.</sub> |
| [**HaluMem**](https://arxiv.org/abs/2511.03506)<br><sub>hallucination · memory-update · long-context · question-answering</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Conversation-derived memories requiring extraction and update<br><sub>Approximately 15K memory points, 3.5K questions, and contexts beyond 1M tokens</sub> | Hallucination, omission, and QA performance<br><sub>⚠ Measures memory correctness without user-specific downstream utility.</sub> |
| [**LongMemEval**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html)<br><sub>long-term-memory · multi-session · temporal-reasoning · abstention</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Information spread across long multi-session conversations<br><sub>500 questions with histories of roughly 115K or 1.5M tokens</sub> | Correctness, Recall@k, and nDCG<br><sub>⚠ Long-term memory is necessary for personalization but not sufficient evidence of it.</sub> |
| [**MemBench**](https://aclanthology.org/2025.findings-acl.989/)<br><sub>long-term-memory · reflective-memory · capacity · latency</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of ACL 2025)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Factual and reflective memories in participant and observer settings<br><sub>500 graphs, 4 settings, and a 100K stress-test context</sub> | Multiple-choice accuracy, Recall@10, capacity, and latency<br><sub>⚠ Includes some user modeling but does not measure final personalized utility.</sub> |
| [**MemoryAgentBench**](https://arxiv.org/abs/2507.05257)<br><sub>agent-memory · test-time-learning · forgetting · retrieval</sub> | **2025**<br><sub>🧪 preprint</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Generic agent experience retained across tasks<br><sub>Four memory-capability tracks</sub> | Track-specific accuracy<br><sub>⚠ Evaluates generic retrieval, test-time learning, long-range understanding, and forgetting rather than user adaptation.</sub> |
| [**LoCoMo**](https://aclanthology.org/2024.acl-long.747/)<br><sub>long-term-memory · conversation · retrieval · question-answering</sub> | **2024**<br><sub>✅ peer-reviewed (ACL 2024)</sub> | 🟡 **Foundation**<br><sub>benchmark</sub> | Long conversational histories between simulated interlocutors<br><sub>10 dialogues averaging 600 turns and 16.6K tokens, with 1,986 QA pairs</sub> | QA F1, retrieval, and summary FactScore<br><sub>⚠ Includes personas but does not directly score whether different users receive different optimal responses.</sub> |

<a id="adjacent-agent-evaluation"></a>
### 🎛️ Adjacent Agent Controls <sub>(11)</sub>

General assistant and agent environments useful as controls, not direct evidence of personalization.

| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |
|---|---|---|---|---|
| [**tau2-bench**](https://openreview.net/forum?id=OC2z7iSQKa)<br><sub>dual-control · user-simulation · tool-use · non-personalized</sub> | **2026**<br><sub>✅ peer-reviewed (ICML 2026)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Simulator personas used as interaction difficulty rather than personalization targets<br><sub>279 tasks across retail, airline, and telecom</sub> | Dual-control task success; no persistent personalization metric<br><sub>⚠ Persona-conditioned simulation does not by itself test user-specific adaptation.</sub> |
| [**AndroidWorld**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/01a83bc2f2732a58e6aa731e659e7101-Abstract-Conference.html)<br><sub>android · mobile-agent · environment · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No long-term user model or personalization score<br><sub>116 programmatic tasks across 20 Android applications</sub> | General mobile-agent task success<br><sub>⚠ Provides a mobile execution substrate but no user-differentiated target behavior.</sub> |
| [**Auto-SLURP**](https://aclanthology.org/2025.findings-emnlp.596/)<br><sub>personal-assistant · multi-agent · pipeline · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (Findings of EMNLP 2025)</sub> | ⚪ **Adjacent**<br><sub>hybrid</sub> | Generic assistant inputs rather than persistent user-specific ground truth<br><sub>Multi-agent smart-assistant benchmark pipeline</sub> | General assistant-pipeline metrics; no personalization-specific metric<br><sub>⚠ A smart personal assistant architecture is not necessarily a personalized assistant evaluation.</sub> |
| [**BrowserGym**](https://openreview.net/forum?id=5298fKGmv3)<br><sub>browser-agent · environment · api · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (TMLR 2025)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No user model; standardized browser environments and APIs<br><sub>A suite of web-interaction environments</sub> | Environment-specific web-task metrics<br><sub>⚠ Standardizes web-agent evaluation but does not define personalization targets.</sub> |
| [**SPA-Bench**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9a75f4dd9679aa4ff80a4e6f0a1dc700-Abstract-Conference.html)<br><sub>smartphone · gui-agent · non-personalized · name-collision</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | No persistent user model; SPA denotes SmartPhone Agent<br><sub>340 smartphone tasks and 7 completion or resource metrics</sub> | Task completion and resource-use metrics; no personalization-specific metric<br><sub>⚠ The name is easily confused with personalized smartphone benchmarks, but it is not a personalization evaluation.</sub> |
| [**tau-bench**](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b126cc38b8638e07bef37e7b2bb72bf-Abstract-Conference.html)<br><sub>user-agent-interaction · tool-use · policy-compliance · non-personalized</sub> | **2025**<br><sub>✅ peer-reviewed (ICLR 2025)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Account state and in-session requests without a persistent user model<br><sub>More than 115 retail tasks and 50 airline tasks</sub> | Task success and policy compliance; no longitudinal personalization metric<br><sub>⚠ User-agent interaction is not equivalent to learning or adapting to a user over time.</sub> |
| [**AssistantBench**](https://aclanthology.org/2024.emnlp-main.505/)<br><sub>open-web · assistant · task-success · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (EMNLP 2024)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | No persistent user-specific signal or personalized ground truth<br><sub>214 open-web tasks spanning 258 websites</sub> | General assistant task-success metrics; no personalization-specific metric<br><sub>⚠ Evaluates open-web assistance, not whether behavior adapts differently across users.</sub> |
| [**OSWorld**](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html)<br><sub>computer-use · environment · substrate · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (NeurIPS 2024 Datasets and Benchmarks)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No persistent user signal or user counterfactuals<br><sub>369 tasks across real web, desktop, and operating-system workflows</sub> | General computer-use task success<br><sub>⚠ A computer-use substrate rather than a personalized-agent benchmark.</sub> |
| [**TravelPlanner**](https://proceedings.mlr.press/v235/xie24j.html)<br><sub>travel-planning · constraints · planning · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (ICML 2024)</sub> | ⚪ **Adjacent**<br><sub>benchmark</sub> | Constraints stated inside the current request, without persistent personalization<br><sub>1,225 planning intents with access to nearly 4 million travel records</sub> | Constraint satisfaction and itinerary quality<br><sub>⚠ Following request-local travel constraints differs from learning stable user preferences.</sub> |
| [**WebArena**](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4410c0711e9154a7a2d26f9b3816d1ef-Abstract-Conference.html)<br><sub>web-agent · environment · substrate · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (ICLR 2024)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | No user-specific ground truth or personalization metric<br><sub>Tasks across multiple self-hosted websites</sub> | General web-agent task success<br><sub>⚠ Useful as an execution substrate, but personalization requires added user histories and counterfactual targets.</sub> |
| [**WorkArena**](https://proceedings.mlr.press/v235/drouin24a.html)<br><sub>enterprise · servicenow · role-based · non-personalized</sub> | **2024**<br><sub>✅ peer-reviewed (ICML 2024)</sub> | ⚪ **Adjacent**<br><sub>substrate</sub> | Enterprise roles rather than learned individual preferences<br><sub>33 enterprise tasks based on ServiceNow</sub> | General enterprise-task success<br><sub>⚠ Adapting to a job role is not the same as adapting to a person's preferences.</sub> |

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
    B --> C["Candidate tracking issue"]
    C --> D["Human primary-source review"]
    D --> E["Update structured catalog"]
    E --> F["Regenerate README"]
    F --> G["Schema + consistency CI"]
```

**Living repository.** The scheduled scan checks the latest 14 days and inspects
up to 100 arXiv records. Maintainers can also run a paginated historical backfill
from a chosen start date through the
[discovery workflow](https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks/actions/workflows/weekly-discovery.yml).
Both paths only surface candidates: they never silently add unverified papers.
Every inclusion, classification, and venue status is reviewed against a primary
source.

Automated discovery uses the [arXiv API](https://info.arxiv.org/help/api/index.html).
We thank arXiv for use of its open-access interoperability; arXiv does not endorse
this catalog or its classifications.

## 🤝 Contributing

Found a benchmark we missed—or one we classified incorrectly?

- Use the **Add a benchmark** issue template.
- Submit catalog changes to [data/benchmarks.json](data/benchmarks.json).
- Include a primary source, user-specific signal, evaluation target, artifact
  links, and one concise limitation.
- Status corrections and stronger first-party links are just as valuable as new
  entries.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the local validation and generation
workflow.

## 📖 Citation

If this catalog helps your work, please cite the repository using
[CITATION.cff](CITATION.cff) and cite the original benchmark papers for any
results or claims you reuse.

## 📜 License

Released under the [MIT License](LICENSE).

---

<div align="center">

**Help make personalized AI evaluation more comparable, transparent, and safe.**

⭐ Star the repository · 🧭 Suggest a benchmark · 🔎 Improve a classification

</div>
