from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from datetime import date, datetime, timezone
from pathlib import Path

from scripts.discover_arxiv import (
    FeedPage,
    ScanResult,
    build_date_bounded_query,
    discover_candidates,
    fetch_papers,
    load_known,
    parse_args,
    parse_feed,
    render_markdown,
    score_paper,
    title_matches_known_name,
)


FIXTURES = Path(__file__).parent / "fixtures"
FIXTURE = FIXTURES / "arxiv_feed.xml"
PAGE_1 = FIXTURES / "arxiv_feed_page_1.xml"
PAGE_2 = FIXTURES / "arxiv_feed_page_2.xml"
CAPPED_PAGE = FIXTURES / "arxiv_feed_cap.xml"
OVERLAP_PAGE = FIXTURES / "arxiv_feed_overlap.xml"


class ArxivDiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.papers = parse_feed(FIXTURE.read_bytes())
        cls.cutoff = datetime(2026, 7, 3, tzinfo=timezone.utc)

    def test_feed_parsing(self) -> None:
        self.assertEqual(len(self.papers), 2)
        self.assertEqual(self.papers[0].arxiv_id, "2607.01234")
        self.assertEqual(self.papers[0].categories, ("cs.CL", "cs.AI"))

    def test_feed_page_contract_carries_scan_metadata(self) -> None:
        page = FeedPage(
            papers=tuple(self.papers),
            total_results=2,
            raw_entry_count=2,
        )
        self.assertEqual(page.total_results, 2)
        self.assertEqual(page.raw_entry_count, 2)
        self.assertEqual(len(page.papers), 2)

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

    def test_date_bounded_query_uses_inclusive_utc_window(self) -> None:
        bounded = build_date_bounded_query(
            "all:personalization",
            cutoff=datetime(2024, 1, 1, tzinfo=timezone.utc),
            generated_at=datetime(2026, 7, 17, tzinfo=timezone.utc),
        )
        self.assertEqual(
            bounded,
            "(all:personalization) AND "
            "submittedDate:[202401010000 TO 202607172359]",
        )

    def test_paginated_fetch_collects_pages_and_waits_between_requests(self) -> None:
        calls: list[tuple[str, int, int]] = []
        sleeps: list[float] = []
        pages = {
            0: PAGE_1.read_bytes(),
            2: PAGE_2.read_bytes(),
        }

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            calls.append((query, start, max_results))
            return pages[start]

        scan = fetch_papers(
            "fixture query",
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            max_results=10,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=sleeps.append,
        )

        self.assertEqual(calls, [("fixture query", 0, 2), ("fixture query", 2, 2)])
        self.assertEqual(sleeps, [3.0])
        self.assertEqual(
            [paper.arxiv_id for paper in scan.papers],
            ["2607.10001", "2607.10002", "2604.26996"],
        )
        self.assertEqual(scan.scanned_results, 3)
        self.assertEqual(scan.total_results, 3)
        self.assertEqual(scan.pages, 2)
        self.assertFalse(scan.truncated)

    def test_paginated_fetch_marks_total_cap_as_truncated(self) -> None:
        calls: list[tuple[str, int, int]] = []
        sleeps: list[float] = []

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            calls.append((query, start, max_results))
            return CAPPED_PAGE.read_bytes()

        scan = fetch_papers(
            "fixture query",
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            max_results=2,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=sleeps.append,
        )

        self.assertEqual(calls, [("fixture query", 0, 2)])
        self.assertEqual(sleeps, [])
        self.assertEqual(scan.scanned_results, 2)
        self.assertEqual(scan.total_results, 5)
        self.assertEqual(scan.pages, 1)
        self.assertTrue(scan.truncated)

    def test_paginated_fetch_uses_short_final_request(self) -> None:
        calls: list[tuple[str, int, int]] = []
        sleeps: list[float] = []
        pages = {
            0: PAGE_1.read_bytes(),
            2: PAGE_2.read_bytes(),
        }

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            calls.append((query, start, max_results))
            return pages[start]

        scan = fetch_papers(
            "fixture query",
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            max_results=3,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=sleeps.append,
        )

        self.assertEqual(calls, [("fixture query", 0, 2), ("fixture query", 2, 1)])
        self.assertEqual(sleeps, [3.0])
        self.assertEqual(scan.scanned_results, 3)
        self.assertFalse(scan.truncated)

    def test_paginated_fetch_deduplicates_overlapping_pages(self) -> None:
        calls: list[tuple[str, int, int]] = []
        first_page = PAGE_1.read_bytes().replace(
            b"<opensearch:totalResults>3</opensearch:totalResults>",
            b"<opensearch:totalResults>4</opensearch:totalResults>",
        )
        pages = {0: first_page, 2: OVERLAP_PAGE.read_bytes()}

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            calls.append((query, start, max_results))
            return pages[start]

        scan = fetch_papers(
            "fixture query",
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            max_results=10,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=lambda _: None,
        )

        self.assertEqual(calls, [("fixture query", 0, 2), ("fixture query", 2, 2)])
        self.assertEqual(scan.scanned_results, 4)
        self.assertEqual(
            [paper.arxiv_id for paper in scan.papers],
            ["2607.10001", "2607.10002", "2604.26996"],
        )
        self.assertFalse(scan.truncated)

    def test_historical_scan_reaches_lucid_beyond_first_page(self) -> None:
        pages = {0: PAGE_1.read_bytes(), 2: PAGE_2.read_bytes()}

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            return pages[start]

        cutoff = datetime(2026, 1, 1, tzinfo=timezone.utc)
        scan = fetch_papers(
            "fixture query",
            cutoff=cutoff,
            max_results=10,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=lambda _: None,
        )
        candidates = discover_candidates(scan.papers, set(), set(), cutoff, 8)

        self.assertIn("2604.26996", [item.paper.arxiv_id for item in candidates])

    def test_lucid_passes_candidate_scoring(self) -> None:
        lucid = parse_feed(PAGE_2.read_bytes())[0]
        score, signals = score_paper(lucid)

        self.assertGreaterEqual(score, 8)
        self.assertIn("personalization", signals)
        self.assertIn("benchmark", signals)
        self.assertIn("evaluation", signals)

    def test_start_date_and_lookback_are_mutually_exclusive(self) -> None:
        args = parse_args(
            [
                "--start-date",
                "2024-01-01",
                "--max-results",
                "5000",
                "--page-size",
                "250",
            ]
        )
        self.assertEqual(args.start_date, date(2024, 1, 1))
        self.assertEqual(args.max_results, 5000)
        self.assertEqual(args.page_size, 250)

        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            parse_args(
                [
                    "--start-date",
                    "2024-01-01",
                    "--lookback-days",
                    "14",
                ]
            )

    def test_markdown_reports_truncated_scan_coverage(self) -> None:
        scan = ScanResult(
            papers=(),
            scanned_results=100,
            total_results=250,
            pages=1,
            truncated=True,
        )
        output = render_markdown(
            [],
            generated_at=datetime(2026, 7, 17, tzinfo=timezone.utc),
            cutoff=datetime(2024, 1, 1, tzinfo=timezone.utc),
            query="fixture query",
            scan_result=scan,
        )

        self.assertIn("100", output)
        self.assertIn("250", output)
        self.assertIn("truncated", output.casefold())


if __name__ == "__main__":
    unittest.main()
