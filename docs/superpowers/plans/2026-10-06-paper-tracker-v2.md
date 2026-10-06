# Paper Tracker v2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.
>
> Spec: `docs/superpowers/specs/2026-10-06-paper-tracker-v2-design.md` (read it first; it is the contract).
> Implementers write the code; this plan fixes files, interfaces, rules, and the test cases that must exist. Do **not** commit — the supervisor reviews the working tree.

**Goal:** Make the repository track all personalized-AI papers (benchmarks, methods, surveys, position papers, analyses) with a trend-aware taxonomy and a discovery pipeline that runs.

**Architecture:** One canonical JSON catalog (`data/catalog.json`) validated by a stdlib JSON-Schema-subset validator, rendered into README regions by a stdlib renderer, and fed by an arXiv discovery script that classifies candidates by kind and lens. Content (migration, backfill, seeds) is produced as JSON by research tasks and merged by the supervisor.

**Tech Stack:** Python 3.10+ standard library only (`json`, `re`, `urllib`, `xml.etree`, `unittest`). GitHub Actions. No third-party packages.

## Global Constraints

- Standard library only; Python ≥ 3.10 (`from __future__ import annotations`, `X | None` unions are fine).
- Catalog path: `data/catalog.json`, top-level keys `schema_version` (`"2.0.0"`), `last_updated`, `papers`.
- Enumerations (copy verbatim from spec §2): `kind`, `category`, `relationship`, `modality`, `horizon`, `domain`, `approach`.
- Reserved tags rejected by the validator: `multimodal`, `longitudinal`, `lifelong`, `multi-session`, `cross-session`, `single-turn`, `multi-turn`.
- Tests: `python3 -m unittest discover -s tests -v` must pass offline (no network in tests).
- Repository checks: `python3 scripts/validate_catalog.py`, `python3 scripts/render_readme.py --check`.
- No commits by implementers. No edits to files owned by another task (see file map).
- `data/benchmarks.json` is deleted only in Task 3 (migration), after which nothing may reference it.

## File map (ownership)

| Task | Creates / modifies | Owner |
|---|---|---|
| 1 | `data/schema.json`, `scripts/validate_catalog.py`, `tests/test_validate_catalog.py` | schema agent |
| 2 | `scripts/discover_arxiv.py`, `tests/test_discover_arxiv.py`, `tests/fixtures/*.xml`, `.github/workflows/weekly-discovery.yml` | discovery agent |
| 3 | `data/catalog.json` (new), delete `data/benchmarks.json` | migration agent |
| 4 | scratchpad `surveys.json` | research agent |
| 5a/5b | scratchpad `methods_a.json`, `methods_b.json` | research agents |
| 6a/6b | scratchpad `benchmarks_a.json`, `benchmarks_b.json` | triage agents |
| 7 | merge into `data/catalog.json`; fact-check | supervisor + fact-check agent |
| 8 | `scripts/render_readme.py`, `tests/test_render_readme.py`, `README.md` | renderer agent |
| 9 | `CONTRIBUTING.md`, `docs/METHODOLOGY.md`, `.github/ISSUE_TEMPLATE/add-paper.yml` (delete `add-benchmark.yml`), `.github/ISSUE_TEMPLATE/config.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/workflows/validate-catalog.yml`, `CITATION.cff` | docs agent |
| 10 | final verification, `.remember/remember.md` | supervisor |

Waves: Tasks 1–6 run in parallel. Task 7 after 1 and 3–6. Task 8 after 1 and 3 (re-render after 7). Task 9 after 1. Task 10 last.

---

### Task 1: Schema v2 and validator

**Files:**
- Modify: `data/schema.json`
- Modify: `scripts/validate_catalog.py`
- Modify: `tests/test_validate_catalog.py`

**Interfaces:**
- Produces: `CatalogValidator(schema: dict).validate(value) -> list[ValidationIssue]`; `validate_paths(catalog_path: Path, schema_path: Path) -> tuple[int, list[ValidationIssue]]` (count = number of papers); CLI `python3 scripts/validate_catalog.py [catalog] [--schema path]` with defaults `data/catalog.json`, `data/schema.json`; exit 0/1/2 as today.
- Produces: `data/schema.json` exactly encoding spec §2 (common fields, enums, kind-specific `required` via `allOf` + `if`/`then`).

