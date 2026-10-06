from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.render_readme import (
    anchor_map,
    CATALOG_END,
    CATALOG_START,
    CATEGORY_META,
    LENS_META,
    LENSES_END,
    LENSES_START,
    STATS_END,
    STATS_START,
    TAXONOMY_END,
    TAXONOMY_START,
    build,
    is_long_term,
    is_multimodal,
    paper_anchor,
    render_catalog,
    render_lenses,
    render_stats,
    render_taxonomy,
    replace_region,
)


ROOT = Path(__file__).resolve().parents[1]


def evaluation(name: str, **overrides: object) -> dict:
    paper = {
        "name": name,
        "year": 2024,
        "kind": "benchmark",
        "category": "personalized-generation-and-dialogue",
        "relationship": "direct",
        "status": "peer-reviewed (ACL 2024)",
        "modality": ["text"],
        "horizon": "single-turn",
        "domain": ["general"],
        "user_signal": "Public user-authored histories",
        "scale": "7 tasks",
        "metrics": "Accuracy and ROUGE",
        "caveat": "Proxy users.",
        "url": f"https://example.org/{name.lower()}",
        "tags": ["user-history"],
    }
    paper.update(overrides)
    return paper


def method(name: str, **overrides: object) -> dict:
    paper = {
        "name": name,
        "title": f"{name}: A Personalization Method",
        "year": 2025,
        "kind": "method",
        "category": "personalized-generation-and-dialogue",
        "relationship": "direct",
        "status": "preprint",
        "modality": ["text"],
        "horizon": "single-turn",
        "domain": ["general"],
        "contribution": "Adapts a model per user.",
        "approach": ["peft"],
        "caveat": "Costly per user.",
        "url": f"https://arxiv.org/abs/2501.0000{len(name)}",
        "tags": ["per-user-adaptation"],
    }
    paper.update(overrides)
    return paper


def catalog(*papers: dict) -> dict:
    return {"schema_version": "2.0.0", "last_updated": "2026-10-06", "papers": list(papers)}


FULL_README = "\n".join(
    [
        "# Title",
        STATS_START,
        STATS_END,
        TAXONOMY_START,
        TAXONOMY_END,
        LENSES_START,
        LENSES_END,
        CATALOG_START,
        CATALOG_END,
        "",
    ]
)


