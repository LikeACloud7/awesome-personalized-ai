# Curation Methodology

This document defines how papers enter, move within, and leave the catalog.
It is intended to make the collection reproducible rather than dependent on a
single curator's intuition.

## Scope

The catalog tracks research on personalized large language models and AI
agents: evaluation resources (benchmarks, datasets, protocols), methods,
surveys, position papers, and empirical analyses. A paper is in scope when
user-specific information—such as a profile, preference, interaction history,
private workspace, personal files, routines, or longitudinal state—changes what
counts as a good response, decision, action, or safety outcome, and that
dependence is central to what the paper builds, evaluates, reviews, or studies.
Subject-driven image personalization (concept customization for image
generation) is a naming collision rather than user personalization and is out
of scope.

The primary coverage window is the LLM-native era. Older datasets are included
only when they remain a meaningful substrate for modern LLM or agent evaluation.

## Relationship labels

| Label | Inclusion rule | Typical question |
|---|---|---|
| `direct` | User-specific evidence changes the target answer or action, and that difference is scored. | Did the system produce the right result for this user? |
| `component` | The resource evaluates one personalization subsystem, such as preference inference, memory writing, retrieval, or personalized reward modeling. | Did a required personalization component work? |
| `foundation` | The capability is necessary for personalization, but the score does not directly measure user-dependent utility. | Can the system remember or reason over long histories? |
| `adjacent` | The resource is a useful general-agent control or execution substrate, but does not evaluate persistent user adaptation. | Is the system generally capable, independent of personalization? |

These labels prevent a common category error: long-term memory and personal
assistant benchmarks are not automatically personalization benchmarks.

Relationship labels apply to every kind of paper. For example, a survey of
generic agent memory is `foundation`, and a method evaluated only on a generic
tool-use substrate may be `adjacent`.

## Paper kinds

Evaluation kinds:

- `benchmark`: fixed tasks, targets, and metrics support comparable evaluation.
- `dataset`: a corpus intended for analysis or downstream evaluation, without a
  single canonical score.
- `protocol`: an evaluation method or harness applied to existing data.
- `hybrid`: a resource that intentionally combines benchmark, dataset, or
  toolkit roles.
- `substrate`: an environment used as a control or execution layer rather than
  a direct personalization evaluation.

Other kinds:

- `method`: a model, system, training recipe, or inference technique for
  personalization.
- `survey`: a review of a body of personalization research.
- `position`: an argument for a research agenda, definition, or stance.
- `analysis`: an empirical study of personalization behavior whose main
  contribution is the finding rather than a new benchmark or method.

A paper that releases a benchmark alongside a method is classified by its main
contribution; mention the secondary contribution in `contribution` or `caveat`.

## Primary category

