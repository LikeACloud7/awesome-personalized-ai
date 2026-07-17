from __future__ import annotations

import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.discover_arxiv import (
    discover_candidates,
    load_known,
    parse_feed,
    render_markdown,
    title_matches_known_name,
)


FIXTURE = Path(__file__).parent / "fixtures" / "arxiv_feed.xml"


class ArxivDiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.papers = parse_feed(FIXTURE.read_bytes())
        cls.cutoff = datetime(2026, 7, 3, tzinfo=timezone.utc)

    def test_feed_parsing(self) -> None:
        self.assertEqual(len(self.papers), 2)
        self.assertEqual(self.papers[0].arxiv_id, "2607.01234")
        self.assertEqual(self.papers[0].categories, ("cs.CL", "cs.AI"))

    def test_filters_generic_papers(self) -> None:
        candidates = discover_candidates(self.papers, set(), set(), self.cutoff, 8)
        self.assertEqual([item.paper.arxiv_id for item in candidates], ["2607.01234"])

    def test_filters_known_ids_and_resource_names(self) -> None:
        by_id = discover_candidates(self.papers, {"2607.01234"}, set(), self.cutoff, 8)
        by_title = discover_candidates(
            self.papers,
            set(),
            {self.papers[0].title},
            self.cutoff,
            8,
        )
        self.assertEqual(by_id, [])
        self.assertEqual(by_title, [])

    def test_matches_name_at_title_boundary_without_hiding_followups(self) -> None:
        self.assertTrue(title_matches_known_name("HiCUPID: A Benchmark", {"HiCUPID"}))
        self.assertTrue(title_matches_known_name("BEAM — A Memory Benchmark", {"BEAM"}))
        self.assertFalse(title_matches_known_name("LaMP-QA: Long-form QA", {"LaMP"}))
        self.assertFalse(title_matches_known_name("PersonaMem: User Memory", {"PERSONA"}))

    def test_load_known_retains_arxiv_id_with_archival_url(self) -> None:
        catalog = {
            "benchmarks": [
                {
                    "name": "ArchivedBench",
                    "url": "https://example.org/proceedings/archived-bench",
                    "arxiv_id": "2607.01234",
                }
            ]
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            path.write_text(json.dumps(catalog), encoding="utf-8")
            known_ids, known_names = load_known(path)
        self.assertEqual(known_ids, {"2607.01234"})
        self.assertEqual(known_names, {"ArchivedBench"})

    def test_markdown_is_actionable_and_carries_safety_note(self) -> None:
        candidates = discover_candidates(self.papers, set(), set(), self.cutoff, 8)
        output = render_markdown(
            candidates,
            generated_at=datetime(2026, 7, 17, tzinfo=timezone.utc),
            cutoff=self.cutoff,
            query="fixture query",
        )
        self.assertIn("- [ ] **[A Fresh Benchmark", output)
        self.assertIn("manual", output.lower())
        self.assertIn("fixture query", output)


if __name__ == "__main__":
    unittest.main()