class ReadmeRendererTests(unittest.TestCase):
    def test_repository_readme_is_synchronized(self) -> None:
        readme = ROOT / "README.md"
        self.assertEqual(
            build(ROOT / "data" / "catalog.json", readme),
            readme.read_text(encoding="utf-8"),
        )

    def test_replacement_treats_markdown_escapes_literally(self) -> None:
        original = "before\n<!-- X:START -->old<!-- X:END -->\nafter"
        replacement = "<!-- X:START -->A \\| B<!-- X:END -->"
        self.assertIn(
            r"A \| B",
            replace_region(original, "<!-- X:START -->", "<!-- X:END -->", replacement),
        )

    def test_is_long_term_and_multimodal_rules(self) -> None:
        self.assertFalse(is_long_term({"horizon": "single-turn"}))
        self.assertFalse(is_long_term({"horizon": "multi-turn"}))
        self.assertTrue(is_long_term({"horizon": "multi-session"}))
        self.assertTrue(is_long_term({"horizon": "lifelong"}))
        self.assertFalse(is_multimodal({"modality": ["text"]}))
        self.assertTrue(is_multimodal({"modality": ["text", "image"]}))
        self.assertFalse(is_multimodal({"modality": ["text", "gui"]}))
        for modality in ("image", "video", "audio", "embodied", "sensor"):
            self.assertTrue(is_multimodal({"modality": ["text", "gui", modality]}))

    def test_paper_anchor_slug(self) -> None:
        self.assertEqual(paper_anchor({"name": "LaMP"}), "p-lamp")
        self.assertEqual(paper_anchor({"name": "PersonaMem-v2"}), "p-personamem-v2")
        self.assertEqual(paper_anchor({"name": "Persona  Bench (v1)!"}), "p-persona-bench-v1")

    def test_anchor_map_disambiguates_slug_collisions(self) -> None:
        anchors = anchor_map([evaluation("TravelPlanner+"), evaluation("TravelPlanner")])
        self.assertEqual(anchors["TravelPlanner"], "p-travelplanner")
        self.assertEqual(anchors["TravelPlanner+"], "p-travelplanner-2")

    def test_subtable_routing_by_kind_and_relationship(self) -> None:
        rendered = render_catalog(
            [
                evaluation("HybridDirect", kind="hybrid"),
                evaluation("FoundationBench", relationship="foundation"),
                method("FoundationMethod", relationship="foundation"),
            ]
        )

        def subtable(heading: str) -> str:
            return rendered.split(f"#### {heading}\n", 1)[1].split("\n\n", 1)[0]

        self.assertIn("**HybridDirect**", subtable("Benchmarks & datasets"))
        self.assertNotIn("**FoundationBench**", subtable("Benchmarks & datasets"))
        self.assertIn("**FoundationBench**", subtable("Foundations & controls"))
        self.assertIn("**FoundationMethod**", subtable("Methods"))
        self.assertNotIn("**FoundationMethod**", subtable("Foundations & controls"))

    def test_render_catalog_omits_empty_subtables(self) -> None:
        rendered = render_catalog(catalog(method("OPPU"))["papers"])
        section = rendered.split('<a id="personalized-generation-and-dialogue"></a>')[1]
        section = section.split('\n<a id="', 1)[0]
        self.assertIn("#### Methods", section)
        self.assertNotIn("#### Benchmarks & datasets", section)
        self.assertNotIn("#### Surveys, position & analysis", section)
        self.assertNotIn("#### Foundations & controls", section)
        self.assertIn('<a id="p-oppu"></a>[**OPPU**]', section)
        self.assertIn("| Category | Benchmarks & datasets | Methods | Surveys & analyses | Total |", rendered)
        self.assertIn("including foundations and controls", rendered)

    def test_render_catalog_routes_kinds_to_subtables_and_sorts(self) -> None:
        papers = [
            evaluation("Zeta", year=2023),
            evaluation("alpha", year=2023),
            evaluation("Newest", year=2026),
            evaluation("Control", relationship="adjacent", kind="substrate"),
            method("OPPU"),
            method("Survey X", kind="survey", approach=None),
        ]
        papers[-1].pop("approach")
        rendered = render_catalog(papers)
        self.assertIn("#### Benchmarks & datasets", rendered)
        self.assertIn("#### Foundations & controls", rendered)
        self.assertIn("#### Surveys, position & analysis", rendered)
        self.assertLess(rendered.index("**Newest**"), rendered.index("**alpha**"))
        self.assertLess(rendered.index("**alpha**"), rendered.index("**Zeta**"))
        self.assertLess(
            rendered.index("#### Benchmarks & datasets"),
            rendered.index("#### Foundations & controls"),
        )
        self.assertIn(
            "| [💬 Personalized Generation & Dialogue](#personalized-generation-and-dialogue) | 4 | 1 | 1 | 6 |",
            rendered,
        )

    def test_name_cell_shows_facets(self) -> None:
        paper = evaluation(
            "MMBench",
            modality=["text", "image"],
            horizon="multi-session",
            domain=["health", "education"],
            tags=["a", "b", "c", "d", "e", "f"],
        )
        rendered = render_catalog([paper])
        self.assertIn(
            '<a id="p-mmbench"></a>[**MMBench**](https://example.org/mmbench)'
            "<br><sub>multi-session · text+image · health, education</sub>"
            "<br><sub>a · b · c · d · e</sub>",
            rendered,
        )

    def test_render_lenses_counts(self) -> None:
        papers = [
            evaluation("A", horizon="multi-session", modality=["text", "image"], domain=["health"]),
            evaluation("B", horizon="lifelong", relationship="foundation"),
            method("C", approach=["peft", "retrieval"], domain=["health", "finance"]),
            evaluation("GuiOnly", modality=["text", "gui"]),
        ]
        rendered = render_lenses(papers)
        self.assertIn("<summary><b>⏳ Long-term personalization</b> · 2 papers</summary>", rendered)
        self.assertIn("<summary><b>🖼️ Multimodal personalization</b> · 1 paper</summary>", rendered)
        self.assertIn("<summary><b>🏥 Domain-specific personalization</b> · 2 papers</summary>", rendered)
        self.assertNotIn("[GuiOnly]", rendered.split("Multimodal personalization")[1].split("</details>")[0])
        self.assertIn("<summary><b>🧱 Foundations & controls</b> · 1 paper</summary>", rendered)
        self.assertIn("<summary><b>🧰 Method approaches</b> · 1 paper</summary>", rendered)
        self.assertEqual(rendered.count("<details>"), len(LENS_META))
        self.assertLess(rendered.index("#### health"), rendered.index("#### finance"))
        self.assertNotIn("#### general", rendered)
        self.assertIn("**peft** — [C](#p-c)", rendered)

    def test_taxonomy_lists_every_category(self) -> None:
        rendered = render_taxonomy([])
        self.assertIn("flowchart TB", rendered)
        self.assertIn('P["Personalized AI Research"]', rendered)
        for title, _description in CATEGORY_META.values():
            plain = title.split(" ", 1)[1].replace("&", "&amp;")
            self.assertIn(plain, rendered)
        self.assertIn("subgraph Lenses", rendered)
        self.assertEqual(len(CATEGORY_META), 10)

    def test_evaluated_on_links_known_names(self) -> None:
        papers = [
            evaluation("LaMP"),
            method("OPPU", evaluated_on=["LaMP", "Unknown Bench"]),
        ]
        rendered = render_catalog(papers)
        self.assertIn("[LaMP](#p-lamp) · Unknown Bench", rendered)

    def test_render_stats_counts_kind_groups(self) -> None:
        papers = [
            evaluation("A"),
            evaluation("B", relationship="component"),
            evaluation("C", relationship="adjacent"),
            method("D"),
            method("E", kind="position"),
            method("F", kind="analysis"),
        ]
        rendered = render_stats(catalog(*papers))
        self.assertIn("**6 papers**", rendered)
        self.assertIn(
            "**3 evaluation resources** (1 direct · 1 component · 0 foundation · 1 adjacent)",
            rendered,
        )
        self.assertIn("**1 methods**", rendered)
        self.assertIn("**1 surveys & position papers**", rendered)
        self.assertIn("**1 analyses**", rendered)

    def test_build_requires_all_four_regions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            catalog_path = Path(tmp) / "catalog.json"
            catalog_path.write_text(json.dumps(catalog(evaluation("LaMP"))), encoding="utf-8")
            readme_path = Path(tmp) / "README.md"
            readme_path.write_text(FULL_README, encoding="utf-8")
            first = build(catalog_path, readme_path)
            readme_path.write_text(first, encoding="utf-8")
            self.assertEqual(build(catalog_path, readme_path), first)

            readme_path.write_text(
                FULL_README.replace(TAXONOMY_START + "\n" + TAXONOMY_END + "\n", ""),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                build(catalog_path, readme_path)

            readme_path.write_text(FULL_README + LENSES_START + LENSES_END, encoding="utf-8")
            with self.assertRaises(ValueError):
                build(catalog_path, readme_path)


if __name__ == "__main__":
    unittest.main()
