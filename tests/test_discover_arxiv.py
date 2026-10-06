from __future__ import annotations

import io
import json
import tempfile
import unittest
import http.client
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from datetime import date, datetime, timezone
from pathlib import Path
from unittest import mock

from scripts import discover_arxiv
from scripts.discover_arxiv import (
    FeedPage,
    KnownEntries,
    Paper,
    ScanResult,
    build_date_bounded_query,
    classify_kind,
    detect_lenses,
    discover_candidates,
    fetch_feed,
    fetch_papers,
    load_known,
    main,
    parse_args,
    parse_feed,
    render_markdown,
    score_paper,
    suggest_category,
    title_matches_known_name,
)


FIXTURES = Path(__file__).parent / "fixtures"
FIXTURE = FIXTURES / "arxiv_feed.xml"
PAGE_1 = FIXTURES / "arxiv_feed_page_1.xml"
PAGE_2 = FIXTURES / "arxiv_feed_page_2.xml"
CAPPED_PAGE = FIXTURES / "arxiv_feed_cap.xml"
OVERLAP_PAGE = FIXTURES / "arxiv_feed_overlap.xml"
KINDS_FEED = FIXTURES / "arxiv_feed_kinds.xml"
EMPTY_KNOWN = KnownEntries(ids=frozenset(), names=frozenset(), titles=frozenset())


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
        candidates = discover_candidates(self.papers, EMPTY_KNOWN, self.cutoff, 8)
        self.assertEqual([item.paper.arxiv_id for item in candidates], ["2607.01234"])

    def test_filters_known_ids_and_resource_names(self) -> None:
        by_id = discover_candidates(
            self.papers,
            KnownEntries(ids=frozenset({"2607.01234"}), names=frozenset(), titles=frozenset()),
            self.cutoff,
            8,
        )
        by_title = discover_candidates(
            self.papers,
            KnownEntries(ids=frozenset(), names=frozenset({self.papers[0].title}), titles=frozenset()),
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
            known = load_known(path)
        self.assertEqual(known.ids, frozenset({"2607.01234"}))
        self.assertEqual(known.names, frozenset({"ArchivedBench"}))

    def test_markdown_is_actionable_and_carries_safety_note(self) -> None:
        candidates = discover_candidates(self.papers, EMPTY_KNOWN, self.cutoff, 8)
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

    def test_empty_page_with_remaining_results_is_retried_then_truncated(self) -> None:
        empty = (
            b'<?xml version="1.0" encoding="UTF-8"?>'
            b'<feed xmlns="http://www.w3.org/2005/Atom" '
            b'xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/">'
            b"<opensearch:totalResults>250</opensearch:totalResults></feed>"
        )
        calls: list[tuple[str, int, int]] = []
        sleeps: list[float] = []

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            calls.append((query, start, max_results))
            return empty

        scan = fetch_papers(
            "fixture query",
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            max_results=100,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=sleeps.append,
        )

        self.assertEqual(calls, [("fixture query", 0, 2), ("fixture query", 0, 2)])
        self.assertEqual(sleeps, [3.0])
        self.assertTrue(scan.truncated)
        self.assertEqual(scan.pages, 2)
        self.assertEqual(scan.scanned_results, 0)
        self.assertEqual(scan.total_results, 250)
        output = render_markdown(
            [],
            generated_at=datetime(2026, 7, 17, tzinfo=timezone.utc),
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            query="fixture query",
            scan_result=scan,
        )
        self.assertIn("[!WARNING]", output)

    def test_empty_page_retry_that_succeeds_is_not_truncated(self) -> None:
        empty = PAGE_1.read_bytes().split(b"<entry>")[0] + b"</feed>"
        responses = [empty, PAGE_1.read_bytes(), PAGE_2.read_bytes()]
        calls: list[tuple[str, int, int]] = []
        sleeps: list[float] = []

        def fetcher(query: str, start: int, max_results: int) -> bytes:
            calls.append((query, start, max_results))
            return responses[len(calls) - 1]

        scan = fetch_papers(
            "fixture query",
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
            max_results=10,
            page_size=2,
            fetcher=fetcher,
            sleep_fn=sleeps.append,
        )

        self.assertEqual(
            calls,
            [("fixture query", 0, 2), ("fixture query", 0, 2), ("fixture query", 2, 2)],
        )
        self.assertEqual(sleeps, [3.0, 3.0])
        self.assertFalse(scan.truncated)
        self.assertEqual(scan.pages, 3)
        self.assertEqual(scan.scanned_results, 3)
        self.assertEqual(
            [paper.arxiv_id for paper in scan.papers],
            ["2607.10001", "2607.10002", "2604.26996"],
        )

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

        self.assertIn("2604.26996", [paper.arxiv_id for paper in scan.papers])

    def test_gate_rejects_abstract_without_system_term(self) -> None:
        # The LUCid fixture abstract says "models" but names no AI-system term
        # (LLM, language model, agent, assistant, ...), so the v2 gate scores it 0.
        lucid = parse_feed(PAGE_2.read_bytes())[0]
        self.assertNotIn("language model", lucid.abstract.casefold())
        self.assertEqual(score_paper(lucid), (0, ()))
        self.assertEqual(discover_candidates([lucid], EMPTY_KNOWN, self.cutoff.replace(month=1), 6), [])

    def test_gate_passes_lucid_with_system_term(self) -> None:
        lucid = parse_feed(PAGE_2.read_bytes())[0]
        with_system = replace(
            lucid,
            abstract=lucid.abstract.replace(
                "whether models surface", "whether large language models surface"
            ),
        )
        score, signals = score_paper(with_system)

        self.assertGreaterEqual(score, 8)
        self.assertIn("personalization", signals)
        self.assertIn("lifelong personalization", signals)
        self.assertIn("benchmark", signals)
        self.assertIn("large language model", signals)
        candidates = discover_candidates(
            [with_system], EMPTY_KNOWN, datetime(2026, 1, 1, tzinfo=timezone.utc), 6
        )
        self.assertEqual([item.paper.arxiv_id for item in candidates], ["2604.26996"])
        self.assertEqual(candidates[0].classification.kind, "benchmark")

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


def make_paper(title: str, abstract: str, arxiv_id: str = "2607.99999") -> Paper:
    moment = datetime(2026, 7, 12, tzinfo=timezone.utc)
    return Paper(
        arxiv_id=arxiv_id,
        title=title,
        abstract=abstract,
        authors=("Test Author",),
        published=moment,
        updated=moment,
        url=f"https://arxiv.org/abs/{arxiv_id}",
        categories=("cs.CL",),
    )


class FakeResponse:
    def __init__(self, body: bytes) -> None:
        self.body = body

    def read(self) -> bytes:
        return self.body

    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, *exc: object) -> None:
        return None


