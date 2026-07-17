#!/usr/bin/env python3
"""Discover recent arXiv candidates for manual catalog review.

This script never changes the catalog. It fetches (or reads) an Atom feed,
filters likely personalization-evaluation papers, removes known arXiv IDs and
exact resource-name matches, and emits a Markdown triage report.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Callable, Iterable


ARXIV_API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"
OPENSEARCH = "{http://a9.com/-/spec/opensearch/1.1/}"
ARXIV_ID_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|arXiv:\s*)(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
REQUEST_DELAY_SECONDS = 3.0

PERSONALIZATION_SIGNALS: dict[str, int] = {
    "personalized": 5,
    "personalised": 5,
    "personalization": 5,
    "personalisation": 5,
    "personal agent": 4,
    "user preference": 4,
    "user profile": 4,
    "personal memory": 4,
    "individual preference": 4,
    "long-term user": 3,
    "longitudinal user": 3,
    "persona": 2,
    "long-term memory": 1,
}

EVALUATION_SIGNALS: dict[str, int] = {
    "benchmark": 5,
    "evaluation": 3,
    "evaluate": 3,
    "dataset": 2,
    "testbed": 3,
    "leaderboard": 3,
}

SYSTEM_SIGNALS: dict[str, int] = {
    "large language model": 2,
    "language model": 1,
    "llm": 2,
    "agent": 2,
    "assistant": 1,
    "tool use": 1,
    "tool-use": 1,
}

DEFAULT_QUERY = (
    '(all:"personalized" OR all:"personalised" OR all:"personalization" '
    'OR all:"user preference" OR all:"user profile" OR all:"personal agent" '
    'OR all:"personal memory" OR all:"long-term memory") '
    'AND (all:"benchmark" OR all:"evaluation" OR all:"dataset")'
)


@dataclass(frozen=True)
class Paper:
    arxiv_id: str
    title: str
    abstract: str
    authors: tuple[str, ...]
    published: datetime
    updated: datetime
    url: str
    categories: tuple[str, ...]


@dataclass(frozen=True)
class Candidate:
    paper: Paper
    score: int
    signals: tuple[str, ...]


@dataclass(frozen=True)
class FeedPage:
    papers: tuple[Paper, ...]
    total_results: int | None
    raw_entry_count: int


@dataclass(frozen=True)
class ScanResult:
    papers: tuple[Paper, ...]
    scanned_results: int
    total_results: int | None
    pages: int
    truncated: bool


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.casefold()).strip()


def extract_arxiv_id(text: str) -> str | None:
    match = ARXIV_ID_RE.search(text)
    return match.group(1) if match else None


def parse_datetime(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def parse_feed_page(xml_data: bytes) -> FeedPage:
    root = ET.fromstring(xml_data)
    papers: list[Paper] = []
    entries = root.findall(f"{ATOM}entry")
    for entry in entries:
        id_text = entry.findtext(f"{ATOM}id", default="")
        arxiv_id = extract_arxiv_id(id_text)
        if not arxiv_id:
            continue
        title = " ".join(entry.findtext(f"{ATOM}title", default="").split())
        abstract = " ".join(entry.findtext(f"{ATOM}summary", default="").split())
        authors = tuple(
            " ".join(author.findtext(f"{ATOM}name", default="").split())
            for author in entry.findall(f"{ATOM}author")
        )
        categories = tuple(
            category.attrib.get("term", "")
            for category in entry.findall(f"{ATOM}category")
            if category.attrib.get("term")
        )
        papers.append(
            Paper(
                arxiv_id=arxiv_id,
                title=title,
                abstract=abstract,
                authors=authors,
                published=parse_datetime(entry.findtext(f"{ATOM}published", default="")),
                updated=parse_datetime(entry.findtext(f"{ATOM}updated", default="")),
                url=f"https://arxiv.org/abs/{arxiv_id}",
                categories=categories,
            )
        )
    total_text = root.findtext(f"{OPENSEARCH}totalResults")
    total_results = int(total_text) if total_text and total_text.strip().isdigit() else None
    return FeedPage(
        papers=tuple(papers),
        total_results=total_results,
        raw_entry_count=len(entries),
    )


def parse_feed(xml_data: bytes) -> list[Paper]:
    """Parse papers from one Atom page (backwards-compatible helper)."""

    return list(parse_feed_page(xml_data).papers)


def fetch_feed(query: str, start: int, max_results: int, timeout: int = 30) -> bytes:
    parameters = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": start,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )
    request = urllib.request.Request(
        f"{ARXIV_API}?{parameters}",
        headers={
            "User-Agent": (
                "awesome-personalized-ai-benchmarks/1.0 "
                "(https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks)"
            )
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def build_date_bounded_query(query: str, cutoff: datetime, generated_at: datetime) -> str:
    """Add an inclusive UTC submitted-date range to an arXiv query."""

    if cutoff > generated_at:
        raise ValueError("cutoff must not be later than generated_at")
    start = cutoff.astimezone(timezone.utc).strftime("%Y%m%d0000")
    end = generated_at.astimezone(timezone.utc).strftime("%Y%m%d2359")
    return f"({query}) AND submittedDate:[{start} TO {end}]"


def fetch_papers(
    query: str,
    cutoff: datetime,
    max_results: int,
    page_size: int,
    fetcher: Callable[[str, int, int], bytes] = fetch_feed,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> ScanResult:
    """Fetch a date-bounded arXiv query across pages without silent truncation."""

    if max_results < 1:
        raise ValueError("max_results must be positive")
    if not 1 <= page_size <= 2000:
        raise ValueError("page_size must be between 1 and 2000")

    papers_by_id: dict[str, Paper] = {}
    scanned_results = 0
    total_results: int | None = None
    pages = 0
    truncated = False
    start = 0

    while scanned_results < max_results:
        if pages:
            sleep_fn(REQUEST_DELAY_SECONDS)
        requested = min(page_size, max_results - scanned_results)
        page = parse_feed_page(fetcher(query, start, requested))
        pages += 1
        if page.total_results is not None:
            total_results = page.total_results

        for paper in page.papers:
            if paper.published >= cutoff:
                papers_by_id.setdefault(paper.arxiv_id, paper)

        raw_count = page.raw_entry_count
        scanned_results += raw_count
        start += raw_count
        reached_cutoff = any(paper.published < cutoff for paper in page.papers)
        exhausted_page = raw_count == 0 or raw_count < requested
        exhausted_total = total_results is not None and start >= total_results

        if reached_cutoff or exhausted_page or exhausted_total:
            break
        if scanned_results >= max_results:
            truncated = total_results is None or start < total_results
            break

    return ScanResult(
        papers=tuple(papers_by_id.values()),
        scanned_results=scanned_results,
        total_results=total_results,
        pages=pages,
        truncated=truncated,
    )


def load_known(catalog_path: Path) -> tuple[set[str], set[str]]:
    with catalog_path.open(encoding="utf-8") as handle:
        catalog = json.load(handle)
    records = catalog.get("benchmarks", [])
    known_ids: set[str] = set()
    known_names: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            continue
        name = record.get("name")
        if isinstance(name, str):
            known_names.add(name)
        url = record.get("url")
        if isinstance(url, str):
            arxiv_id = extract_arxiv_id(url)
            if arxiv_id:
                known_ids.add(arxiv_id)
        explicit_arxiv_id = record.get("arxiv_id")
        if isinstance(explicit_arxiv_id, str):
            known_ids.add(explicit_arxiv_id)
    return known_ids, known_names


def title_matches_known_name(title: str, known_names: set[str]) -> bool:
    """Match an exact resource name or a leading ``Name: subtitle`` pattern.

    ASCII hyphens are intentionally not treated as subtitle delimiters: doing
    so would make a known resource such as ``LaMP`` hide a distinct follow-up
    such as ``LaMP-QA``.
    """

    normalized_title = normalize_title(title)
    for name in known_names:
        if normalized_title == normalize_title(name):
            return True
        if re.match(rf"^\s*{re.escape(name)}\s*(?::|[–—|])", title, flags=re.I):
            return True
    return False


def _matching_signals(text: str, signals: dict[str, int]) -> list[str]:
    return [signal for signal in signals if signal in text]


def score_paper(paper: Paper) -> tuple[int, tuple[str, ...]]:
    text = f"{paper.title} {paper.abstract}".casefold()
    personalization = _matching_signals(text, PERSONALIZATION_SIGNALS)
    evaluation = _matching_signals(text, EVALUATION_SIGNALS)
    systems = _matching_signals(text, SYSTEM_SIGNALS)
    if not personalization or not evaluation:
        return 0, ()
    score = sum(PERSONALIZATION_SIGNALS[item] for item in personalization)
    score += sum(EVALUATION_SIGNALS[item] for item in evaluation)
    score += sum(SYSTEM_SIGNALS[item] for item in systems)
    return score, tuple(personalization + evaluation + systems)


def discover_candidates(
    papers: Iterable[Paper],
    known_ids: set[str],
    known_names: set[str],
    cutoff: datetime,
    minimum_score: int,
) -> list[Candidate]:
    candidates: list[Candidate] = []
    for paper in papers:
        if paper.published < cutoff:
            continue
        if paper.arxiv_id in known_ids or title_matches_known_name(paper.title, known_names):
            continue
        score, signals = score_paper(paper)
        if score >= minimum_score:
            candidates.append(Candidate(paper=paper, score=score, signals=signals))
    return sorted(candidates, key=lambda item: (-item.score, -item.paper.published.timestamp()))


def render_markdown(
    candidates: list[Candidate],
    generated_at: datetime,
    cutoff: datetime,
    query: str,
    scan_result: ScanResult | None = None,
) -> str:
    lines = [
        "<!-- personalized-ai-benchmark-discovery-report -->",
        "## arXiv benchmark discovery report",
        "",
        f"Generated: **{generated_at.date().isoformat()} UTC**  ",
        f"Window: **{cutoff.date().isoformat()} to {generated_at.date().isoformat()} UTC (inclusive)**  ",
        f"Candidates: **{len(candidates)}**",
    ]
    if scan_result is not None:
        total = "unknown" if scan_result.total_results is None else str(scan_result.total_results)
        coverage = (
            "truncated — increase `--max-results` or narrow the date window"
            if scan_result.truncated
            else "complete for the returned API result set"
        )
        lines.extend(
            [
                f"Scanned: **{scan_result.scanned_results} / {total} matching records**  ",
                f"Pages: **{scan_result.pages}**  ",
                f"Coverage: **{coverage}**",
            ]
        )
    lines.extend(
        [
            "",
            "> Automated discovery is only a recall aid. Every paper must be manually checked against",
            "> the inclusion criteria and primary source before it is added to the catalog.",
            "",
        ]
    )
    if scan_result is not None:
        if scan_result.truncated:
            lines.extend(
                [
                    "> [!WARNING]",
                    "> This scan hit its retrieval cap and is incomplete. Its results must not be treated as a finished backfill.",
                    "",
                ]
            )
    if not candidates:
        lines.extend(["No new candidates passed the keyword filter in this window.", ""])
    else:
        lines.extend(["### Candidates", ""])
        for candidate in candidates:
            paper = candidate.paper
            authors = ", ".join(paper.authors[:5])
            if len(paper.authors) > 5:
                authors += ", et al."
            category_text = ", ".join(paper.categories) or "not reported"
            lines.extend(
                [
                    f"- [ ] **[{paper.title}]({paper.url})**",
                    f"  - arXiv: `{paper.arxiv_id}` · submitted: `{paper.published.date()}` · score: `{candidate.score}`",
                    f"  - Authors: {authors or 'not reported'}",
                    f"  - Categories: {category_text}",
                    f"  - Signals: {', '.join(candidate.signals)}",
                ]
            )
        lines.append("")
    lines.extend(
        [
            "<details>",
            "<summary>Search query</summary>",
            "",
            "```text",
            query,
            "```",
            "</details>",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("data/benchmarks.json"))
    parser.add_argument("--feed-file", type=Path, help="read an Atom feed instead of calling arXiv")
    parser.add_argument("--output", type=Path, help="write Markdown here instead of stdout")
    window = parser.add_mutually_exclusive_group()
    window.add_argument("--lookback-days", type=int)
    window.add_argument("--start-date", type=date.fromisoformat, help="inclusive UTC historical boundary")
    parser.add_argument("--max-results", type=int, default=100)
    parser.add_argument("--page-size", type=int, default=100)
    parser.add_argument("--minimum-score", type=int, default=8)
    parser.add_argument("--query", default=DEFAULT_QUERY)
    parser.add_argument("--today", type=date.fromisoformat, help="UTC date override for reproducible tests")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    lookback_days = args.lookback_days if args.lookback_days is not None else 14
    if (
        lookback_days < 1
        or not 1 <= args.max_results <= 30000
        or not 1 <= args.page_size <= 2000
        or args.minimum_score < 1
    ):
        print(
            "lookback-days and minimum-score must be positive; "
            "max-results must be 1..30000 and page-size must be 1..2000",
            file=sys.stderr,
        )
        return 2
    generated_at = datetime.combine(
        args.today or datetime.now(timezone.utc).date(),
        datetime.min.time(),
        tzinfo=timezone.utc,
    )
    if args.start_date and args.start_date > generated_at.date():
        print("start-date must not be later than today", file=sys.stderr)
        return 2
    cutoff = (
        datetime.combine(args.start_date, datetime.min.time(), tzinfo=timezone.utc)
        if args.start_date
        else generated_at - timedelta(days=lookback_days)
    )
    bounded_query = build_date_bounded_query(args.query, cutoff, generated_at)
    try:
        known_ids, known_names = load_known(args.catalog)
        if args.feed_file:
            page = parse_feed_page(args.feed_file.read_bytes())
            scan_result = ScanResult(
                papers=page.papers,
                scanned_results=page.raw_entry_count,
                total_results=page.total_results,
                pages=1,
                truncated=False,
            )
        else:
            scan_result = fetch_papers(
                bounded_query,
                cutoff=cutoff,
                max_results=args.max_results,
                page_size=args.page_size,
            )
    except (OSError, ValueError, KeyError, json.JSONDecodeError, ET.ParseError) as exc:
        print(f"Discovery failed: {exc}", file=sys.stderr)
        return 2

    all_candidates = discover_candidates(
        scan_result.papers,
        known_ids=known_ids,
        known_names=known_names,
        cutoff=cutoff,
        minimum_score=args.minimum_score,
    )
    report = render_markdown(
        all_candidates,
        generated_at,
        cutoff,
        bounded_query,
        scan_result=scan_result,
    )
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Wrote {len(all_candidates)} candidate(s) to {args.output}.")
    else:
        print(report)
    if scan_result.truncated:
        print(
            "Discovery stopped at max-results before the API result set was exhausted; "
            "increase the cap or narrow the date window.",
            file=sys.stderr,
        )
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
