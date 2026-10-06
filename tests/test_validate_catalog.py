from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalog import CatalogValidator, main, validate_paths


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "data" / "schema.json"


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def benchmark_record() -> dict:
    return {
        "name": "LaMP",
        "year": 2024,
        "kind": "benchmark",
        "category": "personalized-generation-and-dialogue",
        "relationship": "direct",
        "status": "peer-reviewed (ACL 2024)",
        "modality": ["text"],
        "horizon": "single-turn",
        "domain": ["general"],
        "user_signal": "User profiles of prior documents.",
        "scale": "Seven tasks.",
        "metrics": "Accuracy, ROUGE.",
        "caveat": "Profiles are proxies built from public data.",
        "url": "https://aclanthology.org/2024.acl-long.399/",
        "arxiv_id": "2304.11406",
        "tags": ["personalized-generation", "retrieval-augmentation"],
    }


def method_record() -> dict:
    return {
        "name": "OPPU",
        "title": "Democratizing Large Language Models via Personalized Parameter-Efficient Fine-tuning",
        "year": 2024,
        "kind": "method",
        "category": "personalized-generation-and-dialogue",
        "relationship": "direct",
        "status": "peer-reviewed (EMNLP 2024)",
        "modality": ["text"],
        "horizon": "multi-session",
        "domain": ["general"],
        "contribution": "Trains one PEFT module per user.",
        "approach": ["peft", "retrieval"],
        "evaluated_on": ["LaMP"],
        "caveat": "Per-user parameters are costly to store.",
        "url": "https://arxiv.org/abs/2402.04401",
        "arxiv_id": "2402.04401",
        "tags": ["per-user-adaptation"],
    }


def survey_record() -> dict:
    return {
        "name": "PersonalLLM Survey",
        "title": "Personalization of Large Language Models: A Survey",
        "year": 2025,
        "kind": "survey",
        "category": "preference-elicitation-and-alignment",
        "relationship": "direct",
        "status": "preprint",
        "modality": ["text"],
        "horizon": "multi-session",
        "domain": ["general"],
        "contribution": "Surveys personalized LLM methods and evaluation.",
        "caveat": "Coverage stops at the survey cutoff date.",
        "url": "https://arxiv.org/abs/2411.00027",
        "tags": ["survey"],
    }


def valid_catalog() -> dict:
    return {
        "schema_version": "2.0.0",
        "last_updated": "2026-10-06",
        "papers": [benchmark_record(), method_record(), survey_record()],
    }


def messages_for(catalog: dict) -> list[str]:
    return [str(issue) for issue in CatalogValidator(load_schema()).validate(catalog)]


class SchemaFileTests(unittest.TestCase):
    def test_schema_encodes_v2_enums(self) -> None:
        paper = load_schema()["$defs"]["paper"]
        properties = paper["properties"]
        self.assertEqual(
            properties["kind"]["enum"],
            ["benchmark", "dataset", "protocol", "hybrid", "substrate",
             "method", "survey", "position", "analysis"],
        )
        self.assertEqual(len(properties["category"]["enum"]), 10)
        self.assertIn("multimodal-personalization", properties["category"]["enum"])
        self.assertEqual(
            properties["horizon"]["enum"],
            ["single-turn", "multi-turn", "multi-session", "lifelong"],
        )
        self.assertEqual(len(properties["approach"]["items"]["enum"]), 20)
        self.assertEqual(len(properties["domain"]["items"]["enum"]), 15)
        self.assertEqual(len(properties["modality"]["items"]["enum"]), 7)
        self.assertEqual(len(paper["allOf"]), 4)


