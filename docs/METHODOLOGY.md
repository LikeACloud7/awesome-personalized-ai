# Curation Methodology

This document defines how resources enter, move within, and leave the catalog.
It is intended to make the collection reproducible rather than dependent on a
single curator's intuition.

## Scope

The catalog focuses on evaluation resources for personalized large language
models and AI agents. A resource is in scope when user-specific information—
such as a profile, preference, interaction history, private workspace, personal
files, routines, or longitudinal state—changes what counts as a good response,
decision, action, or safety outcome.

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

## Resource-type labels

- `benchmark`: fixed tasks, targets, and metrics support comparable evaluation.
- `dataset`: a corpus intended for analysis or downstream evaluation, without a
  single canonical score.
- `protocol`: an evaluation method or harness applied to existing data.
- `hybrid`: a resource that intentionally combines benchmark, dataset, or
  toolkit roles.
- `substrate`: an environment used as a control or execution layer rather than
  a direct personalization evaluation.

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

Every entry must include:

- name and year;
- category and relationship label;
- resource type and publication status;
- user-specific signal;
- scale and primary metrics;
- one concise caveat;
- a first-party URL;
- a stable arXiv identifier when one is known and the primary URL is elsewhere;
- searchable tags.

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

The scheduled discovery workflow scans the latest 14 UTC days and inspects at
most 100 arXiv records. Maintainers may also trigger a paginated historical
backfill from an explicit start date, with configurable total-result and
per-page limits. The start date defines the discovery window; it does not make
the search exhaustive, because query terms, keyword scoring, and the configured
result cap still bound coverage.

Scheduled and historical scans append candidates to the same human-review
tracker; neither path inserts unreviewed papers into the catalog. A human
reviewer must verify scope, status, metadata, and the primary source before
merging an entry. Changes to an existing paper should preserve its identity and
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
