# Contributing

Thank you for helping keep **Awesome Personalized AI** accurate and useful. The catalog tracks personalized LLM and AI-agent research: benchmarks and datasets, methods, surveys, position papers, and empirical analyses. It favors traceable evidence over raw list size: every entry should have a clear object of study, a primary source, and an honest caveat.

## What belongs here

A paper belongs here when user-specific information (a profile, preferences, interaction history, private workspace, routines, or longitudinal state) is central to what it builds, evaluates, surveys, or analyzes. Every record has a `kind`:

| Kind | Use it when |
|---|---|
| `benchmark` | Fixed tasks, targets, and metrics support comparable evaluation. |
| `dataset` | A corpus intended for analysis or downstream evaluation, without a single canonical score. |
| `protocol` | An evaluation method or harness applied to existing data. |
| `hybrid` | A resource that intentionally combines benchmark, dataset, or toolkit roles. |
| `substrate` | An environment used as a control or execution layer rather than a direct personalization evaluation. |
| `method` | The paper proposes a model, system, training recipe, or inference technique for personalization. |
| `survey` | The paper reviews a body of personalization research. |
| `position` | The paper argues for a research agenda, definition, or stance. |
| `analysis` | The paper reports an empirical study of personalization behavior without proposing a benchmark or method as its main contribution. |

The first five are **evaluation kinds**. A **direct** evaluation must make the desired model output or agent action depend on a particular user's history, profile, preferences, state, or feedback: two users presented with an otherwise equivalent task should sometimes require different correct behavior.

Every paper, of any kind, also carries one relationship label:

| Relationship | Use it when |
|---|---|
| `direct` | The paper directly targets user-conditioned output or action quality. |
| `component` | It isolates a required personalization component such as preference inference or selective memory use. |
| `foundation` | It addresses a general capability, usually long-term memory, that enables but does not itself prove personalization (for example, a generic agent-memory survey). |
| `adjacent` | It concerns assistants or agents without meaningfully varying the correct behavior by user. |

Calling a system a *personal assistant* is not sufficient evidence of personalization. Generic web research, smartphone control, and tool-use benchmarks belong only when they are useful comparison points and are labeled `adjacent`. Subject-driven image personalization (DreamBooth-style concept customization) is a naming collision, not user personalization, and is out of scope.

## Taxonomy

Choose exactly one primary `category` by the paper's central object of study, not by its surface. Add lower-level concepts as tags rather than duplicating an entry across sections.

| Category | Primary object | Assignment rule |
|---|---|---|
| `preference-elicitation-and-alignment` | Eliciting, inferring, resolving and following preferences; personalized/pluralistic alignment, personalized reward models, preference-following under conflict | Core question is "what does this user want and does the model follow it?" |
| `user-modeling-and-simulation` | Profile inference, user embeddings, demographic/psychological traits, LLM user simulators and their fidelity | Core object is the *representation* of the user or a simulated user |
| `long-term-memory-and-lifelong-personalization` | Memory writing/retrieval/update/forgetting, cross-session consistency, preference drift, lifelong adaptation, generic agent-memory benchmarks (as `foundation`) | Core object is memory or longitudinal state |
| `personalized-generation-and-dialogue` | User-conditioned writing, QA, summarization, style, open-domain dialogue, tutoring dialogue; per-user adaptation methods (PEFT per user, steering, decoding) evaluated on generation tasks | Output is text for the user and no other category's object dominates |
| `personalized-tool-use-and-planning` | Tool selection, argument grounding, API/MCP personalization, personalized plans; generic tool-use substrates as `adjacent` | Agent acts through tools/APIs rather than a GUI |
| `personalized-web-gui-and-embodied-agents` | Browser, mobile, desktop, cross-app, smart-home and robot agents conditioned on the user; generic GUI substrates as `adjacent` | Agent perceives/acts on a GUI or physical environment |
| `proactive-and-long-horizon-agents` | Proactivity, when-to-intervene, stateful workspace agents, routines, hidden intent, evolving tasks across sessions | Agent must *initiate* or persist across tasks; if memory itself is the object, use the memory category instead |
| `multimodal-personalization` | Personalized VLM/MLLM assistants, visual preference, image/video/audio-grounded user memory, egocentric assistants, personalized generation in non-text modalities for a *user* | A non-text modality is the paper's distinguishing contribution (not just screenshots in a GUI agent) |
| `recommendation-search-and-decision-support` | LLM-based recommendation, personalized search/deep research, shopping assistants, financial/clinical/legal decision support for a specific user | Output is a ranked choice, report, or decision rather than free-form dialogue |
| `safety-privacy-and-appropriateness` | Over-personalization, sycophancy, selective non-use, leakage, access control, memory poisoning, manipulation/persuasion, personalized safety | Core question is whether personalization should happen or is harmful |