- [ ] **Step 1: Write failing validator tests** in `tests/test_validate_catalog.py`. Replace the inline `SCHEMA` with a loader for the real `data/schema.json` (`ROOT / "data" / "schema.json"`) and build fixtures with helper functions `benchmark_record()`, `method_record()`, `survey_record()` returning minimal valid records. Tests to add (each a separate `test_*` method):
  1. valid catalog containing one record of each kind passes with `[]`.
  2. a `method` record missing `approach` → issue message contains `missing required property 'approach'` (if/then path).
  3. a `benchmark` record carrying `contribution` → message contains `not allowed for kind 'benchmark'`.
  4. a `survey` record carrying `evaluated_on` → same forbidden-field message.
  5. tag `multimodal` → message contains `reserved facet tag`.
  6. `evaluated_on: ["lamp"]` when a catalog paper is named `LaMP` → message contains `must match the catalog name exactly ('LaMP')`.
  7. `url: https://arxiv.org/abs/2607.01234` with `arxiv_id: 2607.09999` → message contains `arxiv_id does not match url`.
  8. duplicate `title` (case-insensitive) → message contains `duplicates title`.
  9. existing duplicate-name / duplicate-url / whitespace / pattern tests are kept, retargeted to `papers`.
  10. `validate_paths` returns `(3, [])` for a temp catalog with three papers.
- [ ] **Step 2: Run tests** — `python3 -m unittest tests.test_validate_catalog -v` → FAIL (schema enums / new rules missing).
- [ ] **Step 3: Write `data/schema.json`** per spec §2: `$defs.paper` with `additionalProperties: false`, common `required` list, `properties` for every field incl. `title`, `contribution`, `approach`, `evaluated_on`, `modality`, `horizon`, `domain`; `allOf` with four `if`/`then` blocks (evaluation kinds → `user_signal`,`scale`,`metrics`; `method` → `contribution`,`approach`; `survey`/`position` → `contribution`; `analysis` → `contribution`). Keep `$id`, `title`, `description` updated ("catalog of personalized AI papers").
- [ ] **Step 4: Extend the validator**: in `_validate_node` support `allOf` (validate against each), `if`/`then` (evaluate `if` silently with a throwaway issue list; apply `then` only on match), `const`. In `_validate_catalog_semantics` iterate `catalog["papers"]` and add: kind-group forbidden fields (table in spec §2.3); reserved tags; `evaluated_on` exact-name rule; `arxiv_id`-vs-url rule (regex `arxiv\.org/(abs|pdf)/(\d{4}\.\d{4,5})`); `title` duplicates. Success message: `Catalog validation passed: N papers checked (E evaluation resources, M methods, S surveys/position/analyses).`
- [ ] **Step 5: Run tests** → PASS. Also run `python3 scripts/validate_catalog.py tests/fixtures/sample_catalog.json` only if you created such a fixture; otherwise skip (the real catalog arrives in Task 3).

---

### Task 2: Discovery v2

**Files:**
- Modify: `scripts/discover_arxiv.py`
- Modify: `tests/test_discover_arxiv.py`
- Modify/Create: `tests/fixtures/arxiv_feed*.xml` (add entries covering each kind and a negative-signal paper)
- Modify: `.github/workflows/weekly-discovery.yml`

**Interfaces:**
- Produces (module-level):
  - `@dataclass(frozen=True) class KnownEntries: ids: frozenset[str]; names: frozenset[str]; titles: frozenset[str]`
  - `load_known(catalog_path: Path) -> KnownEntries` reading `papers` (`url`, `arxiv_id`, `name`, `title`).
  - `@dataclass(frozen=True) class Classification: kind: str; confidence: str; cues: tuple[str, ...]` with `kind ∈ {"benchmark","dataset","survey","position","analysis","method"}`, `confidence ∈ {"high","medium","low"}`.
  - `classify_kind(paper: Paper) -> Classification`
  - `detect_lenses(paper: Paper) -> tuple[str, ...]` values from `("multimodal","long-term","agent","safety-privacy","health","education","finance","code","commerce","legal")`.
  - `suggest_category(paper: Paper, kind: str, lenses: tuple[str, ...]) -> str` returning a spec §3 category key.
  - `score_paper(paper) -> tuple[int, tuple[str, ...]]` (relevance only; 0 when gate fails).
  - `Candidate` gains fields `classification: Classification`, `lenses: tuple[str, ...]`, `category_guess: str`.
  - `discover_candidates(papers, known: KnownEntries, cutoff, minimum_score) -> list[Candidate]`
  - `fetch_feed(query, start, max_results, timeout=60, opener=urllib.request.urlopen, sleep_fn=time.sleep) -> bytes` with retry.
  - `render_markdown(candidates, generated_at, cutoff, query, scan_result=None, kinds: tuple[str, ...] | None = None) -> str`
  - CLI: `--max-results` default 2000, `--page-size` 100, `--minimum-score` 6, `--fail-on-truncation`, `--kinds a,b,c`.
- Consumes: catalog shape from Task 1 (only `papers[*].url|arxiv_id|name|title`).

Rules to implement (exact):

