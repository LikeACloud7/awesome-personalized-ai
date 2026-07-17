from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalog import CatalogValidator, validate_paths


SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["schema_version", "last_updated", "benchmarks"],
    "properties": {
        "schema_version": {"type": "string", "pattern": r"^[0-9]+\.[0-9]+\.[0-9]+$"},
        "last_updated": {"type": "string", "format": "date"},
        "benchmarks": {
            "type": "array",
            "minItems": 1,
            "items": {"$ref": "#/$defs/resource"},
        },
    },
    "$defs": {
        "resource": {
            "type": "object",
            "additionalProperties": False,
            "required": ["name", "year", "url", "tags"],
            "properties": {
                "name": {"type": "string", "minLength": 1},
                "year": {"type": "integer", "minimum": 2023},
                "url": {"type": "string", "format": "uri", "pattern": "^https://"},
                "tags": {
                    "type": "array",
                    "minItems": 1,
                    "uniqueItems": True,
                    "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]*$"},
                },
            },
        }
    },
}


def valid_catalog() -> dict:
    return {
        "schema_version": "1.0.0",
        "last_updated": "2026-07-17",
        "benchmarks": [
            {
                "name": "ExampleBench",
                "year": 2026,
                "url": "https://arxiv.org/abs/2607.01234",
                "tags": ["personalization", "agents"],
            }
        ],
    }


class CatalogValidatorTests(unittest.TestCase):
    def test_valid_catalog_passes(self) -> None:
        self.assertEqual(CatalogValidator(SCHEMA).validate(valid_catalog()), [])

    def test_reports_schema_and_semantic_duplicates(self) -> None:
        catalog = valid_catalog()
        duplicate = dict(catalog["benchmarks"][0])
        duplicate["name"] = "  examplebench  "
        duplicate["tags"] = ["bad tag", "bad tag"]
        catalog["benchmarks"].append(duplicate)

        messages = [str(issue) for issue in CatalogValidator(SCHEMA).validate(catalog)]
        self.assertTrue(any("leading or trailing whitespace" in message for message in messages))
        self.assertTrue(any("duplicate array item" in message for message in messages))
        self.assertTrue(any("required pattern" in message for message in messages))
        self.assertTrue(any("duplicates benchmark" in message for message in messages))
        self.assertTrue(any("duplicates URL" in message for message in messages))

    def test_validate_paths_reads_utf8_json(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            catalog_path = root / "catalog.json"
            schema_path = root / "schema.json"
            catalog_path.write_text(json.dumps(valid_catalog()), encoding="utf-8")
            schema_path.write_text(json.dumps(SCHEMA), encoding="utf-8")
            count, issues = validate_paths(catalog_path, schema_path)
        self.assertEqual(count, 1)
        self.assertEqual(issues, [])


if __name__ == "__main__":
    unittest.main()
