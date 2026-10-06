#!/usr/bin/env python3
"""Validate the personalized-AI paper catalog with no third-party dependencies.

The validator implements the small JSON Schema subset used by
``data/schema.json`` (including ``allOf``, ``if``/``then`` and ``const``) and
adds catalog-specific checks: duplicates, kind-specific forbidden fields,
reserved facet tags, ``evaluated_on`` name consistency, and arXiv id/url
agreement.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Callable, Iterable
from urllib.parse import urlparse


EVALUATION_KINDS = frozenset({"benchmark", "dataset", "protocol", "hybrid", "substrate"})
SURVEY_KINDS = frozenset({"survey", "position", "analysis"})

# Fields that must not appear on a record of the given kind (spec section 2.3).
_EVALUATION_FIELDS = ("user_signal", "scale", "metrics")
FORBIDDEN_FIELDS_BY_KIND: dict[str, tuple[str, ...]] = {
    **{kind: ("contribution", "approach", "evaluated_on") for kind in EVALUATION_KINDS},
    "method": _EVALUATION_FIELDS,
    "survey": (*_EVALUATION_FIELDS, "approach", "evaluated_on"),
    "position": (*_EVALUATION_FIELDS, "approach", "evaluated_on"),
    "analysis": (*_EVALUATION_FIELDS, "approach"),
}

# Tags that duplicate the modality/horizon facets and are therefore rejected.
RESERVED_TAGS = frozenset(
    {"multimodal", "longitudinal", "lifelong", "multi-session", "cross-session", "single-turn", "multi-turn"}
)

ARXIV_URL_PATTERN = re.compile(r"arxiv\.org/(abs|pdf)/(\d{4}\.\d{4,5})")


def _normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().casefold()


def count_kind_groups(papers: Iterable[Any]) -> tuple[int, int, int]:
    """Return (evaluation resources, methods, surveys/position/analyses)."""
    evaluation = methods = surveys = 0
    for record in papers:
        kind = record.get("kind") if isinstance(record, dict) else None
        if kind in EVALUATION_KINDS:
            evaluation += 1
        elif kind == "method":
            methods += 1
        elif kind in SURVEY_KINDS:
            surveys += 1
    return evaluation, methods, surveys


@dataclass(frozen=True)
class ValidationIssue:
    path: str
    message: str

    def __str__(self) -> str:
        return f"{self.path}: {self.message}"


class CatalogValidator:
    """Validate values against the JSON Schema features used by this project."""

    def __init__(self, schema: dict[str, Any]) -> None:
        self.schema = schema
        self.issues: list[ValidationIssue] = []

    def validate(self, value: Any) -> list[ValidationIssue]:
        self.issues = []
        self._validate_node(value, self.schema, "$")
        if isinstance(value, dict):
            self._validate_catalog_semantics(value)
        return self.issues

    def _add(self, path: str, message: str) -> None:
        self.issues.append(ValidationIssue(path, message))

    def _resolve_ref(self, reference: str) -> dict[str, Any]:
        if not reference.startswith("#/"):
            raise ValueError(f"Only local JSON Schema references are supported: {reference}")
        node: Any = self.schema
        for part in reference[2:].split("/"):
            node = node[part.replace("~1", "/").replace("~0", "~")]
        if not isinstance(node, dict):
            raise ValueError(f"Schema reference does not resolve to an object: {reference}")
        return node

    def _validate_node(self, value: Any, rule: dict[str, Any], path: str) -> None:
        if "$ref" in rule:
            self._validate_node(value, self._resolve_ref(rule["$ref"]), path)
            return

        expected_type = rule.get("type")
        if expected_type and not self._matches_type(value, expected_type):
            self._add(path, f"expected {expected_type}, got {type(value).__name__}")
            return

        if "const" in rule and value != rule["const"]:
            self._add(path, f"must equal {rule['const']!r}")

        if "enum" in rule and value not in rule["enum"]:
            allowed = ", ".join(map(str, rule["enum"]))
            self._add(path, f"must be one of: {allowed}")

        if isinstance(value, dict):
            self._validate_object(value, rule, path)
        elif isinstance(value, list):
            self._validate_array(value, rule, path)
        elif isinstance(value, str):
            self._validate_string(value, rule, path)
        elif isinstance(value, int) and not isinstance(value, bool):
            minimum = rule.get("minimum")
            maximum = rule.get("maximum")
            if minimum is not None and value < minimum:
                self._add(path, f"must be >= {minimum}")
            if maximum is not None and value > maximum:
                self._add(path, f"must be <= {maximum}")

        for subrule in rule.get("allOf", []):
            self._validate_node(value, subrule, path)

        if "if" in rule and self._matches_silently(value, rule["if"], path):
            then_rule = rule.get("then")
            if isinstance(then_rule, dict):
                self._validate_node(value, then_rule, path)

    def _matches_silently(self, value: Any, rule: dict[str, Any], path: str) -> bool:
        """Evaluate ``rule`` without recording issues; return whether it matched."""
        saved = self.issues
        self.issues = []
        try:
            self._validate_node(value, rule, path)
            return not self.issues
        finally:
            self.issues = saved

    @staticmethod
    def _matches_type(value: Any, expected_type: str) -> bool:
        return {
            "object": isinstance(value, dict),
            "array": isinstance(value, list),
            "string": isinstance(value, str),
            "integer": isinstance(value, int) and not isinstance(value, bool),
            "number": isinstance(value, (int, float)) and not isinstance(value, bool),
            "boolean": isinstance(value, bool),
            "null": value is None,
        }.get(expected_type, False)

    def _validate_object(self, value: dict[str, Any], rule: dict[str, Any], path: str) -> None:
        properties = rule.get("properties", {})
        for key in rule.get("required", []):
            if key not in value:
                self._add(path, f"missing required property {key!r}")

        if rule.get("additionalProperties") is False:
            for key in value.keys() - properties.keys():
                self._add(f"{path}.{key}", "additional property is not allowed")

        for key, child in value.items():
            child_rule = properties.get(key)
            if child_rule is not None:
                self._validate_node(child, child_rule, f"{path}.{key}")

    def _validate_array(self, value: list[Any], rule: dict[str, Any], path: str) -> None:
        minimum = rule.get("minItems")
        if minimum is not None and len(value) < minimum:
            self._add(path, f"must contain at least {minimum} items; found {len(value)}")

        if rule.get("uniqueItems"):
            seen: set[str] = set()
            for index, item in enumerate(value):
                key = json.dumps(item, sort_keys=True, ensure_ascii=False)
                if key in seen:
                    self._add(f"{path}[{index}]", "duplicate array item")
                seen.add(key)

        item_rule = rule.get("items")
        if isinstance(item_rule, dict):
            for index, item in enumerate(value):
                self._validate_node(item, item_rule, f"{path}[{index}]")

    def _validate_string(self, value: str, rule: dict[str, Any], path: str) -> None:
        minimum = rule.get("minLength")
        if minimum is not None and len(value) < minimum:
            self._add(path, f"must contain at least {minimum} character(s)")
        if value != value.strip():
            self._add(path, "must not have leading or trailing whitespace")

        pattern = rule.get("pattern")
        if pattern and re.search(pattern, value) is None:
            self._add(path, f"does not match required pattern {pattern!r}")

        value_format = rule.get("format")
        if value_format == "date":
            try:
                date.fromisoformat(value)
            except ValueError:
                self._add(path, "must be a valid ISO 8601 date (YYYY-MM-DD)")
        elif value_format == "uri":
            parsed = urlparse(value)
            if not parsed.scheme or not parsed.netloc:
                self._add(path, "must be an absolute URI")

    def _validate_catalog_semantics(self, catalog: dict[str, Any]) -> None:
        papers = catalog.get("papers")
        if isinstance(papers, list):
            self._validate_papers(papers)

        updated = catalog.get("last_updated")
        if isinstance(updated, str):
            try:
                updated_date = date.fromisoformat(updated)
            except ValueError:
                return
            if updated_date > date.today() + timedelta(days=1):
                self._add("$.last_updated", "must not be more than one day in the future")

    def _validate_papers(self, papers: list[Any]) -> None:
        records = [(index, record) for index, record in enumerate(papers) if isinstance(record, dict)]
        canonical_names: dict[str, str] = {}
        for _, record in records:
            name = record.get("name")
            if isinstance(name, str):
                canonical_names.setdefault(_normalize_text(name), name)

        seen_names: dict[str, int] = {}
        seen_titles: dict[str, int] = {}
        seen_urls: dict[str, int] = {}
        current_year = date.today().year
        for index, record in records:
            base = f"$.papers[{index}]"

            self._check_duplicate(record.get("name"), _normalize_text, seen_names, f"{base}.name", "name", index)
            self._check_duplicate(record.get("title"), _normalize_text, seen_titles, f"{base}.title", "title", index)
            self._check_duplicate(
                record.get("url"), lambda url: url.rstrip("/").casefold(), seen_urls, f"{base}.url", "URL", index
            )

            year = record.get("year")
            if isinstance(year, int) and not isinstance(year, bool) and year > current_year + 1:
                self._add(f"{base}.year", f"is implausibly far in the future (current year: {current_year})")

            kind = record.get("kind")
            if isinstance(kind, str):
                for field in FORBIDDEN_FIELDS_BY_KIND.get(kind, ()):
                    if field in record:
                        self._add(f"{base}.{field}", f"not allowed for kind {kind!r}")

            tags = record.get("tags")
            if isinstance(tags, list):
                for tag_index, tag in enumerate(tags):
                    if isinstance(tag, str) and tag in RESERVED_TAGS:
                        self._add(
                            f"{base}.tags[{tag_index}]",
                            f"{tag!r} is a reserved facet tag; use the modality/horizon facets instead",
                        )

            evaluated_on = record.get("evaluated_on")
            if isinstance(evaluated_on, list):
                for item_index, item in enumerate(evaluated_on):
                    if not isinstance(item, str):
                        continue
                    canonical = canonical_names.get(_normalize_text(item))
                    if canonical is not None and canonical != item:
                        self._add(
                            f"{base}.evaluated_on[{item_index}]",
                            f"{item!r} must match the catalog name exactly ({canonical!r})",
                        )

            url = record.get("url")
            arxiv_id = record.get("arxiv_id")
            if isinstance(url, str) and isinstance(arxiv_id, str):
                match = ARXIV_URL_PATTERN.search(url)
                if match and match.group(2) != arxiv_id:
                    self._add(
                        f"{base}.arxiv_id",
                        f"arxiv_id does not match url ({arxiv_id!r} vs {match.group(2)!r})",
                    )

    def _check_duplicate(
        self,
        value: Any,
        normalize: Callable[[str], str],
        seen: dict[str, int],
        path: str,
        label: str,
        index: int,
    ) -> None:
        if not isinstance(value, str):
            return
        key = normalize(value)
        if key in seen:
            self._add(path, f"duplicates {label} at index {seen[key]}")
        else:
            seen[key] = index


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def _papers(catalog: Any) -> list[Any]:
    papers = catalog.get("papers") if isinstance(catalog, dict) else None
    return papers if isinstance(papers, list) else []


def _load_and_validate(catalog_path: Path, schema_path: Path) -> tuple[Any, list[ValidationIssue]]:
    schema = load_json(schema_path)
    catalog = load_json(catalog_path)
    return catalog, CatalogValidator(schema).validate(catalog)


def validate_paths(catalog_path: Path, schema_path: Path) -> tuple[int, list[ValidationIssue]]:
    catalog, issues = _load_and_validate(catalog_path, schema_path)
    return len(_papers(catalog)), issues


def _format_issues(issues: Iterable[ValidationIssue]) -> str:
    return "\n".join(f"  - {issue}" for issue in issues)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "catalog",
        nargs="?",
        type=Path,
        default=Path("data/catalog.json"),
        help="catalog JSON path (default: data/catalog.json)",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=Path("data/schema.json"),
        help="JSON Schema path (default: data/schema.json)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        catalog, issues = _load_and_validate(args.catalog, args.schema)
    except (OSError, json.JSONDecodeError, KeyError, ValueError) as exc:
        print(f"Catalog validation could not run: {exc}", file=sys.stderr)
        return 2

    if issues:
        print(f"Catalog validation failed with {len(issues)} issue(s):", file=sys.stderr)
        print(_format_issues(issues), file=sys.stderr)
        return 1

    papers = _papers(catalog)
    evaluation, methods, surveys = count_kind_groups(papers)
    print(
        f"Catalog validation passed: {len(papers)} papers checked "
        f"({evaluation} evaluation resources, {methods} methods, {surveys} surveys/position/analyses)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
