# Paper Tracker v2 — Design

Date: 2026-10-06
Status: approved for implementation (owner decision: track **all** personalized-AI papers, not only benchmarks)

## 1. Goal

Turn the repository from a benchmark-only catalog into a living tracker of
**personalized LLM / AI-agent research**: benchmarks and datasets, methods,
surveys, position papers, and empirical analyses. Classify every paper with a
trend-aware taxonomy where long-term memory and multimodal personalization are
first-class, and make the arXiv discovery pipeline actually run again.

### Problems this fixes

| Problem (observed 2026-10-06) | Fix |
|---|---|
| Scope is evaluation resources only; no place for methods or surveys | Unified catalog with a `kind` field |
| Weekly discovery failed 10/10 runs since 2026-07-20 (`max_results=100` < 249 records in 14 days → exit 3; arXiv 406 / timeout → exit 2) | Higher default cap, retry with backoff, truncation becomes a warning |
| Discovery filter catches methods only as noise (`evaluation` matches almost every abstract) | Explicit kind classification, system-signal gating, negative signals |
| `multimodal` is only a tag on 5 entries; README mermaid lists a category that does not exist in the schema | `multimodal-personalization` category + modality facet; mermaid generated from code |
| Long-term is split: a `foundation`-only category plus direct longitudinal benchmarks in two other categories | `long-term-memory-and-lifelong-personalization` category + horizon facet + Long-term lens |
| No home for domain-specific personalization (health, finance, education, code, commerce) | `domain` facet + Domain lens; decision-support category |
| Catalog frozen at 2026-07-17 while ~116 benchmark-like papers appeared | Backfill triage adds verified entries |

### Non-goals

- Renaming the GitHub repository (slug stays `awesome-personalized-ai-benchmarks`).
- Automatic insertion of discovered papers into the catalog. Humans still review.
- Image-generation "subject-driven personalization" (DreamBooth-style concept
  customization). It is a naming collision, not user personalization; it is
  documented as a trap and down-weighted in discovery.
- Tracking every citation of a benchmark. `evaluated_on` is a convenience
  cross-reference, not a citation graph.

## 2. Data model

### 2.1 File

`data/catalog.json` replaces `data/benchmarks.json`.

```json
{
  "schema_version": "2.0.0",
  "last_updated": "YYYY-MM-DD",
  "papers": [ ... ]
}
```

### 2.2 Common fields (all kinds)

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | Short handle (`LaMP`, `OPPU`, `PersonalLLM Survey`). Unique, case-insensitive. |
| `title` | string | no | Full paper title. Recommended for `method`, `survey`, `position`, `analysis`. Used for discovery dedup. |
| `year` | int | yes | Archival venue year for peer-reviewed work; first public year otherwise. |
| `kind` | enum | yes | `benchmark`, `dataset`, `protocol`, `hybrid`, `substrate`, `method`, `survey`, `position`, `analysis` |
| `category` | enum | yes | One primary topic (section 3). |
| `relationship` | enum | yes | `direct`, `component`, `foundation`, `adjacent` (unchanged semantics; applies to all kinds, e.g. a generic agent-memory survey is `foundation`). |
| `status` | string | yes | Publication snapshot (`peer-reviewed (ACL 2026)`, `preprint`, `withdrawn ICLR 2026 submission`). |
| `modality` | array of enum | yes, ≥1 | `text`, `image`, `video`, `audio`, `gui`, `embodied`, `sensor` |
| `horizon` | enum | yes | `single-turn`, `multi-turn`, `multi-session`, `lifelong` |
| `domain` | array of enum | yes, ≥1 | `general`, `health`, `education`, `finance`, `code`, `commerce`, `legal`, `social`, `productivity`, `entertainment`, `travel`, `smart-home`, `science`, `customer-service`, `cybersecurity` |
| `caveat` | string | yes | One concrete limitation. |
| `url` | string | yes | `https://` first-party source (proceedings > OpenReview > project page > arXiv). Unique. |
| `arxiv_id` | string | no | `^\d{4}\.\d{4,5}$`. Required in practice whenever the paper is on arXiv and `url` is not the arXiv page. |
| `tags` | array of slug | yes, ≥1 | Lower-level concepts. Facets must **not** be duplicated as tags; the reserved tags `multimodal`, `longitudinal`, `lifelong`, `multi-session`, `cross-session`, `single-turn`, `multi-turn` are rejected (topic tags such as `long-term-memory` or `long-context` remain allowed). |

### 2.3 Kind-specific fields