- **Signals**: keep `PERSONALIZATION_SIGNALS` (add `"user memory": 4, "user-specific": 3, "user modeling": 3, "lifelong": 2`). Replace `EVALUATION_SIGNALS` role: it is no longer required for the gate. `SYSTEM_SIGNALS` required ≥1: `large language model`, `language model`, `llm`, `agent`, `assistant`, `chatbot`, `foundation model`, `vision-language`, `multimodal model`, `mllm`, `vlm`. `NEGATIVE_SIGNALS` (subtracted): `subject-driven: -6`, `text-to-image: -6`, `diffusion: -4`, `concept customization: -6`, `federated: -5`, `personalized pagerank: -8`, `personalized medicine: -4`. Score = Σ personalization + Σ system + Σ negative (evaluation signals add a small bonus `benchmark 3, dataset 2, testbed 2, leaderboard 2`). Gate: ≥1 personalization and ≥1 system signal, else score 0.
- **Query** (`DEFAULT_QUERY`): personalization clause OR-ing `"personalized"`, `"personalised"`, `"personalization"`, `"personalisation"`, `"user preference"`, `"user preferences"`, `"user profile"`, `"user modeling"`, `"personal agent"`, `"personal assistant"`, `"personal memory"`, `"user memory"`, `"long-term memory"`, `"lifelong"` — AND system clause OR-ing `"language model"`, `"LLM"`, `"LLMs"`, `"agent"`, `"agents"`, `"assistant"`, `"chatbot"`, `"foundation model"`, `"multimodal"` — AND category clause `cat:cs.CL OR cat:cs.AI OR cat:cs.IR OR cat:cs.HC OR cat:cs.LG OR cat:cs.CV OR cat:cs.MA OR cat:cs.CY OR cat:cs.CR OR cat:cs.RO`. Measure live with `--lookback-days 14 --max-results 3000` and record `totalResults` in your final report; if above 1,200, drop `"agent"`/`"agents"` from the system clause and re-measure.
- **classify_kind** priority (case-insensitive; `T` = title, `A` = abstract):
  1. `survey`: T matches `\b(survey|systematic review|literature review|scoping review|overview of|roadmap|tutorial)\b` or A contains `this survey`, `we survey`, `we review the`, `comprehensive review`. confidence high if T matched.
  2. `position`: T starts with `position:` or contains `position paper`, `perspective`, `vision paper`, `call to action`, `rethinking`, `towards a` **and** no benchmark cue; or A contains `we argue`. confidence high if T matched.
  3. `benchmark`/`dataset`: T or A matches `\bbench(mark)?\b`, `testbed`, `leaderboard`, `evaluation suite`, `evaluation framework`, `we (introduce|present|propose|release) [^.]{0,80}\b(benchmark|dataset|corpus|testbed)\b`, `a (new |large-scale )?(benchmark|dataset|corpus) (for|of)`. Kind is `dataset` when `dataset|corpus` matched and `bench` did not. confidence high when T matched, medium when only A.
  4. `analysis`: A matches `we (study|investigate|analy[sz]e|examine|audit|measure|characteri[sz]e)` or `empirical study`, `case study`, and A does **not** match `we (propose|introduce|present) (a|an|our) (novel |new )?(method|framework|approach|model|system|architecture)`. confidence medium.
  5. otherwise `method`, confidence medium if A matches the propose-pattern, low otherwise.
- **detect_lenses** cue lists: `multimodal` ← `multimodal|vision|visual|image|video|audio|speech|egocentric|vlm|mllm`; `long-term` ← `long-term|lifelong|longitudinal|multi-session|cross-session|memory|continual|evolving|drift`; `agent` ← `\bagent|tool|web|gui|mobile|computer-use|browser|smartphone|desktop`; `safety-privacy` ← `privacy|safety|leak|sycophan|manipulat|harm|jailbreak|phishing|pii`; `health` ← `health|medical|clinical|patient|diabetes|mental|therap|wearable`; `education` ← `educat|tutor|learner|student|classroom`; `finance` ← `financ|investment|investor|banking|trading`; `code` ← `\bcode\b|coding|programming|software engineering|developer`; `commerce` ← `shopping|e-commerce|product recommendation|retail|advertis`; `legal` ← `\blegal\b|\blaw\b|regulat|compliance`.
- **suggest_category**: compute keyword hits per category (cue table in code: e.g. `safety-privacy-and-appropriateness` ← safety-privacy lens; `multimodal-personalization` ← multimodal lens without agent lens; `personalized-web-gui-and-embodied-agents` ← `gui|web agent|mobile|smartphone|desktop|browser|smart home|robot`; `personalized-tool-use-and-planning` ← `tool|api|function call|mcp|planning`; `proactive-and-long-horizon-agents` ← `proactiv|intervene|routine|long-horizon|stateful`; `long-term-memory-and-lifelong-personalization` ← long-term lens; `recommendation-search-and-decision-support` ← `recommend|search|shopping|deep research|decision|advis`; `user-modeling-and-simulation` ← `user model|profile|simulat|persona|embedding of users`; `preference-elicitation-and-alignment` ← `preference|elicit|alignment|reward|rlhf|dpo|pluralis`; fallback `personalized-generation-and-dialogue`). Highest count wins; ties resolve in the order listed above.
- **fetch_feed** retry: attempts 3; sleep 5, 15 (then fail on third) via `sleep_fn`; retry on `urllib.error.URLError`, `TimeoutError`, `socket.timeout`, and `HTTPError` with code in `{406, 429} ∪ 500–599`; re-raise others immediately. Headers: `User-Agent` (existing), `Accept: application/atom+xml`.
- **Truncation**: `main` returns 0 when truncated unless `--fail-on-truncation`; the report banner stays; stderr note stays.
- **Report**: header lines as today plus `Kinds: benchmark/dataset n · method n · survey/position/analysis n`. Sections `### Benchmarks & datasets (n)`, `### Methods (n)`, `### Surveys, position & analysis (n)`; item lines: existing four bullets plus `  - Kind guess: {kind} ({confidence}) · Category guess: `{category}` · Lenses: {a, b or "none"}`. `--kinds` filters which groups render (and the candidate count in the header reflects the filtered total).
- **Dedup**: skip when `arxiv_id ∈ known.ids`, `normalize_title(title) ∈ {normalize_title(n) for n in known.names | known.titles}`, or `title_matches_known_name(title, known.names)`.
- **Workflow**: defaults `max_results: "2000"`, `page_size: "100"`; env defaults the same; `timeout-minutes: 20`; description text updated; do not add `--fail-on-truncation`. Keep the tracker script untouched except the intro text mentioning kinds.

