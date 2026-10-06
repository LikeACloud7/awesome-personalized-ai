## What changed

<!-- Briefly describe the catalog, documentation, or maintenance change. -->

## Evidence

<!-- Link primary sources and state how facts such as scale, metrics, contribution, and approach were verified. -->

## Checklist

- [ ] I used primary paper, proceedings, dataset, or official project links.
- [ ] I checked `data/catalog.json` and open issues for duplicate names, titles, arXiv IDs, and URLs.
- [ ] New or changed records in `data/catalog.json` follow `data/schema.json`.
- [ ] Each record's `kind` reflects the paper's main contribution, and discovery kind guesses were verified.
- [ ] Each record has the kind-specific fields it requires (evaluation kinds: `user_signal`, `scale`, `metrics`; methods: `contribution`, `approach`; surveys, position papers, and analyses: `contribution`) and none it forbids.
- [ ] Facets (`modality`, `horizon`, `domain`) are set from the paper, and facet values are not repeated as tags.
- [ ] Every `evaluated_on` item is spelled exactly as the matching catalog `name`.
- [ ] I ran `python3 scripts/render_readme.py` and committed the regenerated README.
- [ ] I preserved the distinction between direct, component, foundation, and adjacent relationships.
- [ ] I marked preprints, under-review work, and withdrawn submissions accurately.
- [ ] `python3 scripts/validate_catalog.py` passes.
- [ ] `python3 scripts/render_readme.py --check` passes.
- [ ] `python3 -m unittest discover -s tests -v` passes when maintenance code changed.

## Notes for reviewers

<!-- Call out uncertain kind or category, naming collisions, or evidence that deserves extra review. -->