| Kind group | Required | Optional | Forbidden |
|---|---|---|---|
| Evaluation: `benchmark`, `dataset`, `protocol`, `hybrid`, `substrate` | `user_signal`, `scale`, `metrics` | — | `contribution`, `approach`, `evaluated_on` |
| `method` | `contribution`, `approach` | `evaluated_on` | `user_signal`, `scale`, `metrics` |
| `survey`, `position` | `contribution` | — | `user_signal`, `scale`, `metrics`, `approach`, `evaluated_on` |
| `analysis` | `contribution` | `evaluated_on` | `user_signal`, `scale`, `metrics`, `approach` |

- `contribution`: one sentence, what the paper does or covers.
- `approach`: array of enum, ≥1: `retrieval`, `memory-architecture`, `fine-tuning`, `peft`, `rlhf`, `dpo`, `reward-modeling`, `prompting`, `in-context-learning`, `steering`, `decoding-time`, `user-embedding`, `planning`, `data-synthesis`, `user-simulation`, `routing`, `multi-agent`, `continual-learning`, `reinforcement-learning`, `knowledge-graph`.
- `evaluated_on`: array of strings naming benchmarks. If an item matches a catalog `name` case-insensitively, it must match exactly (validator error otherwise); the renderer links exact matches to the catalog anchor.

### 2.4 Facet semantics

- **modality** — what the user evidence or system input/output consists of. `gui` = screenshots or accessibility trees of app surfaces; `embodied` = robots, smart-home, physical environments; `sensor` = wearables, driving logs, time series.
- **horizon** — the interaction span over which user evidence must be carried. `single-turn`: one request conditioned on a static profile or a snapshot of user-authored content (posts, reviews, documents, purchase logs) with no interaction state carried between requests; `multi-turn`: preferences surface and must be followed within one conversation; `multi-session`: the system must remember and reuse past interactions with the user (prior conversations, sessions, usage logs, agent trajectories) in a later session; `lifelong`: multi-session plus continual change — preference drift, evolving profiles, deletion or stale-memory handling over long timelines. For `survey`, `position`, and `analysis` papers, `horizon` is the longest span that is central to the paper's scope — a memory survey is `multi-session`, a user-simulation survey `multi-turn` — and broad surveys or arguments with no interaction-span focus are `single-turn`.
- **domain** — `general` unless the paper is built for a specific vertical.

### 2.5 Derived lenses (not stored)

| Lens | Rule |
|---|---|
| Long-term | `horizon ∈ {multi-session, lifelong}` |
| Multimodal | any of `image`, `video`, `audio`, `embodied`, `sensor` in `modality` (GUI-only agents are not counted; `gui` alone means screenshots of app surfaces) |
| Domain-specific | `domain ≠ ["general"]`, grouped by domain |
| Foundations & controls | `relationship ∈ {foundation, adjacent}` |
| Method approaches | `approach` values, grouped |

## 3. Taxonomy (primary `category`)

Exactly one per paper. Choose by the paper's central object of study, not by its surface.

| Key | Title | Scope | Assignment rule |
|---|---|---|---|
| `preference-elicitation-and-alignment` | 🎯 Preference Discovery & Personalized Alignment | eliciting, inferring, resolving and following preferences; personalized/pluralistic alignment, personalized reward models, preference-following under conflict | Core question is "what does this user want and does the model follow it?" |
| `user-modeling-and-simulation` | 👤 User Modeling, Profiles & Simulation | profile inference, user embeddings, demographic/psychological traits, LLM user simulators and their fidelity | Core object is the *representation* of the user or a simulated user |
| `long-term-memory-and-lifelong-personalization` | 🧠 Long-Term Memory & Lifelong Personalization | memory writing/retrieval/update/forgetting, cross-session consistency, preference drift, lifelong adaptation, generic agent-memory benchmarks (as `foundation`) | Core object is memory or longitudinal state. Former `long-term-memory-foundations` entries move here with `relationship: foundation` |
| `personalized-generation-and-dialogue` | 💬 Personalized Generation & Dialogue | user-conditioned writing, QA, summarization, style, open-domain dialogue, tutoring dialogue; per-user adaptation methods (PEFT per user, steering, decoding) evaluated on generation tasks | Output is text for the user and no other category's object dominates |
| `personalized-tool-use-and-planning` | 🛠️ Personalized Tool Use & Planning | tool selection, argument grounding, API/MCP personalization, personalized plans; generic tool-use substrates as `adjacent` | Agent acts through tools/APIs rather than a GUI |
| `personalized-web-gui-and-embodied-agents` | 🖥️ Web, GUI & Embodied Agents | browser, mobile, desktop, cross-app, smart-home and robot agents conditioned on the user; generic GUI substrates as `adjacent` | Agent perceives/acts on a GUI or physical environment |
| `proactive-and-long-horizon-agents` | ⏳ Proactive & Long-Horizon Agents | proactivity, when-to-intervene, stateful workspace agents, routines, hidden intent, evolving tasks across sessions | Agent must *initiate* or persist across tasks; if memory itself is the object, use the memory category instead |
| `multimodal-personalization` | 🖼️ Multimodal Personalization | personalized VLM/MLLM assistants, visual preference, image/video/audio-grounded user memory, egocentric assistants, personalized generation in non-text modalities for a *user* | A non-text modality is the paper's distinguishing contribution (not just screenshots in a GUI agent) |
| `recommendation-search-and-decision-support` | 🔎 Recommendation, Search & Decision Support | LLM-based recommendation, personalized search/deep research, shopping assistants, financial/clinical/legal decision support for a specific user | Output is a ranked choice, report, or decision rather than free-form dialogue |
| `safety-privacy-and-appropriateness` | 🛡️ Safety, Privacy & Appropriate Personalization | over-personalization, sycophancy, selective non-use, leakage, access control, memory poisoning, manipulation/persuasion, personalized safety | Core question is whether personalization should happen or is harmful |