## Facets

Every paper also records three facets. Facets are structured fields, so do not repeat them as tags: the reserved tags `multimodal`, `longitudinal`, `lifelong`, `multi-session`, `cross-session`, `single-turn`, and `multi-turn` are rejected by the validator (topic tags such as `long-term-memory` or `long-context` remain allowed).

| Facet | Values | Meaning |
|---|---|---|
| `modality` (array, ≥1) | `text`, `image`, `video`, `audio`, `gui`, `embodied`, `sensor` | What the user evidence or system input/output consists of. `gui` = screenshots or accessibility trees of app surfaces; `embodied` = robots, smart-home, physical environments; `sensor` = wearables, driving logs, time series. |
| `horizon` (one value) | `single-turn`, `multi-turn`, `multi-session`, `lifelong` | The interaction span over which user evidence must be carried. `single-turn`: one request conditioned on a static profile or a snapshot of user-authored content (posts, reviews, documents, purchase logs) with no interaction state carried between requests; `multi-turn`: preferences surface and must be followed within one conversation; `multi-session`: the system must remember and reuse past interactions with the user (prior conversations, sessions, usage logs, agent trajectories) in a later session; `lifelong`: multi-session plus continual change — preference drift, evolving profiles, deletion or stale-memory handling over long timelines. For `survey`, `position`, and `analysis` papers, `horizon` is the longest span that is central to the paper's scope — a memory survey is `multi-session`, a user-simulation survey `multi-turn` — and broad surveys or arguments with no interaction-span focus are `single-turn`. |
| `domain` (array, ≥1) | `general`, `health`, `education`, `finance`, `code`, `commerce`, `legal`, `social`, `productivity`, `entertainment`, `travel`, `smart-home`, `science`, `customer-service`, `cybersecurity` | `general` unless the paper is built for a specific vertical. |

The README derives lenses from these fields (Long-term, Multimodal, Domain-specific, Foundations & controls, Method approaches); lenses are not stored in the catalog.

## Kind-specific fields

All papers share the common fields in `data/schema.json` (`name`, `year`, `kind`, `category`, `relationship`, `status`, facets, `caveat`, `url`, `tags`, and optional `title` and `arxiv_id`). Additional fields depend on `kind`:

| Kind group | Required | Optional | Forbidden |
|---|---|---|---|
| Evaluation: `benchmark`, `dataset`, `protocol`, `hybrid`, `substrate` | `user_signal`, `scale`, `metrics` | — | `contribution`, `approach`, `evaluated_on` |
| `method` | `contribution`, `approach` | `evaluated_on` | `user_signal`, `scale`, `metrics` |
| `survey`, `position` | `contribution` | — | `user_signal`, `scale`, `metrics`, `approach`, `evaluated_on` |
| `analysis` | `contribution` | `evaluated_on` | `user_signal`, `scale`, `metrics`, `approach` |

- `contribution`: one sentence stating what the paper does or covers.
- `approach`: one or more of `retrieval`, `memory-architecture`, `fine-tuning`, `peft`, `rlhf`, `dpo`, `reward-modeling`, `prompting`, `in-context-learning`, `steering`, `decoding-time`, `user-embedding`, `planning`, `data-synthesis`, `user-simulation`, `routing`, `multi-agent`, `continual-learning`, `reinforcement-learning`, `knowledge-graph`.
- `evaluated_on`: benchmark names. If an item matches a catalog `name` case-insensitively, it must match that name exactly; the validator rejects near-miss spellings, and the README links exact matches to the catalog entry.
- `title`: the full paper title; recommended for `method`, `survey`, `position`, and `analysis` records because discovery uses it for deduplication.

## Propose a paper

1. Search `data/catalog.json`, the README, and open issues for the name, acronym, paper title, arXiv ID, and URL.
2. Open an **Add a paper** issue (`add-paper` template) if kind, category, or scope is uncertain.
3. Add one record to the `papers` array in `data/catalog.json`, following `data/schema.json` exactly, including the facets and the fields required for its kind.
4. Update `last_updated` to the current UTC date.
5. Run `python3 scripts/validate_catalog.py`; on success it reports the number of papers by kind group. Fix any reported error before continuing.
6. Run `python3 scripts/render_readme.py` to regenerate the visible catalog.
7. Run the checks below and open a focused pull request.