def http_error(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("https://export.arxiv.org/api/query", code, "error", {}, None)


class DiscoveryV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.papers = {paper.arxiv_id: paper for paper in parse_feed(KINDS_FEED.read_bytes())}
        cls.cutoff = datetime(2026, 7, 3, tzinfo=timezone.utc)
        cls.generated_at = datetime(2026, 7, 17, tzinfo=timezone.utc)

    def assert_kind(self, arxiv_id: str, kind: str, confidence: str) -> None:
        result = classify_kind(self.papers[arxiv_id])
        self.assertEqual((result.kind, result.confidence), (kind, confidence), result)
        self.assertTrue(result.cues)

    def test_classify_kind_benchmark(self) -> None:
        self.assert_kind("2607.20001", "benchmark", "high")

    def test_classify_kind_dataset(self) -> None:
        self.assert_kind("2607.20002", "dataset", "high")

    def test_classify_kind_survey(self) -> None:
        self.assert_kind("2607.20003", "survey", "high")

    def test_classify_kind_position(self) -> None:
        self.assert_kind("2607.20004", "position", "high")

    def test_classify_kind_analysis(self) -> None:
        self.assert_kind("2607.20005", "analysis", "medium")

    def test_classify_kind_method(self) -> None:
        self.assert_kind("2607.20006", "method", "medium")

    def test_classify_kind_method_low_without_proposal_cue(self) -> None:
        paper = make_paper("Personalized Decoding for LLMs", "Personalized LLM outputs via steering.")
        result = classify_kind(paper)
        self.assertEqual((result.kind, result.confidence), ("method", "low"))

    def test_negative_signals_block_subject_driven(self) -> None:
        paper = self.papers["2607.20007"]
        score, signals = score_paper(paper)
        self.assertLess(score, 6)
        self.assertIn("subject-driven", signals)
        candidates = discover_candidates(self.papers.values(), EMPTY_KNOWN, self.cutoff, 6)
        self.assertNotIn("2607.20007", [item.paper.arxiv_id for item in candidates])
        self.assertEqual(len(candidates), 6)

    def test_gate_requires_system_signal(self) -> None:
        paper = make_paper(
            "A Benchmark for Personalized Recommendation",
            "We introduce a personalized benchmark built from user preference logs.",
        )
        self.assertEqual(score_paper(paper), (0, ()))
        with_system = make_paper(paper.title, paper.abstract + " We test large language models.")
        score, signals = score_paper(with_system)
        self.assertGreaterEqual(score, 6)
        self.assertIn("large language model", signals)

    def test_detect_lenses_multimodal_long_term_health(self) -> None:
        paper = make_paper(
            "Personalized Vision-Language Assistants for Patients",
            "A multimodal LLM keeps long-term memory of clinical visits.",
        )
        lenses = detect_lenses(paper)
        for lens in ("multimodal", "long-term", "health"):
            self.assertIn(lens, lenses)
        self.assertNotIn("finance", lenses)
        self.assertEqual(
            detect_lenses(make_paper("Personalized LLM writing", "Style transfer for users.")),
            (),
        )

    def test_suggest_category_examples(self) -> None:
        def guess(title: str, abstract: str) -> str:
            paper = make_paper(title, abstract)
            return suggest_category(paper, classify_kind(paper).kind, detect_lenses(paper))

        self.assertEqual(
            guess(
                "Privacy Leakage in Personalized LLMs",
                "Personalized assistants leak private attributes and enable privacy harm.",
            ),
            "safety-privacy-and-appropriateness",
        )
        self.assertEqual(
            guess(
                "Personalized Mobile GUI Agents",
                "An LLM agent operates smartphone apps through the GUI following user habits.",
            ),
            "personalized-web-gui-and-embodied-agents",
        )
        self.assertEqual(
            guess(
                "LLM-Based Personalized Recommendation for Shopping",
                "We recommend products to shoppers with a large language model.",
            ),
            "recommendation-search-and-decision-support",
        )
        self.assertEqual(
            guess(
                "Aligning LLMs with User Preferences",
                "Personalized reward models capture each user's preference.",
            ),
            "preference-elicitation-and-alignment",
        )
        self.assertEqual(
            guess("Personalized Headline Generation", "LLMs write headlines in each reader's style."),
            "personalized-generation-and-dialogue",
        )
        self.assertEqual(
            guess(
                "Personalized Image Captioning with VLMs",
                "A vision-language model produces captions for each user's photos.",
            ),
            "multimodal-personalization",
        )

    def test_load_known_includes_titles(self) -> None:
        catalog = {
            "papers": [
                {
                    "name": "PEFT-U",
                    "title": "One Adapter Per User for Personalized LLM Agents",
                    "url": "https://arxiv.org/abs/2607.20006",
                },
                {"name": "NoTitle", "url": "https://example.org/x", "arxiv_id": "2601.00001"},
            ]
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            path.write_text(json.dumps(catalog), encoding="utf-8")
            known = load_known(path)
        self.assertEqual(known.ids, frozenset({"2607.20006", "2601.00001"}))
        self.assertEqual(known.names, frozenset({"PEFT-U", "NoTitle"}))
        self.assertEqual(
            known.titles, frozenset({"One Adapter Per User for Personalized LLM Agents"})
        )

    def test_dedup_by_title(self) -> None:
        known = KnownEntries(
            ids=frozenset(),
            names=frozenset(),
            titles=frozenset({"a survey of personalized large-language models"}),
        )
        candidates = discover_candidates(self.papers.values(), known, self.cutoff, 6)
        ids = [item.paper.arxiv_id for item in candidates]
        self.assertNotIn("2607.20003", ids)
        self.assertIn("2607.20006", ids)

    def test_candidate_carries_classification(self) -> None:
        candidates = discover_candidates(self.papers.values(), EMPTY_KNOWN, self.cutoff, 6)
        by_id = {item.paper.arxiv_id: item for item in candidates}
        benchmark = by_id["2607.20001"]
        self.assertEqual(benchmark.classification.kind, "benchmark")
        self.assertIn("long-term", benchmark.lenses)
        self.assertEqual(
            benchmark.category_guess, "long-term-memory-and-lifelong-personalization"
        )

    def test_fetch_feed_retries_on_406_then_succeeds(self) -> None:
        sleeps: list[float] = []
        requests: list[object] = []

        def opener(request: object, timeout: int) -> FakeResponse:
            requests.append(request)
            if len(requests) == 1:
                raise http_error(406)
            return FakeResponse(b"<feed/>")

        with redirect_stderr(io.StringIO()):
            body = fetch_feed("q", 0, 10, opener=opener, sleep_fn=sleeps.append)
        self.assertEqual(body, b"<feed/>")
        self.assertEqual(sleeps, [5])
        self.assertEqual(len(requests), 2)
        self.assertEqual(requests[0].get_header("Accept"), "application/atom+xml")
        self.assertIn("awesome-personalized-ai-benchmarks", requests[0].get_header("User-agent"))

    def test_fetch_feed_gives_up_after_three_attempts(self) -> None:
        sleeps: list[float] = []
        calls: list[int] = []

        def opener(request: object, timeout: int) -> FakeResponse:
            calls.append(timeout)
            if len(calls) == 1:
                raise TimeoutError("slow")
            if len(calls) == 2:
                raise http_error(503)
            raise urllib.error.URLError("down")

        with self.assertRaises(urllib.error.URLError), redirect_stderr(io.StringIO()):
            fetch_feed("q", 0, 10, opener=opener, sleep_fn=sleeps.append)
        self.assertEqual(len(calls), 3)
        self.assertEqual(calls[0], 60)
        self.assertEqual(sleeps, [5, 15])

    def test_fetch_feed_retries_dropped_connections(self) -> None:
        sleeps: list[float] = []
        calls: list[int] = []

        def opener(request: object, timeout: int) -> FakeResponse:
            calls.append(timeout)
            if len(calls) == 1:
                raise http.client.RemoteDisconnected("closed")
            if len(calls) == 2:
                raise ConnectionResetError("reset")
            return FakeResponse(b"<feed/>")

        with redirect_stderr(io.StringIO()):
            body = fetch_feed("q", 0, 10, opener=opener, sleep_fn=sleeps.append)
        self.assertEqual(body, b"<feed/>")
        self.assertEqual(sleeps, [5, 15])

    def test_fetch_feed_retries_incomplete_read(self) -> None:
        sleeps: list[float] = []
        calls: list[int] = []

        def opener(request: object, timeout: int) -> FakeResponse:
            calls.append(timeout)
            if len(calls) == 1:
                raise http.client.IncompleteRead(b"partial")
            return FakeResponse(b"<feed/>")

        with redirect_stderr(io.StringIO()):
            body = fetch_feed("q", 0, 10, opener=opener, sleep_fn=sleeps.append)
        self.assertEqual(body, b"<feed/>")
        self.assertEqual(sleeps, [5])

    def test_fetch_feed_does_not_retry_404(self) -> None:
        sleeps: list[float] = []
        calls: list[int] = []

        def opener(request: object, timeout: int) -> FakeResponse:
            calls.append(timeout)
            raise http_error(404)

        with self.assertRaises(urllib.error.HTTPError) as raised:
            fetch_feed("q", 0, 10, opener=opener, sleep_fn=sleeps.append)
        self.assertEqual(raised.exception.code, 404)
        self.assertEqual(len(calls), 1)
        self.assertEqual(sleeps, [])

    def render(self, kinds: tuple[str, ...] | None = None) -> str:
        candidates = discover_candidates(self.papers.values(), EMPTY_KNOWN, self.cutoff, 6)
        return render_markdown(
            candidates, self.generated_at, self.cutoff, "fixture query", kinds=kinds
        )

    def test_render_markdown_groups_by_kind(self) -> None:
        output = self.render()
        self.assertRegex(output, r"(?m)^Candidates: \*\*6\*\*")
        self.assertIn("Kinds: benchmark/dataset 2 · method 1 · survey/position/analysis 3", output)
        bench = output.index("### Benchmarks & datasets (2)")
        methods = output.index("### Methods (1)")
        others = output.index("### Surveys, position & analysis (3)")
        self.assertLess(bench, methods)
        self.assertLess(methods, others)
        self.assertLess(bench, output.index("- [ ] **[PersonaX-Bench"))
        self.assertLess(methods, output.index("- [ ] **[PEFT-U"))
        self.assertLess(others, output.index("- [ ] **[A Survey of Personalized"))
        self.assertIn(
            "  - Kind guess: benchmark (high) · Category guess: "
            "`long-term-memory-and-lifelong-personalization` · Lenses: long-term, agent",
            output,
        )
        self.assertIn("Lenses: none", output)
        self.assertEqual(output.count("\n- [ ] **["), 6)
        self.assertNotIn("Subject-driven", output)

    def test_kinds_filter(self) -> None:
        output = self.render(kinds=("survey", "position", "analysis"))
        self.assertRegex(output, r"(?m)^Candidates: \*\*3\*\*")
        self.assertIn("### Surveys, position & analysis (3)", output)
        self.assertNotIn("### Methods", output)
        self.assertNotIn("### Benchmarks & datasets", output)
        self.assertNotIn("PEFT-U", output)
        self.assertEqual(output.count("\n- [ ] **["), 3)
        bench_only = self.render(kinds=("dataset",))
        self.assertRegex(bench_only, r"(?m)^Candidates: \*\*1\*\*")
        self.assertIn("PrefCorpus", bench_only)
        self.assertNotIn("PersonaX-Bench", bench_only)

    def run_main(self, extra: list[str]) -> tuple[int, str, str]:
        with tempfile.TemporaryDirectory() as directory:
            catalog = Path(directory) / "catalog.json"
            catalog.write_text(json.dumps({"papers": []}), encoding="utf-8")
            output_path = Path(directory) / "report.md"
            stdout, stderr = io.StringIO(), io.StringIO()
            fake = lambda query, start, max_results: CAPPED_PAGE.read_bytes()
            with mock.patch.object(discover_arxiv, "fetch_feed", fake), redirect_stdout(
                stdout
            ), redirect_stderr(stderr):
                code = main(
                    [
                        "--catalog",
                        str(catalog),
                        "--today",
                        "2026-07-17",
                        "--max-results",
                        "2",
                        "--page-size",
                        "2",
                        "--output",
                        str(output_path),
                        *extra,
                    ]
                )
            report = output_path.read_text(encoding="utf-8")
        return code, report, stderr.getvalue()

    def test_main_truncation_exits_zero_by_default(self) -> None:
        code, report, stderr = self.run_main([])
        self.assertEqual(code, 0)
        self.assertIn("[!WARNING]", report)
        self.assertIn("max-results", stderr)

    def test_main_truncation_exits_three_with_flag(self) -> None:
        code, report, stderr = self.run_main(["--fail-on-truncation"])
        self.assertEqual(code, 3)
        self.assertIn("[!WARNING]", report)
        self.assertIn("max-results", stderr)

    def test_main_rejects_unknown_kind(self) -> None:
        with redirect_stderr(io.StringIO()):
            self.assertEqual(main(["--kinds", "benchmark,blog"]), 2)

    def test_parse_args_defaults(self) -> None:
        args = parse_args([])
        self.assertEqual(args.max_results, 2000)
        self.assertEqual(args.page_size, 100)
        self.assertEqual(args.minimum_score, 6)
        self.assertFalse(args.fail_on_truncation)
        self.assertIsNone(args.kinds)
        self.assertEqual(args.catalog, Path("data/catalog.json"))

    def test_default_query_has_three_clauses(self) -> None:
        query = discover_arxiv.DEFAULT_QUERY
        self.assertIn('all:"user memory"', query)
        self.assertIn('all:"chatbot"', query)
        self.assertIn("cat:cs.RO", query)
        self.assertEqual(query.count(") AND ("), 2)


class HeuristicTighteningTests(unittest.TestCase):
    def kind(self, title: str, abstract: str) -> tuple[str, str]:
        result = classify_kind(make_paper(title, abstract))
        return result.kind, result.confidence

    def test_method_medium_for_named_proposal_phrasing(self) -> None:
        self.assertEqual(
            self.kind(
                "ProTTT: Test-Time Training for User Memory",
                "We propose ProTTT, which learns semantic user memory for personalized LLMs.",
            ),
            ("method", "medium"),
        )
        self.assertEqual(
            self.kind(
                "PrefRouter",
                "In this work we develop PrefRouter, routing each user to a personalized LLM.",
            ),
            ("method", "medium"),
        )
        self.assertEqual(
            self.kind("Personalized Decoding", "Personalized LLM outputs via steering."),
            ("method", "low"),
        )

    def test_weak_position_title_cue_needs_abstract_support(self) -> None:
        self.assertEqual(
            self.kind(
                "Rethinking Personalized Generation",
                "We propose a test-time alignment method using factorized ranking models.",
            ),
            ("method", "medium"),
        )
        self.assertEqual(
            self.kind(
                "Rethinking Personalization for LLM Assistants",
                "Personalization is often treated as unconditionally good. We argue that assistants must ask first.",
            ),
            ("position", "high"),
        )
        self.assertEqual(
            self.kind(
                "Towards a Personalized Assistant",
                "Personal assistants matter. This paper discusses design goals.",
            ),
            ("method", "low"),
        )

    def test_weak_position_cue_with_benchmark_falls_through(self) -> None:
        self.assertEqual(
            self.kind(
                "Rethinking Personalization Evaluation",
                "We argue current tests are flawed and introduce a new benchmark for personalized LLMs.",
            ),
            ("benchmark", "medium"),
        )

    def test_strong_position_cues_suffice_alone(self) -> None:
        self.assertEqual(
            self.kind(
                "Position: Personalization Needs Better Benchmarks",
                "We propose a benchmark agenda for personalized LLMs.",
            ),
            ("position", "high"),
        )
        self.assertEqual(
            self.kind(
                "A Position Paper on Personal Agents",
                "We propose design principles for personal agents.",
            ),
            ("position", "high"),
        )

    def test_benchmark_has_priority_over_analysis(self) -> None:
        self.assertEqual(
            self.kind(
                "How Well Do LLMs Remember Users?",
                "We introduce a benchmark of user histories. We measure recall and we analyze failure modes.",
            ),
            ("benchmark", "medium"),
        )
        self.assertEqual(
            self.kind(
                "How Well Do LLMs Remember Users?",
                "We measure recall of user histories and we analyze failure modes.",
            ),
            ("analysis", "medium"),
        )

    def test_bare_benchmark_mention_does_not_make_benchmark(self) -> None:
        self.assertEqual(
            self.kind(
                "Adaptive Preference Steering for Personalized LLMs",
                "We propose PrefSteer, a steering approach for personalized LLMs. "
                "We evaluate our method on standard benchmark datasets.",
            ),
            ("method", "medium"),
        )

    def test_abstract_introduce_pattern_makes_benchmark_medium(self) -> None:
        result = classify_kind(
            make_paper(
                "Do Personalized Agents Remember You?",
                "We introduce FooBench, a benchmark for personalized agents built on LLMs.",
            )
        )
        self.assertEqual((result.kind, result.confidence), ("benchmark", "medium"))

    def test_lens_cues_ignore_substring_false_hits(self) -> None:
        # (lens that must NOT fire, abstract containing only a look-alike word)
        negative_cases = {
            "decoding": ("code", "Decoding-time alignment steers personalized LLM outputs."),
            "encoding": ("code", "A personalized LLM uses an encoding of user preferences."),
            "revision": ("multimodal", "Personalized LLM drafts improve after revision."),
            "provision": ("multimodal", "The provision of personalized LLM answers."),
            "visualization": ("multimodal", "Personalized LLM output with visualization of results."),
            "imagine": ("multimodal", "Imagine a personalized LLM that remembers you."),
            "toolkit": ("agent", "A personalized LLM toolkit for researchers."),
            "webinar": ("agent", "Personalized LLM summaries of each webinar."),
            "harmonized": ("safety-privacy", "Harmonized personalized LLM responses."),
            "lawful": ("legal", "A lawful personalized LLM workflow."),
            "compliance": ("legal", "Personalized LLM instruction compliance."),
            "patiently": ("health", "The personalized LLM waits patiently for user input."),
        }
        for word, (lens, abstract) in negative_cases.items():
            with self.subTest(word=word):
                self.assertNotIn(lens, detect_lenses(make_paper("Personalized LLMs", abstract)))

    def test_lens_cues_still_fire_on_real_terms(self) -> None:
        positive_cases = {
            "code": "Personalized coding assistants write code.",
            "multimodal": "Personalized vision-language assistants caption images.",
            "agent": "Personalized web agents call a tool.",
            "health": "A personalized LLM for patients.",
            "education": "A personalized LLM for learners.",
            "legal": "Personalized LLM advice on the law.",
        }
        for lens, abstract in positive_cases.items():
            with self.subTest(lens=lens):
                self.assertIn(lens, detect_lenses(make_paper("Personalized LLMs", abstract)))

    def test_findings_call_for_is_analysis_not_position(self) -> None:
        self.assertEqual(
            self.kind(
                "Personalization Failures in LLMs",
                "We study personalization in 13 LLMs. Our findings call for better evaluation.",
            ),
            ("analysis", "medium"),
        )

    def test_which_we_call_is_not_position(self) -> None:
        kind, _ = self.kind(
            "Foo: Personalized Retrieval for LLMs",
            "Our retrieval scheme, which we call Foo, improves personalized LLM answers.",
        )
        self.assertNotEqual(kind, "position")

    def test_analysis_cue_beats_abstract_position_cue(self) -> None:
        self.assertEqual(
            self.kind(
                "Rethinking Personalization in LLMs",
                "We study personalization in 13 LLMs and we argue that current practice is harmful.",
            ),
            ("analysis", "medium"),
        )

    def test_benchmark_noun_without_article_is_method(self) -> None:
        self.assertEqual(
            self.kind(
                "PrefSteer: Steering Personalized LLMs",
                "We propose PrefSteer, which outperforms baselines on the LaMP benchmark.",
            ),
            ("method", "medium"),
        )
        self.assertEqual(
            self.kind(
                "Personalized Tool Agents",
                "We build a suite of personalized tools for LLM agents.",
            ),
            ("method", "medium"),
        )

    def test_title_benchmark_word_forms(self) -> None:
        for title in (
            "PersonaBench: Evaluating Personalized LLM Agents",
            "Benchmarking Personalized LLM Assistants",
            "Personalization Benchmarks for LLMs",
        ):
            with self.subTest(title=title):
                self.assertEqual(
                    self.kind(title, "Personalized LLM agents are tested on user tasks."),
                    ("benchmark", "high"),
                )

    def test_persona_signal_is_whole_word(self) -> None:
        _, signals = score_paper(
            make_paper("Personalized LLM Agents", "A personal assistant LLM for each user.")
        )
        self.assertNotIn("persona", signals)
        _, signals = score_paper(
            make_paper("Persona-Conditioned LLM Agents", "LLM agents adopt user personas.")
        )
        self.assertIn("persona", signals)

    def test_lifelong_learning_without_personalization_scores_zero(self) -> None:
        paper = make_paper(
            "Lifelong Learning for Large Language Models",
            "We study lifelong learning for large language models across evolving task streams.",
        )
        self.assertEqual(score_paper(paper), (0, ()))
        _, signals = score_paper(
            make_paper("Lifelong Personalization of LLM Assistants", "LLM assistants adapt.")
        )
        self.assertIn("lifelong personalization", signals)

    def test_research_does_not_count_as_search(self) -> None:
        paper = make_paper(
            "Personalized LLM Writing", "Prior research on personalized text generation with LLMs."
        )
        self.assertEqual(
            suggest_category(paper, "method", detect_lenses(paper)),
            "personalized-generation-and-dialogue",
        )


if __name__ == "__main__":
    unittest.main()