Removed categories: `language-generation` (→ generation-and-dialogue), `user-modeling-and-personal-memory` (split into user-modeling vs memory), `tool-use-and-planning`, `web-and-gui-agents` (renamed), `personalized-recommendation-and-research` (renamed/widened), `long-term-memory-foundations` (→ memory, `foundation`), `adjacent-agent-evaluation` (→ topical agent category, `adjacent`).

Mermaid taxonomy in the README is **generated** by the renderer from the category table and the lens list, so documentation cannot drift from the schema again.

## 4. README rendering

`scripts/render_readme.py` owns four marker-bounded regions:

1. `STATS` — `Snapshot: date. N papers: X evaluation resources (a direct/component · b foundation · c adjacent), Y methods, Z surveys & position papers, W analyses.`
2. `TAXONOMY` — generated mermaid: root → 10 categories; a second cluster listing the four lenses.
3. `LENSES` — one `<details>` per lens with a compact table `Paper | Kind | Category | Year | Relationship`; Domain lens has one sub-table per domain; Approaches lens lists methods per approach.
4. `CATALOG` — category index table (`Category | Benchmarks & datasets | Methods | Surveys & analyses | Total`), then per category:
   - heading, description
   - **Benchmarks & datasets** table (direct/component evaluation kinds): `Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat`
   - **Methods** table: `Paper | Release | Approach | Evaluated on | Contribution & caveat`
   - **Surveys, position & analysis** table: `Paper | Release | Kind | Scope & caveat`
   - **Foundations & controls** table (foundation/adjacent evaluation kinds), same columns as benchmarks
   - sub-tables render only when non-empty.
   - Name cell: `[**name**](url)<br><sub>horizon · modality(ies) · domain(s unless general)</sub><br><sub>tags</sub>`; if `title` exists, it is shown as a tooltip-free second line only for non-evaluation kinds.

Static README text (outside regions) is updated by hand: title → "✨ Awesome Personalized AI" with subtitle "Benchmarks · Methods · Surveys"; "How to read" gains kind and facet tables; naming-collision table gains the subject-driven image-personalization trap; continuous-tracking section describes kind-aware triage. Starter batteries and the evaluation protocol remain.

## 5. Validation

`scripts/validate_catalog.py` (stdlib only):

- Schema subset gains `allOf`, `if` / `then` (with `properties.<k>.const|enum` in `if`), and `const`.
- Catalog semantics add: kind-specific forbidden fields; `evaluated_on` exact-name consistency; `arxiv_id` must equal the id in `url` when `url` is an arXiv page; reserved facet-duplicate tags are rejected (`multimodal`, `longitudinal`, `lifelong`, `multi-session`, `cross-session`, `single-turn`, `multi-turn`); `title` unique when present.
- Default path `data/catalog.json`; success message counts papers by kind group.

## 6. Discovery pipeline

`scripts/discover_arxiv.py` v2 (stdlib only):