Use a primary proceedings page, paper, dataset card, or official project page for `url` (proceedings > OpenReview > project page > arXiv). Prefer the archival publication over arXiv when both support the same facts. Never upgrade a publication status based only on search snippets.
When an archival URL replaces an arXiv URL, keep the stable numeric identifier in
`arxiv_id`; weekly discovery uses it to suppress rediscovery of the same paper.
When `url` is an arXiv page, `arxiv_id` must match the identifier in it.

Keep `caveat` concrete. Useful caveats include synthetic-persona dependence, reference-overlap metrics, a single fixed persona, missing code or data, an unvalidated LLM judge, evaluation only on the authors' own benchmark, or withdrawn review status.

## Local checks

The maintenance tools require only Python 3.10 or newer and the standard library.

```bash
python3 scripts/validate_catalog.py
python3 scripts/render_readme.py --check
python3 -m unittest discover -s tests -v
```

To test discovery without network access:

```bash
python3 scripts/discover_arxiv.py \
  --feed-file tests/fixtures/arxiv_feed.xml \
  --today 2026-07-17 \
  --lookback-days 14
```

For a live historical backfill, provide an explicit UTC start date and a bounded
retrieval budget:

```bash
python3 scripts/discover_arxiv.py \
  --start-date 2024-01-01 \
  --max-results 2000 \
  --page-size 100 \
  --output .discovery-report.md
```

## How scheduled discovery and historical backfill work

The scheduled workflow searches the latest 14 UTC days and inspects up to 2,000
arXiv records, fetched in pages of 100. A maintainer can also open **Actions**,
select the weekly discovery workflow, choose **Run workflow**, and configure:

- `start_date`: an optional `YYYY-MM-DD` historical boundary; when set, it
  overrides `lookback_days`;
- `max_results`: the total cap across all fetched pages; and
- `page_size`: the number of records requested from arXiv per page.

Leave `start_date` empty for an ordinary recent scan. A historical scan is still
bounded by `max_results`, so choose a budget large enough for the intended
period and record that search boundary in any resulting pull request.

Requests that fail with a network error, timeout, or a transient arXiv response
(HTTP 406, 429, or 5xx) are retried with increasing backoff. If the scan reaches
the `max_results` cap before covering the whole window, the run still succeeds
and the tracker issue reports the truncation as a warning, so widen the budget or
narrow the window and rerun if coverage matters.

Both scheduled and historical scans remove candidates with a known arXiv
ID, an exact catalog `name` or `title`, or a leading `Name: subtitle` match.
Keyword scoring intentionally favors recall, so the results are posted to one
tracking issue for human review, grouped into benchmarks and datasets, methods,
and surveys, position papers, and analyses. Each candidate carries:

- a **kind guess** (`benchmark`, `dataset`, `method`, `survey`, `position`, or
  `analysis`);
- a **category guess** from the taxonomy above; and
- **lenses** (`multimodal`, `long-term`, `agent`, `safety-privacy`, and domain
  cues) hinting at facets.

These are keyword heuristics, not classifications. Reviewers must verify the
kind, category, and facets against the paper. The workflow never edits the
catalog, opens an automatic catalog pull request, or merges a candidate.

Discovery uses the [arXiv API](https://info.arxiv.org/help/api/index.html). We
thank arXiv for use of its open-access interoperability. Candidate discovery is
not an endorsement by arXiv and does not replace primary-source review.

Before accepting a discovered paper, verify:

- the kind guess is correct: a benchmark or dataset is actually proposed or
  released, not merely cited, and a method is not mislabeled as an analysis or
  survey;
- personalization is central, or the supporting relationship is labeled accurately;
- the category follows the assignment rules, not the paper's surface vocabulary;
- facets (`modality`, `horizon`, `domain`) are set from the paper itself, not
  only from the discovery lenses;
- kind-specific fields are supported by the primary source (scale and metrics
  for evaluation kinds; contribution and approach for methods);
- every `evaluated_on` item is spelled exactly as the matching catalog `name`;
- publication status is current;
- naming collisions are called out where they could mislead readers.

## Pull request style

Keep changes reviewable. Separate catalog additions, taxonomy changes, and maintenance-code changes when practical. A pull request that adds many papers should explain its search boundary and evidence standard.

By contributing, you agree that your contribution is licensed under the repository's MIT License.