class CatalogValidatorTests(unittest.TestCase):
    def test_valid_catalog_with_each_kind_group_passes(self) -> None:
        catalog = valid_catalog()
        analysis = survey_record()
        analysis.update(
            name="Memory Analysis",
            title="An Empirical Analysis of Memory in Personal Assistants",
            kind="analysis",
            category="long-term-memory-and-lifelong-personalization",
            evaluated_on=["LaMP", "Unlisted Bench"],
            url="https://example.org/memory-analysis",
        )
        catalog["papers"].append(analysis)
        self.assertEqual(CatalogValidator(load_schema()).validate(catalog), [])

    def test_method_missing_approach_is_reported(self) -> None:
        catalog = valid_catalog()
        del catalog["papers"][1]["approach"]
        messages = messages_for(catalog)
        self.assertTrue(
            any("$.papers[1]" in m and "missing required property 'approach'" in m for m in messages),
            messages,
        )

    def test_evaluation_kind_requires_user_signal(self) -> None:
        catalog = valid_catalog()
        del catalog["papers"][0]["metrics"]
        messages = messages_for(catalog)
        self.assertTrue(any("missing required property 'metrics'" in m for m in messages), messages)

    def test_survey_missing_contribution_is_reported(self) -> None:
        catalog = valid_catalog()
        del catalog["papers"][2]["contribution"]
        messages = messages_for(catalog)
        self.assertTrue(any("missing required property 'contribution'" in m for m in messages), messages)

    def test_benchmark_with_contribution_is_forbidden(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][0]["contribution"] = "Introduces a benchmark."
        messages = messages_for(catalog)
        self.assertTrue(
            any("$.papers[0].contribution" in m and "not allowed for kind 'benchmark'" in m for m in messages),
            messages,
        )

    def test_survey_with_evaluated_on_is_forbidden(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][2]["evaluated_on"] = ["LaMP"]
        messages = messages_for(catalog)
        self.assertTrue(
            any("$.papers[2].evaluated_on" in m and "not allowed for kind 'survey'" in m for m in messages),
            messages,
        )

    def test_method_with_metrics_is_forbidden(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][1]["metrics"] = "ROUGE."
        messages = messages_for(catalog)
        self.assertTrue(any("not allowed for kind 'method'" in m for m in messages), messages)

    def test_reserved_facet_tag_is_rejected(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][0]["tags"].append("multimodal")
        messages = messages_for(catalog)
        self.assertTrue(
            any("$.papers[0].tags[2]" in m and "reserved facet tag" in m for m in messages),
            messages,
        )

    def test_topic_tags_like_long_term_memory_are_allowed(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][0]["tags"].extend(["long-term-memory", "long-context"])
        self.assertEqual(messages_for(catalog), [])

    def test_evaluated_on_must_match_catalog_name_exactly(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][1]["evaluated_on"] = ["lamp"]
        messages = messages_for(catalog)
        self.assertTrue(
            any("must match the catalog name exactly ('LaMP')" in m for m in messages),
            messages,
        )

    def test_arxiv_id_must_match_arxiv_url(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][1]["url"] = "https://arxiv.org/abs/2607.01234"
        catalog["papers"][1]["arxiv_id"] = "2607.09999"
        messages = messages_for(catalog)
        self.assertTrue(any("arxiv_id does not match url" in m for m in messages), messages)

    def test_arxiv_id_matching_versioned_pdf_url_passes(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][1]["url"] = "https://arxiv.org/pdf/2402.04401v3"
        self.assertEqual(messages_for(catalog), [])

    def test_duplicate_title_is_reported(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][2]["title"] = "  democratizing large  language models via personalized parameter-efficient fine-tuning".strip()
        messages = messages_for(catalog)
        self.assertTrue(
            any("$.papers[2].title" in m and "duplicates title" in m for m in messages),
            messages,
        )

    def test_unknown_kind_and_category_are_rejected(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][0]["kind"] = "tutorial"
        catalog["papers"][0]["category"] = "language-generation"
        messages = messages_for(catalog)
        self.assertTrue(any("$.papers[0].kind" in m and "must be one of" in m for m in messages), messages)
        self.assertTrue(any("$.papers[0].category" in m and "must be one of" in m for m in messages), messages)

    def test_v1_resource_type_field_is_rejected(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][0]["resource_type"] = "benchmark"
        messages = messages_for(catalog)
        self.assertTrue(any("additional property is not allowed" in m for m in messages), messages)

    def test_reports_schema_and_semantic_duplicates(self) -> None:
        catalog = valid_catalog()
        duplicate = copy.deepcopy(catalog["papers"][0])
        duplicate["name"] = "  lamp  "
        duplicate["tags"] = ["bad tag", "bad tag"]
        catalog["papers"].append(duplicate)

        messages = messages_for(catalog)
        self.assertTrue(any("leading or trailing whitespace" in m for m in messages))
        self.assertTrue(any("duplicate array item" in m for m in messages))
        self.assertTrue(any("required pattern" in m for m in messages))
        self.assertTrue(any("$.papers[3].name" in m and "duplicates name" in m for m in messages), messages)
        self.assertTrue(any("$.papers[3].url" in m and "duplicates URL" in m for m in messages), messages)

    def test_validate_paths_reads_utf8_json(self) -> None:
        catalog = valid_catalog()
        catalog["papers"][2]["caveat"] = "Covers only English-language work — café test."
        with tempfile.TemporaryDirectory() as directory:
            catalog_path = Path(directory) / "catalog.json"
            catalog_path.write_text(json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
            count, issues = validate_paths(catalog_path, SCHEMA_PATH)
        self.assertEqual(count, 3)
        self.assertEqual(issues, [])

    def test_cli_reports_counts_by_kind_group(self) -> None:
        import contextlib
        import io

        with tempfile.TemporaryDirectory() as directory:
            catalog_path = Path(directory) / "catalog.json"
            catalog_path.write_text(json.dumps(valid_catalog()), encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = main([str(catalog_path), "--schema", str(SCHEMA_PATH)])
        self.assertEqual(code, 0)
        self.assertEqual(
            output.getvalue().strip(),
            "Catalog validation passed: 3 papers checked "
            "(1 evaluation resources, 1 methods, 1 surveys/position/analyses).",
        )


if __name__ == "__main__":
    unittest.main()