- [ ] **Step 1: Extend fixtures** — add to `tests/fixtures/arxiv_feed.xml` (or a new `arxiv_feed_kinds.xml`) six entries: a benchmark ("X-Bench: Benchmarking Personalized …"), a dataset ("… A Dataset of Personal Preferences for LLM assistants"), a survey ("A Survey of Personalized Large Language Models"), a position ("Position: Personal Agents Should …"), an analysis ("Evaluating the Hidden Costs of Personalization in LLMs" with abstract "we study … we measure …"), a method ("OPPU-style … we propose a framework … for personalized LLM agents"), and one negative ("Subject-driven text-to-image personalization with diffusion" — must be filtered). Give each distinct arXiv ids and published dates inside the test window.
- [ ] **Step 2: Write failing tests** in `tests/test_discover_arxiv.py`: `test_classify_kind_<kind>` ×6 (assert kind and confidence), `test_negative_signals_block_subject_driven`, `test_gate_requires_system_signal`, `test_detect_lenses_multimodal_long_term_health`, `test_suggest_category_examples` (≥4 asserts incl. safety and gui agent), `test_load_known_includes_titles`, `test_dedup_by_title`, `test_fetch_feed_retries_on_406_then_succeeds` (fake opener raising `HTTPError(code=406)` once; assert sleep_fn called with 5), `test_fetch_feed_gives_up_after_three_attempts`, `test_fetch_feed_does_not_retry_404`, `test_render_markdown_groups_by_kind`, `test_kinds_filter`, `test_main_truncation_exits_zero_by_default` and `test_main_truncation_exits_three_with_flag` (reuse the capped-page fixture), `test_parse_args_defaults` (2000/100/6). Keep all existing tests, adapting `discover_candidates` calls to `KnownEntries`.
- [ ] **Step 3: Run** `python3 -m unittest tests.test_discover_arxiv -v` → FAIL.
- [ ] **Step 4: Implement** the rules above in `scripts/discover_arxiv.py`; update module docstring.
- [ ] **Step 5: Run tests** → PASS. Then live smoke: `python3 scripts/discover_arxiv.py --lookback-days 14 --max-results 3000 --output /tmp/discovery-smoke.md` (use the scratchpad path given in your prompt instead of `/tmp`); report `Scanned/total`, candidate counts per kind, and the first three titles of each group in your final message.
- [ ] **Step 6: Update the workflow** per the rules; run `python3 -c "import yaml"`-free sanity by eye (no PyYAML available) and `grep -n "max_results\|page_size\|timeout-minutes" .github/workflows/weekly-discovery.yml`.

---

### Task 3: Migrate the existing catalog to v2

**Files:**
- Create: `data/catalog.json`
- Delete: `data/benchmarks.json` (`git rm` is fine; do not commit)

**Interfaces:**
- Consumes: spec §2–3; the old records in `data/benchmarks.json`.
- Produces: `data/catalog.json` with `schema_version "2.0.0"`, `last_updated "2026-10-06"`, 104 migrated papers that pass Task 1's validator.