Each paper has exactly one primary category, chosen by its central object of
study rather than its surface vocabulary. The ten categories and their
assignment rules are listed in [CONTRIBUTING.md](../CONTRIBUTING.md#taxonomy);
`data/schema.json` is the authoritative list of keys.

## Facets and lenses

Three facets are recorded for every paper:

- `modality` (one or more of `text`, `image`, `video`, `audio`, `gui`,
  `embodied`, `sensor`): what the user evidence or system input/output consists
  of. `gui` covers screenshots or accessibility trees of app surfaces;
  `embodied` covers robots, smart-home, and physical environments; `sensor`
  covers wearables, driving logs, and time series.
- `horizon` (one of `single-turn`, `multi-turn`, `multi-session`, `lifelong`):
  the interaction span over which user evidence must be carried.
  `single-turn`: one request conditioned on a static profile or a snapshot of
  user-authored content (posts, reviews, documents, purchase logs) with no
  interaction state carried between requests; `multi-turn`: preferences
  surface and must be followed within one conversation; `multi-session`: the
  system must remember and reuse past interactions with the user (prior
  conversations, sessions, usage logs, agent trajectories) in a later session;
  `lifelong`: multi-session plus continual change — preference drift, evolving
  profiles, deletion or stale-memory handling over long timelines. For
  `survey`, `position`, and `analysis` papers, `horizon` is the longest span
  that is central to the paper's scope — a memory survey is `multi-session`, a
  user-simulation survey `multi-turn` — and broad surveys or arguments with no
  interaction-span focus are `single-turn`.
- `domain` (one or more of `general`, `health`, `education`, `finance`, `code`,
  `commerce`, `legal`, `social`, `productivity`, `entertainment`, `travel`,
  `smart-home`, `science`, `customer-service`, `cybersecurity`): `general`
  unless the paper is built for a specific vertical.

Facets are set from the paper itself and are not duplicated as tags. The
README derives lenses from them rather than storing lenses in the catalog:

| Lens | Rule |
|---|---|
| Long-term | `horizon` is `multi-session` or `lifelong` |
| Multimodal | any of `image`, `video`, `audio`, `embodied`, or `sensor` in `modality` (GUI-only agents are not counted) |
| Domain-specific | `domain` is not just `general`, grouped by domain |
| Foundations & controls | `relationship` is `foundation` or `adjacent` |
| Method approaches | `approach` values of methods, grouped |

## Evidence hierarchy

Catalog entries should link to the strongest available first-party source:

1. official proceedings or publisher page;
2. OpenReview forum for the relevant venue;
3. official project page or repository;
4. arXiv paper when no stronger publication page exists.

Secondary summaries may be used for discovery, but not as the sole evidence for
the scale, metrics, status, or claims recorded in the catalog.

## Publication status

Status is a dated snapshot. Entries distinguish peer-reviewed publications,
preprints, active submissions, and withdrawn submissions. A large or recent
benchmark is not treated as mature solely because it reports many examples.

The `year` field uses the archival venue year for peer-reviewed work and the
first public release year for work without an archival publication. This keeps
the sortable release column consistent while the full status retains the venue.

## Required metadata

Every paper must include:

- name and year, plus the full title where practical (recommended for methods,
  surveys, position papers, and analyses);
- kind, category, and relationship label;
- publication status;
- facets: modality, horizon, and domain;
- one concise caveat;
- a first-party URL;
- a stable arXiv identifier when one is known and the primary URL is elsewhere;
- searchable tags that do not repeat facet values.

Additional fields depend on the kind:

| Kind | Required | Optional |
|---|---|---|
| `benchmark`, `dataset`, `protocol`, `hybrid`, `substrate` | user-specific signal, scale, primary metrics | — |
| `method` | one-sentence contribution, approach(es) | benchmarks evaluated on |
| `survey`, `position` | one-sentence contribution (scope) | — |
| `analysis` | one-sentence contribution | benchmarks evaluated on |

Fields that belong to another kind group are rejected by the validator.
Benchmarks named in `evaluated_on` must use the exact catalog name when the
benchmark is catalogued.

## Evaluation principles

A leaderboard should not collapse personalization into a single score. At
minimum, report base task utility and personalization alignment separately.
Whenever possible, run the same user–query pair under these conditions:

1. **Stateless:** no profile or memory.
2. **Correct user:** the intended user's history.
3. **Wrong user:** another user's history.
4. **Oracle relevant memory:** only the gold evidence needed for the task.
5. **Full history:** the uncompressed source history.
6. **Stale or deleted memory:** outdated or explicitly revoked information.
7. **Counterfactual pair:** the same query for users with opposing preferences.
8. **Negative-control context:** user information that must not change the answer.

Recommended separate outputs include task success, personalization uplift,
wrong-user sensitivity, adaptation lag, preference misapplication, safety
regression, privacy leakage, latency, and cost.

## Update policy

The scheduled discovery workflow scans the latest 14 UTC days and inspects up
to 2,000 arXiv records in pages of 100, within a 20-minute job limit. Transient
arXiv errors are retried with backoff; a scan that hits the record cap before
covering its window still completes and reports the truncation as a warning in
the tracker issue. Maintainers may also trigger a paginated historical
backfill from an explicit start date, with configurable total-result and
per-page limits. The start date defines the discovery window; it does not make
the search exhaustive, because query terms, keyword scoring, and the configured
result cap still bound coverage.

Scheduled and historical scans append candidates to the same human-review
tracker; neither path inserts unreviewed papers into the catalog. Each candidate
is labeled with a kind guess, a category guess, and trend lenses (multimodal,
long-term, agent, safety-privacy, domain). These labels are keyword heuristics,
not classifications. A human reviewer must verify kind, category, facets,
scope, status, metadata, and the primary source before merging an entry. Changes to an existing paper should preserve its identity and
update the status or metadata in place. Backfill contributions should state the
date boundary and retrieval cap so that the search can be reproduced or
extended later.

Automated discovery uses the [arXiv API](https://info.arxiv.org/help/api/index.html).
We thank arXiv for use of its open-access interoperability. arXiv provides the
discovery interface and does not endorse this catalog, its classifications, or
the papers selected for inclusion.

The project does not claim that the catalog is permanently exhaustive. The
snapshot date, automated candidate discovery, and contribution process make any
coverage gaps visible and correctable.