- **Query**: personalization terms AND system terms AND CS categories (`cs.CL cs.AI cs.IR cs.HC cs.LG cs.CV cs.MA cs.CY cs.CR cs.RO`). The implementer measures the 14-day volume live and keeps it below ~1,000 records; the default `--max-results` is 2000, `--page-size` 100.
- **Robustness**: `Accept: application/atom+xml`; 60 s timeout; 3 attempts with 5 s then 15 s backoff on `URLError`, socket timeout, and HTTP 406/429/5xx. Truncation is reported in the Markdown banner and exits 0; `--fail-on-truncation` restores exit code 3.
- **Relevance gate**: ≥1 personalization signal AND ≥1 system signal (LLM, language model, agent, assistant, chatbot, foundation model, VLM, MLLM, multimodal model). Negative signals subtract: `subject-driven`, `text-to-image`, `diffusion`, `concept customization`, `federated`, `personalized pagerank`, `personalized medicine` without LLM terms. Score threshold default 6.
- **Kind classification** `classify_kind(paper) -> Classification(kind, confidence, cues)` in priority order: survey → position → benchmark/dataset → analysis → method (rules in the implementation plan). Confidence ∈ {high, medium, low} from cue strength.
- **Lens detection** `detect_lenses(paper) -> tuple[str, ...]` over `multimodal`, `long-term`, `agent`, `safety-privacy`, and domain cues (`health`, `education`, `finance`, `code`, `commerce`, `legal`).
- **Category suggestion** `suggest_category(paper, kind, lenses) -> str` by keyword map; shown as a guess.
- **Dedup** against `url`/`arxiv_id`, exact `name`, exact `title`, and leading `Name:` pattern.
- **Report**: header (window, candidates, scanned/total, pages, coverage), then `### Benchmarks & datasets (n)`, `### Methods (n)`, `### Surveys, position & analysis (n)`; each item keeps the `- [ ] **[title](url)**` prefix (the tracker chunker depends on it) and adds `Kind guess`, `Category guess`, `Lenses`. `--kinds` filters the report.
- Workflow defaults: `MAX_RESULTS=2000`, `PAGE_SIZE=100`, job timeout 20 min; `--fail-on-truncation` is **not** passed.

## 7. Content

1. **Migration** of the 104 existing entries to v2: `resource_type → kind`, new categories by the rules in section 3, facets inferred from the paper (not only from tags), facet tags removed, `title` added where cheap.
2. **Backfill**: triage the benchmark-like candidates found since 2026-07-17 and add every clearly in-scope evaluation resource with primary-source-verified metadata (target 20–30).
3. **Seed methods** (target ≥30) and **surveys/position/analysis** (target ≥15) spanning every category, each verified against the arXiv abstract page (title, year, authors) and linked to the strongest first-party URL.
4. Every new or migrated record is validated; a fact-check pass re-fetches every new `url`/`arxiv_id` and compares titles.

## 8. Docs and templates

- `CONTRIBUTING.md`, `docs/METHODOLOGY.md`: kinds, facets, new taxonomy with assignment rules, discovery behaviour, validation commands.
- `.github/ISSUE_TEMPLATE/add-paper.yml` replaces `add-benchmark.yml` (kind dropdown drives which fields matter); `config.yml` updated.
- `PULL_REQUEST_TEMPLATE.md`, `validate-catalog.yml` reference `data/catalog.json`.
- `CITATION.cff`: title "Awesome Personalized AI: Benchmarks, Methods, and Surveys", version 2.0.0, date-released = merge date.

## 9. Testing

- Unit tests (stdlib `unittest`) for validator (`allOf/if/then`, kind-specific rules, `evaluated_on`, facet-tag rejection), renderer (synchronized README, sub-table presence, lens rules, mermaid generation), discovery (classification cases per kind, lens detection, negative signals, retry/backoff with a fake fetcher, truncation exit codes, grouped report).
- Repository checks: `python3 scripts/validate_catalog.py`, `python3 scripts/render_readme.py --check`, `python3 -m unittest discover -s tests -v`, plus one live `discover_arxiv.py --lookback-days 14` smoke run.

## 10. Acceptance criteria

- All three repository checks pass; CI workflow file references are consistent.
- Catalog contains the 104 migrated entries plus ≥20 new benchmarks, ≥30 methods, ≥15 surveys/position/analysis, all URL-verified.
- README shows: new title, stats line with kinds, generated taxonomy, four lenses, 10 category sections with kind sub-tables.
- A live 14-day discovery run completes with exit 0 and a grouped report.
- No references to `data/benchmarks.json`, `resource_type`, or removed category keys remain outside git history.