Rules:
- `resource_type` → `kind` (same value).
- Category remap defaults: `language-generation → personalized-generation-and-dialogue`; `preference-elicitation-and-alignment` unchanged; `tool-use-and-planning → personalized-tool-use-and-planning`; `web-and-gui-agents → personalized-web-gui-and-embodied-agents`; `proactive-and-long-horizon-agents` unchanged; `personalized-recommendation-and-research → recommendation-search-and-decision-support`; `safety-privacy-and-appropriateness` unchanged; `long-term-memory-foundations → long-term-memory-and-lifelong-personalization` (keep `relationship: foundation`); `adjacent-agent-evaluation → personalized-tool-use-and-planning` when the substrate is tool/API-based (τ²-bench-style, TravelPlanner), `personalized-web-gui-and-embodied-agents` when GUI/web/mobile/desktop (OSWorld, AndroidWorld, WebArena-style) — keep `relationship: adjacent`.
- `user-modeling-and-personal-memory` split: entries whose core is memory/longitudinal state (`PersonaMem`, `HorizonBench`, `LUCid`, `AlpsBench`, `PersonalAgent / ALOE-Unseen`, `ES-MemEval`, `PersonaBench`-style personal RAG, `HippoCamp`) → `long-term-memory-and-lifelong-personalization`; entries whose core is profile/trait inference or user simulation → `user-modeling-and-simulation`. Read each record's `user_signal`, `metrics`, `caveat`, and `tags` before deciding; list your decisions in the final message.
- Multimodal override: `PerVL-Bench`, `VPTT-Bench`, `SocialPersona` → `multimodal-personalization`. `PersonalHomeBench` → `personalized-web-gui-and-embodied-agents` with `modality` including `embodied`. `PIRA-Bench`, `PERCU` keep their agent categories with `gui` modality.
- Facets: `modality` default `["text"]`; add `gui` for web/gui/android/smartphone/desktop/screenshots/computer-use tags; `image` for vision/visual/multimodal tags; `embodied` for smart-home/household/robot; `sensor` if wearable/time-series. `horizon`: `lifelong` when tags/caveat mention preference drift, lifelong, evolving users, deletion/stale memory, months-scale timelines; `multi-session` for longitudinal/cross-session/multi-session/long-term-memory/user-history across sessions/personal RAG over histories; `multi-turn` for dialogue/conversation/multi-turn/task-oriented dialogue/interactive agents without cross-session state; else `single-turn`. `domain`: from tags — `shopping→commerce`, `travel-planning→travel`, `education|tutoring|children→education`, `emotional-support|mental→health`, `smart-home|household→smart-home`, `enterprise|servicenow→customer-service`, `social-media|reddit→social`, `avalon|social-deduction→entertainment`, `deep-research→science`? no — `deep-research` stays `general`; default `["general"]`.
- Remove reserved tags (`multimodal`, `longitudinal`, `lifelong`, `multi-session`, `cross-session`, `single-turn`, `multi-turn`); ensure `tags` keeps ≥1 item (add a sensible topic tag if emptied).
- Preserve every other field verbatim (`status`, `url`, `arxiv_id`, `scale`, `metrics`, `caveat`, `year`, `name`).

- [ ] **Step 1:** Write a throwaway script in the scratchpad that performs mechanical parts (rename, remap defaults, facet inference, tag cleanup) and prints a table `name | old category → new category | modality | horizon | domain` for review.
- [ ] **Step 2:** Apply the judgment overrides above by hand in the script's override table; re-run; write `data/catalog.json` with 2-space indentation, `ensure_ascii=False`, trailing newline, papers in the original order.
- [ ] **Step 3:** `git rm data/benchmarks.json` (unstaged deletion is also fine).
- [ ] **Step 4:** `python3 scripts/validate_catalog.py` → passes once Task 1 has landed (if Task 1 is not ready, run `python3 -c "import json; json.load(open('data/catalog.json'))"` and self-check against the spec enums). Paste the review table in your final message.

---

### Task 4: Research surveys, position papers, analyses

**Files:**
- Create: `<scratchpad>/surveys.json` (a JSON array of paper records per spec §2; **not** the catalog file)

**Interfaces:**
- Produces: ≥15 records with `kind ∈ {survey, position, analysis}`, each with `name` (short handle, e.g. `Personalized LLM Survey (Zhang 2024)`), `title`, `year`, `category`, `relationship`, `status`, `modality`, `horizon`, `domain`, `contribution`, `caveat`, `url`, `arxiv_id` (when on arXiv), `tags`.

Coverage targets (one or more each): general personalized-LLM surveys; personalized alignment / pluralistic alignment survey or position; LLM-agent memory surveys (relationship `foundation`); personalized multimodal LLM survey; personalized generation survey; LLM-based recommendation / personal agent-mediated recommendation position; user simulation / LLM-as-user survey; safety/privacy/over-personalization analysis or position; personalization evaluation methodology position; at least two empirical `analysis` papers (e.g. hidden costs of personalization, sycophancy or memory-use audits).

Verification protocol (mandatory per record): open `https://arxiv.org/abs/<id>` (WebFetch) and confirm the exact title, first-author surname, and first-version year; for peer-reviewed status cite the venue only if the arXiv comments, OpenReview page, or proceedings page states it — otherwise `status: "preprint"`. Never invent an id; if you cannot verify a paper, drop it.

