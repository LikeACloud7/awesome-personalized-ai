#!/usr/bin/env python3
"""Validate the benchmark catalog with no third-party dependencies.

The validator implements the small JSON Schema subset used by
``data/schema.json`` and adds catalog-specific duplicate and date checks.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlparse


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
        benchmarks = catalog.get("benchmarks")
        if not isinstance(benchmarks, list):
            return

        seen_names: dict[str, int] = {}
        seen_urls: dict[str, int] = {}
        current_year = date.today().year
        for index, record in enumerate(benchmarks):
            if not isinstance(record, dict):
                continue
            name = record.get("name")
            if isinstance(name, str):
                normalized = re.sub(r"\s+", " ", name).strip().casefold()
                if normalized in seen_names:
                    self._add(
                        f"$.benchmarks[{index}].name",
                        f"duplicates benchmark at index {seen_names[normalized]}",
                    )
                else:
                    seen_names[normalized] = index

            url = record.get("url")
            if isinstance(url, str):
                normalized_url = url.rstrip("/").casefold()
                if normalized_url in seen_urls:
                    self._add(
                        f"$.benchmarks[{index}].url",
                        f"duplicates URL at index {seen_urls[normalized_url]}",
                    )
                else:
                    seen_urls[normalized_url] = index

            year = record.get("year")
            if isinstance(year, int) and not isinstance(year, bool) and year > current_year + 1:
                self._add(
                    f"$.benchmarks[{index}].year",
                    f"is implausibly far in the future (current year: {current_year})",
                )

        updated = catalog.get("last_updated")
        if isinstance(updated, str):
            try:
                updated_date = date.fromisoformat(updated)
            except ValueError:
                return
            if updated_date > date.today() + timedelta(days=1):
                self._add("$.last_updated", "must not be more than one day in the future")


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate_paths(catalog_path: Path, schema_path: Path) -> tuple[int, list[ValidationIssue]]:
    schema = load_json(schema_path)
    catalog = load_json(catalog_path)
    issues = CatalogValidator(schema).validate(catalog)
    count = len(catalog.get("benchmarks", [])) if isinstance(catalog, dict) else 0
    return count, issues


def _format_issues(issues: Iterable[ValidationIssue]) -> str:
    return "\n".join(f"  - {issue}" for issue in issues)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "catalog",
        nargs="?",
        type=Path,
        default=Path("data/benchmarks.json"),
        help="catalog JSON path (default: data/benchmarks.json)",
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
        count, issues = validate_paths(args.catalog, args.schema)
    except (OSError, json.JSONDecodeError, KeyError, ValueError) as exc:
        print(f"Catalog validation could not run: {exc}", file=sys.stderr)
        return 2

    if issues:
        print(f"Catalog validation failed with {len(issues)} issue(s):", file=sys.stderr)
        print(_format_issues(issues), file=sys.stderr)
        return 1

    print(f"Catalog validation passed: {count} benchmark resources checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
