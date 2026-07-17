# Contributing

Thank you for helping keep **Awesome Personalized AI Benchmarks** accurate and useful. The catalog favors traceable evidence over raw list size: every entry should have a clear evaluation target, a primary source, and an honest caveat.

## What belongs here

A **direct** personalization benchmark must make the desired model output or agent action depend on a particular user's history, profile, preferences, state, or feedback. Two users presented with an otherwise equivalent task should sometimes require different correct behavior.

We also track three explicitly labeled supporting relationships:

| Relationship | Use it when |
|---|---|
| `direct` | The benchmark directly scores user-conditioned output or action quality. |
| `component` | It isolates a required personalization component such as preference inference or selective memory use. |
| `foundation` | It evaluates a general capability, usually long-term memory, that enables but does not itself prove personalization. |
| `adjacent` | It evaluates assistants or agents without meaningfully varying the correct behavior by user. |

Calling a system a *personal assistant* is not sufficient evidence of personalization. Generic web research, smartphone control, and tool-use benchmarks belong only when they are useful comparison points and are labeled `adjacent`.

## Taxonomy

Choose one primary category. Add lower-level concepts as tags rather than duplicating an entry across sections.

| Category | Primary evaluation target |
|---|---|
| `language-generation` | User-conditioned writing, dialogue, style, or response generation |
| `preference-elicitation-and-alignment` | Discovering, resolving, and following explicit or implicit preferences |
| `user-modeling-and-personal-memory` | Profile inference and dynamic, selective personal memory |
| `personalized-recommendation-and-research` | Recommendations, search, research, or domain decisions for a user |
| `tool-use-and-planning` | Personalized tool choice, arguments, and plans |
| `web-and-gui-agents` | User-conditioned web, mobile, desktop, or GUI execution |
| `proactive-and-long-horizon-agents` | Cross-session adaptation, proactivity, and evolving intent |
| `safety-privacy-and-appropriateness` | Personalization boundaries, leakage, over-personalization, and harm |
| `long-term-memory-foundations` | General memory evaluations that support personalized systems |
| `adjacent-agent-evaluation` | Useful agent evaluations that do not directly test personalization |

## Propose a benchmark

1. Search `data/benchmarks.json`, the README, and open issues for the name, acronym, paper title, and URL.
2. Open an **Add a benchmark** issue if classification or scope is uncertain.
3. Add one record to `data/benchmarks.json`, following `data/schema.json` exactly.
4. Update `last_updated` to the current UTC date.
5. Run `python3 scripts/render_readme.py` to regenerate the visible catalog.
6. Run the checks below and open a focused pull request.

Use a primary proceedings page, paper, dataset card, or official project page for `url`. Prefer the archival publication over arXiv when both support the same facts. Never upgrade a publication status based only on search snippets.
When an archival URL replaces an arXiv URL, keep the stable numeric identifier in
`arxiv_id`; weekly discovery uses it to suppress rediscovery of the same paper.

Keep `caveat` concrete. Useful caveats include synthetic-persona dependence, reference-overlap metrics, a single fixed persona, missing code or data, an unvalidated LLM judge, or withdrawn review status.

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

## How weekly discovery works

The scheduled workflow searches arXiv and removes candidates with a known arXiv ID, an exact catalog resource name, or a leading `ResourceName: subtitle` match. Keyword scoring intentionally favors recall, so the results are posted to a tracking issue for human review. The workflow never edits the catalog, opens an automatic catalog pull request, or merges a candidate.

Before accepting a discovered paper, verify:

- the benchmark is actually proposed or released, not merely cited;
- personalization changes the expected behavior, or the supporting relationship is labeled accurately;
- scale, metrics, and availability are supported by the primary source;
- publication status is current;
- naming collisions are called out where they could mislead readers.

## Pull request style

Keep changes reviewable. Separate catalog additions, taxonomy changes, and maintenance-code changes when practical. A pull request that adds many resources should explain its search boundary and evidence standard.

By contributing, you agree that your contribution is licensed under the repository's MIT License.