- [ ] **Step 1:** Draft the candidate list (title + suspected arXiv id) from your knowledge and `WebSearch`.
- [ ] **Step 2:** Verify each via arXiv abs page; fill records; `horizon`/`modality`/`domain` reflect the survey's scope (e.g. memory surveys → `multi-session`, multimodal survey → `["text","image"]`).
- [ ] **Step 3:** Write the JSON array; `python3 -c "import json;print(len(json.load(open('<path>'))))"`. Final message: a table `name | kind | category | arxiv_id | status`.

---

### Task 5a / 5b: Research methods

**Files:**
- 5a creates `<scratchpad>/methods_a.json`; 5b creates `<scratchpad>/methods_b.json` (JSON arrays per spec §2, `kind: "method"`).

**Interfaces:**
- Produces: ≥15 records each (≥30 total) with `name`, `title`, `year`, `category`, `relationship` (`direct` when the method personalizes outputs; `component` for memory architectures, user embeddings, reward models), `status`, `modality`, `horizon`, `domain`, `contribution`, `approach` (≥1 enum), `evaluated_on` (benchmark handles as they appear in the catalog: `LaMP`, `LongLaMP`, `LoCoMo`, `LongMemEval`, `PrefEval`, `PersonaMem`, … — copy exact spelling from `data/catalog.json` if Task 3 has landed, else from `data/benchmarks.json`), `caveat`, `url`, `arxiv_id`, `tags`.

Coverage split:
- **5a**: long-term memory & lifelong (memory architectures for agents and assistants, memory update/forgetting, personal RAG), preference elicitation & personalized alignment (personalized RLHF/DPO variants, pluralistic alignment via system prompts or modular experts, personalized reward modeling, variational/latent preference learning, decoding-time alignment), user modeling & simulation (user embeddings, profile generation, LLM user simulators), safety/privacy (selective personalization, privacy-preserving memory).
- **5b**: personalized generation & dialogue (per-user PEFT, retrieval-augmented personalization, steering vectors, personalized summarization/writing), multimodal personalization (personalized VLM/MLLM assistants, visual preference learning — exclude DreamBooth-style subject customization), personalized agents (tool-use/planning, web/GUI agents with user profiles, proactive agents), recommendation/search/decision support (LLM-based recommenders, personalized deep research, shopping agents).

Verification protocol identical to Task 4. Prefer the archival proceedings URL when the venue is verifiable; keep `arxiv_id`.

- [ ] **Step 1:** Draft ≥20 candidates per agent; verify; keep the ≥15 best-verified with the widest coverage.
- [ ] **Step 2:** Write the JSON array; final message: table `name | category | approach | evaluated_on | arxiv_id | status`.

---

### Task 6a / 6b: Backfill benchmark triage

**Files:**
- Read: `.discovery-report.md` (repo root; a 2026-07-17→2026-10-06 scan, 704 candidates grouped flat)
- 6a creates `<scratchpad>/benchmarks_a.json`; 6b creates `<scratchpad>/benchmarks_b.json`.

**Interfaces:**
- Produces: evaluation-kind records (`benchmark`, `dataset`, `protocol`, `hybrid`) per spec §2 with `user_signal`, `scale`, `metrics`, `caveat`, `modality`, `horizon`, `domain`, `relationship`, `category`, `status` (`preprint` unless a venue is verifiable), `url` (arXiv abs unless a stronger first-party page exists), `arxiv_id`, `tags`.

Candidate split (by arXiv id; verify each on its abs page and read the abstract — fetch the HTML full text `https://arxiv.org/html/<id>` when `scale` or `metrics` are not in the abstract; if still unavailable, write `scale: "not reported in the abstract"` and say so in `caveat`):
- **6a** (agents, tools, memory): 2609.34930 PDEU-Bench, 2608.02171 Implicit Behavioral Alignment, 2608.10042 UserToolBench, 2609.36488 AdaptArena, 2608.04095 FinPerMA, 2609.09664 PRAGMA, 2609.00921 VIBE-Bench, 2608.05246 LUNAR, 2607.27056 Setoka, 2608.19746 PersonalBench, 2608.10875 VibeLifeBench, 2607.26611 cross-session coding ambiguity, 2607.21635 user-conditioned temporal interventions, 2607.16716 RECON, 2609.24971 DolphinBench, 2608.13921 irreducible memory conflict, 2608.10692 SPIEval, 2608.14132 Act2Intention, 2608.23035 MobilePA-Bench, 2609.38652 AgBench, 2607.16848 scientific memory budgeted restoration, 2608.26180 PACEShop.
- **6b** (multimodal, safety/privacy, domain, dialogue): 2609.32574 CUE-Mem, 2609.37559 APM-Bench, 2609.14473 PuzzleMate, 2608.09164 CIDER, 2610.06454 AgentPrivArena, 2608.03700 persona-skill privacy leakage, 2609.13873 PriMobiBench, 2609.22200 PII-TRACE, 2609.04410 personalized spear-phishing pretexts, 2608.28833 hidden costs of personalization (likely `analysis` — if so, hand it to the supervisor in your message rather than adding it), 2609.17839 cybersecurity assistant personalization, 2609.06976 HealthLoopQA, 2609.07601 ObGynLongBench, 2608.06108 personalized financial agents, 2608.01204 ShiJianBench, 2608.02046 CompanionBench, 2608.13168 attachment-theory companion evaluation, 2608.02520 MedPRESS, 2610.02873 ConvoDrift, 2609.32533 LLMAdBench, 2609.07784 xDailyBench, 2608.27809 LINE personal-memory RAG retrieval, 2609.26175 EADC.

