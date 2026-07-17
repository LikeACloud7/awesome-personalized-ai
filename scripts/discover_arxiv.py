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
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable


ARXIV_API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_ID_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|arXiv:\s*)(\d{4}\.\d{4,5})(?:v\d+)?", re.I)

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


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.casefold()).strip()


def extract_arxiv_id(text: str) -> str | None:
    match = ARXIV_ID_RE.search(text)
    return match.group(1) if match else None


def parse_datetime(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def parse_feed(xml_data: bytes) -> list[Paper]:
    root = ET.fromstring(xml_data)
    papers: list[Paper] = []
    for entry in root.findall(f"{ATOM}entry"):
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
    return papers


def fetch_feed(query: str, max_results: int, timeout: int = 30) -> bytes:
    parameters = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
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
) -> str:
    lines = [
        "<!-- personalized-ai-benchmark-discovery-report -->",
        "## Weekly arXiv discovery report",
        "",
        f"Generated: **{generated_at.date().isoformat()} UTC**  ",
        f"Window: **{cutoff.date().isoformat()} to {generated_at.date().isoformat()}**  ",
        f"Candidates: **{len(candidates)}**",
        "",
        "> Automated discovery is only a recall aid. Every paper must be manually checked against",
        "> the inclusion criteria and primary source before it is added to the catalog.",
        "",
    ]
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
    parser.add_argument("--lookback-days", type=int, default=14)
    parser.add_argument("--max-results", type=int, default=100)
    parser.add_argument("--minimum-score", type=int, default=8)
    parser.add_argument("--query", default=DEFAULT_QUERY)
    parser.add_argument("--today", type=date.fromisoformat, help="UTC date override for reproducible tests")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.lookback_days < 1 or args.max_results < 1 or args.minimum_score < 1:
        print("lookback-days, max-results, and minimum-score must be positive", file=sys.stderr)
        return 2
    generated_at = datetime.combine(
        args.today or datetime.now(timezone.utc).date(),
        datetime.min.time(),
        tzinfo=timezone.utc,
    )
    cutoff = generated_at - timedelta(days=args.lookback_days)
    try:
        known_ids, known_names = load_known(args.catalog)
        xml_data = args.feed_file.read_bytes() if args.feed_file else fetch_feed(args.query, args.max_results)
        papers = parse_feed(xml_data)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, ET.ParseError) as exc:
        print(f"Discovery failed: {exc}", file=sys.stderr)
        return 2

    candidates = discover_candidates(
        papers,
        known_ids=known_ids,
        known_names=known_names,
        cutoff=cutoff,
        minimum_score=args.minimum_score,
    )
    report = render_markdown(candidates, generated_at, cutoff, args.query)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Wrote {len(candidates)} candidate(s) to {args.output}.")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