Inclusion test (apply the README threshold): include when user-specific evidence beyond the current request changes the correct output/action/safety decision and the benchmark scores that difference (`direct`), isolates a personalization component (`component`), or is a generic memory benchmark (`foundation`). Exclude generic benchmarks with no user conditioning; list exclusions with one-line reasons.

- [ ] **Step 1:** For each id: fetch, decide include/exclude, draft the record.
- [ ] **Step 2:** Write the JSON array; final message: table `name | arxiv_id | category | relationship | horizon | modality | decision`.

---

### Task 7: Merge, validate, fact-check (supervisor)

**Files:**
- Modify: `data/catalog.json`

- [ ] **Step 1:** Merge `surveys.json`, `methods_a.json`, `methods_b.json`, `benchmarks_a.json`, `benchmarks_b.json` into `papers` (append, keep migration order first), dedupe by `arxiv_id`/`name`, set `last_updated` to today.
- [ ] **Step 2:** `python3 scripts/validate_catalog.py`; fix issues (enum typos, missing facets, `evaluated_on` spelling) or send targeted fix requests back to the owning agent.
- [ ] **Step 3:** Dispatch a fact-check agent: for every paper added today, fetch the `url` (and `https://arxiv.org/abs/<arxiv_id>` when present), confirm the title/year match; report mismatches as a table. Fix or drop mismatches.

---

### Task 8: Renderer v2 and README

**Files:**
- Modify: `scripts/render_readme.py`
- Modify: `tests/test_render_readme.py`
- Modify: `README.md` (static text + new marker regions)

**Interfaces:**
- Consumes: `data/catalog.json` (Task 3/7), `data/schema.json` enums (Task 1).
- Produces: `build(catalog_path, readme_path) -> str`; `replace_region(text, start, end, replacement)`; `CATEGORY_META: dict[str, tuple[str, str]]` (10 keys, titles from spec §3); `LENS_META`; `is_long_term(paper) -> bool`; `is_multimodal(paper) -> bool`; `paper_anchor(paper) -> str` (`p-` + slug); `render_stats`, `render_taxonomy`, `render_lenses`, `render_catalog`; markers `<!-- STATS:START/END -->`, `<!-- TAXONOMY:START/END -->`, `<!-- LENSES:START/END -->`, `<!-- CATALOG:START/END -->`; CLI unchanged (`--catalog`, `--readme`, `--check`), default catalog `data/catalog.json`.

Rendering rules: spec §4 verbatim. Additional details:
- `render_stats`: `> **Snapshot: {date}.** This living census tracks **{N} papers**: **{E} evaluation resources** ({d} direct · {c} component · {f} foundation · {a} adjacent), **{M} methods**, **{S} surveys & position papers**, and **{A} analyses**. Counts refer to catalog entries, not unique datasets.`
- `render_taxonomy`: a ```mermaid flowchart TB``` with root `P["Personalized AI Research"]` → one node per category (title text without emoji is fine; escape `&` as `&amp;`), plus a subgraph `Lenses` with nodes `Long-term`, `Multimodal`, `Domain-specific`, `Foundations & controls`, `Method approaches`; apply `classDef` styling consistent with current README colors.
- `render_lenses`: heading `## 🔭 Trend lenses` is static in README; the region contains one `<details><summary><b>⏳ Long-term personalization</b> · n papers</summary>` … table … `</details>` per lens; Domain-specific has an inner `#### {domain}` per domain sorted by count desc; Method approaches has one inner list per approach (`**approach** — Name1, Name2 …` with anchor links).
- `render_catalog`: category index `| Category | Benchmarks & datasets | Methods | Surveys & analyses | Total |` (counts exclude nothing — foundation/adjacent evaluation kinds count in the first column); per category four optional sub-tables with `#### ` headings `Benchmarks & datasets`, `Methods`, `Surveys, position & analysis`, `Foundations & controls`; sorting: year desc then name; name cell `<a id="{anchor}"></a>[**{name}**]({url})<br><sub>{horizon} · {modalities joined by "+"}{" · " + domains if not general}</sub><br><sub>{tags[:5] joined by " · "}</sub>`; methods `Evaluated on` cell links exact catalog names to `#p-…` anchors and leaves unknown names plain; `Approach` cell joins approaches with ` · `.
- Static README: title `✨ Awesome Personalized AI`, subtitle `Benchmarks · Methods · Surveys — a living, evidence-based map of personalized LLM and agent research`; keep badges; "How to read the map" gains a **Paper kinds** table and a **Facets** table (modality / horizon / domain definitions from spec §2.4); replace the hand-written mermaid with the `TAXONOMY` region; add `## 🔭 Trend lenses` section with the `LENSES` region before the catalog; naming-collision table gains a row `**Personalization (image generation)** | Subject-driven concept customization (DreamBooth-style) | User-level personalization tracked here`; "How continuous tracking works" mentions kind-aware triage and the 2,000-record cap; contributing links to `data/catalog.json` and the "Add a paper" template.

- [ ] **Step 1: Write failing tests** in `tests/test_render_readme.py`: keep the synchronization test (retargeted to `data/catalog.json`) and the escape test; add `test_is_long_term_and_multimodal_rules` (unit, dict inputs), `test_render_catalog_omits_empty_subtables` (tiny synthetic catalog with one method only → no `Benchmarks & datasets` heading in that category), `test_render_lenses_counts` (synthetic 3 papers → summary counts), `test_taxonomy_lists_every_category` (each `CATEGORY_META` title appears in the mermaid), `test_evaluated_on_links_known_names` (link to `#p-lamp`), `test_build_requires_all_four_regions` (README missing `TAXONOMY` → `ValueError`).
- [ ] **Step 2:** Run → FAIL. **Step 3:** Implement. **Step 4:** Update `README.md` static text and insert the two new regions; run `python3 scripts/render_readme.py` then `--check` → synchronized. **Step 5:** All tests PASS. Paste the rendered stats line and category index in your final message.

---

### Task 9: Docs, templates, CI, citation

**Files:**
- Modify: `CONTRIBUTING.md`, `docs/METHODOLOGY.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/workflows/validate-catalog.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `CITATION.cff`
- Create: `.github/ISSUE_TEMPLATE/add-paper.yml`; Delete: `.github/ISSUE_TEMPLATE/add-benchmark.yml`

Content rules:
- CONTRIBUTING: "What belongs here" covers all kinds; **Taxonomy** table = spec §3 (key, primary object, assignment rule); **Facets** table = spec §2.4; **Kind-specific fields** table = spec §2.3; propose-a-paper steps reference `data/catalog.json`, `add-paper` template, the validator message; local checks unchanged; discovery section describes the 2,000-record default, retry, truncation-as-warning, kind guesses and lenses in the tracker; reviewer checklist adds "kind guess verified", "facets set", "`evaluated_on` spelled exactly".
- METHODOLOGY: scope paragraph widened to methods/surveys/analyses; relationship table unchanged; replace "Resource-type labels" with "Paper kinds"; add "Facets and lenses"; update "Required metadata" per kind; update "Update policy" numbers (2,000 records, 20-minute job, kind classification is a guess).
- `add-paper.yml`: inputs — name, title, primary URL, year/status, arXiv id, dropdown kind (9 values), dropdown category (10 keys), dropdown relationship, dropdown horizon, checkboxes modality (7), input domain(s), textarea "Evidence (benchmarks: user signal / scale / metrics; methods: contribution / approach / evaluated on; surveys: scope)", textarea caveat, checkboxes submission checks (duplicates searched; primary source used; kind chosen honestly; facets set).
- PR template: checklist references `data/catalog.json`, facets, kind-specific fields.
- `validate-catalog.yml`: unchanged steps (they already call the scripts) but update the step name "Check README catalog synchronization" wording to "Check README synchronization" and ensure nothing mentions `benchmarks.json`.
- CITATION.cff: `title: "Awesome Personalized AI: Benchmarks, Methods, and Surveys"`, `message` mentions papers, `version: 2.0.0`, `date-released: 2026-10-06`.

- [ ] **Step 1:** Edit files. **Step 2:** `grep -rn "benchmarks.json\|resource_type\|add-benchmark\|language-generation\|long-term-memory-foundations\|adjacent-agent-evaluation" --exclude-dir=.git --exclude-dir=docs/superpowers .` → only hits allowed are in `docs/superpowers/` and `.discovery-report.md`. Paste the grep output.

---

### Task 10: Final verification (supervisor)

- [ ] `python3 -m unittest discover -s tests -v` → all pass.
- [ ] `python3 scripts/validate_catalog.py` → pass; counts ≥ 104+20 evaluation, ≥30 methods, ≥15 surveys/analyses.
- [ ] `python3 scripts/render_readme.py --check` → synchronized.
- [ ] Live `python3 scripts/discover_arxiv.py --lookback-days 14 --output <scratchpad>/final-smoke.md` → exit 0, grouped report.
- [ ] Spot-check 10 random new entries' URLs with `curl -sI` (HTTP 200/301).
- [ ] `git status` review; write `.remember/remember.md` handoff; report to the owner in Korean with what changed, counts, and the suggested commit command.
