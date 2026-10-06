#!/usr/bin/env python3
"""Discover recent personalized-AI papers on arXiv for manual catalog review.

This script never changes the catalog. It fetches (or reads) an Atom feed with
retry and pagination, keeps papers that pass a relevance gate (at least one
personalization signal and one AI-system signal, minus negative signals such as
text-to-image subject personalization), removes papers already in the catalog
(arXiv ID, exact name or title, leading ``Name:`` pattern), guesses each
candidate's kind (benchmark, dataset, method, survey, position, analysis),
trend lenses and primary category, and emits a Markdown triage report grouped
by kind. Guesses are recall aids only; every candidate needs human review.
"""

from __future__ import annotations

import argparse
import http.client
import json
import re
import socket
import sys
import time
import urllib.error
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
FETCH_ATTEMPTS = 3
RETRY_DELAYS_SECONDS: tuple[float, ...] = (5, 15)
RETRYABLE_HTTP_CODES = frozenset({406, 429, *range(500, 600)})
USER_AGENT = (
    "awesome-personalized-ai-benchmarks/1.0 "
    "(https://github.com/LikeACloud7/awesome-personalized-ai-benchmarks)"
)

PERSONALIZATION_SIGNALS: dict[str, int] = {
    "personalized": 5,
    "personalised": 5,
    "personalization": 5,
    "personalisation": 5,
    "personal agent": 4,
    "personal assistant": 3,
    "personal ai": 3,
    "user preference": 4,
    "user profile": 4,
    "personal memory": 4,
    "individual preference": 4,
    "long-term user": 3,
    "longitudinal user": 3,
    "persona": 2,
    "long-term memory": 1,
    "user memory": 4,
    "user-specific": 3,
    "user modeling": 3,
    "lifelong user": 3,
    "lifelong personalization": 3,
    "lifelong personal": 3,
}

# Signals are matched as case-insensitive substrings unless overridden here.
SIGNAL_PATTERN_OVERRIDES: dict[str, str] = {
    "persona": r"\bpersonas?\b",
    "lifelong personal": r"lifelong personal\b",
}

# Small bonus only; evaluation wording is no longer required by the gate.
EVALUATION_SIGNALS: dict[str, int] = {
    "benchmark": 3,
    "dataset": 2,
    "testbed": 2,
    "leaderboard": 2,
}

# At least one of these is required by the relevance gate.
SYSTEM_SIGNALS: dict[str, int] = {
    "large language model": 2,
    "language model": 1,
    "llm": 2,
    "agent": 2,
    "assistant": 1,
    "chatbot": 1,
    "foundation model": 1,
    "vision-language": 1,
    "multimodal model": 1,
    "mllm": 1,
    "vlm": 1,
}

NEGATIVE_SIGNALS: dict[str, int] = {
    "subject-driven": -6,
    "text-to-image": -6,
    "diffusion": -4,
    "concept customization": -6,
    "federated": -5,
    "personalized pagerank": -8,
    "personalized medicine": -4,
}

_PERSONALIZATION_QUERY_TERMS = (
    "personalized",
    "personalised",
    "personalization",
    "personalisation",
    "user preference",
    "user preferences",
    "user profile",
    "user modeling",
    "personal agent",
    "personal assistant",
    "personal memory",
    "user memory",
    "long-term memory",
    "lifelong",
)
_SYSTEM_QUERY_TERMS = (
    "language model",
    "LLM",
    "LLMs",
    "agent",
    "agents",
    "assistant",
    "chatbot",
    "foundation model",
    "multimodal",
)
_QUERY_CATEGORIES = (
    "cs.CL",
    "cs.AI",
    "cs.IR",
    "cs.HC",
    "cs.LG",
    "cs.CV",
    "cs.MA",
    "cs.CY",
    "cs.CR",
    "cs.RO",
)


def _or_clause(terms: Iterable[str]) -> str:
    return "(" + " OR ".join(terms) + ")"


DEFAULT_QUERY = " AND ".join(
    [
        _or_clause(f'all:"{term}"' for term in _PERSONALIZATION_QUERY_TERMS),
        _or_clause(f'all:"{term}"' for term in _SYSTEM_QUERY_TERMS),
        _or_clause(f"cat:{category}" for category in _QUERY_CATEGORIES),
    ]
)

KINDS: tuple[str, ...] = ("benchmark", "dataset", "survey", "position", "analysis", "method")
LENSES: tuple[str, ...] = (
    "multimodal",
    "long-term",
    "agent",
    "safety-privacy",
    "health",
    "education",
    "finance",
    "code",
    "commerce",
    "legal",
)

# --- Kind classification cues (case-insensitive) -----------------------------

SURVEY_TITLE_RE = re.compile(
    r"\b(survey|systematic review|literature review|scoping review|overview of|roadmap|tutorial)\b",
    re.I,
)
SURVEY_ABSTRACT_CUES = ("this survey", "we survey", "we review the", "comprehensive review")
# Strong title cues (plus a leading "position:") classify as position on their own.
POSITION_STRONG_TITLE_CUES = ("position paper", "vision paper", "call to action")
# Weak title cues need abstract support and no proposal/benchmark cue.
POSITION_WEAK_TITLE_CUES = ("rethinking", "towards a", "perspective")
POSITION_ABSTRACT_RE = re.compile(
    r"we argue|this paper argues|position paper|we call (on|for)\b",
    re.I,
)
# Abstract cues: only an explicit contribution counts, never a bare mention
# such as "we evaluate on standard benchmark datasets".
ABSTRACT_BENCHMARK_PATTERNS = tuple(
    re.compile(pattern, re.I)
    for pattern in (
        r"we (introduce|present|propose|release|construct|build|curate|create) [^.]{0,80}"
        r"\b(a|an|the first) (new |novel |large-scale |comprehensive |unified )?"
        r"(benchmark|dataset|corpus|testbed|evaluation suite|evaluation framework)\b",
        r"\ba (new |novel |large-scale |comprehensive |unified )?(benchmark|dataset|corpus|testbed) "
        r"(for|of|that|to)\b",
        r"(introduce|propose|present)[^.]{0,40}\bevaluation (suite|framework)\b",
    )
)
# Title cues: the loose cues count only here (plus the abstract patterns).
TITLE_BENCHMARK_PATTERNS = tuple(
    re.compile(pattern, re.I)
    for pattern in (
        r"bench(mark(s|ing)?)?\b",
        r"testbed",
        r"leaderboard",
        r"evaluation suite",
        r"evaluation framework",
        r"\ba (new |novel |large-scale |comprehensive |unified )?(benchmark|dataset|corpus|testbed) "
        r"(for|of|that|to)\b",
    )
) + ABSTRACT_BENCHMARK_PATTERNS
ANALYSIS_PATTERNS = tuple(
    re.compile(pattern, re.I)
    for pattern in (
        r"we (study|investigate|analy[sz]e|examine|audit|measure|characteri[sz]e)",
        r"empirical study",
        r"case study",
    )
)
# Strict proposal cue: also blocks the analysis kind.
PROPOSAL_RE = re.compile(
    r"we (propose|introduce|present) (a|an|our) (novel |new )?"
    r"(method|framework|approach|model|system|architecture)",
    re.I,
)
# Broad proposal cue ("we propose X, a ..."): enough for a medium-confidence method.
BROAD_PROPOSAL_RE = re.compile(
    r"we (propose|introduce|present|develop|design|build) [^.]{0,80}",
    re.I,
)

# --- Trend lenses --------------------------------------------------------------

LENS_PATTERNS: dict[str, re.Pattern[str]] = {
    lens: re.compile(pattern, re.I)
    for lens, pattern in (
        (
            "multimodal",
            r"multimodal|\bvision\b|\bvisual\b|\bimages?\b|\bvideo|\baudio|\bspeech|egocentric"
            r"|\bvlms?\b|\bmllms?\b",
        ),
        (
            "long-term",
            r"long-term|lifelong|longitudinal|multi-session|cross-session|\bmemor(y|ies)\b"
            r"|\bcontinual|\bevolving|\bdrift",
        ),
        (
            "agent",
            r"\bagent|\btools?\b|\bweb\b|\bgui\b|\bmobile\b|computer-use|\bbrowser|smartphone|\bdesktop",
        ),
        (
            "safety-privacy",
            r"privacy|safety|\bleak|sycophan|manipulat|\bharm(s|ful|ed|ing|less)?\b|jailbreak|phishing|\bpii\b",
        ),
        ("health", r"health|medical|clinical|\bpatients?\b|diabetes|\bmental\b|therap|wearable"),
        ("education", r"educat|\btutor|\blearners?\b|\bstudent|classroom"),
        ("finance", r"\bfinanc|investment|investor|\bbanking|\btrading"),
        ("code", r"\bcode\b|\bcoding\b|\bprogramming\b|software engineering|\bdevelopers?\b"),
        ("commerce", r"shopping|e-commerce|product recommendation|retail|advertis"),
        ("legal", r"\blegal\b|\blaw\b|regulat"),
    )
}

# --- Category suggestion -------------------------------------------------------

FALLBACK_CATEGORY = "personalized-generation-and-dialogue"
# Ordered: ties resolve to the earliest entry. A ``lens`` entry only counts when
# that lens was detected and then counts the lens's distinct cue hits.
_CATEGORY_CUE_SPECS: tuple[tuple[str, str | None, str | None], ...] = (
    ("safety-privacy-and-appropriateness", "safety-privacy", None),
    ("multimodal-personalization", "multimodal", None),
    (
        "personalized-web-gui-and-embodied-agents",
        None,
        r"\bgui\b|\bweb agent|\bmobile\b|smartphone|\bdesktop|\bbrowser|smart home|\brobot",
    ),
    (
        "personalized-tool-use-and-planning",
        None,
        r"\btools?\b|\bapis?\b|function call|\bmcp\b|\bplanning\b",
    ),
    (
        "proactive-and-long-horizon-agents",
        None,
        r"proactiv|intervene|routine|long-horizon|stateful",
    ),
    ("long-term-memory-and-lifelong-personalization", "long-term", None),
    (
        "recommendation-search-and-decision-support",
        None,
        r"recommend|\bsearch|shopping|deep research|\bdecision|\badvis",
    ),
    (
        "user-modeling-and-simulation",
        None,
        r"user model|profile|simulat|\bpersonas?\b|embedding of users",
    ),
    (
        "preference-elicitation-and-alignment",
        None,
        r"preference|elicit|alignment|reward|rlhf|\bdpo\b|pluralis",
    ),
)

CATEGORY_CUES: tuple[tuple[str, str | None, re.Pattern[str] | None], ...] = tuple(
    (key, lens, re.compile(pattern, re.I) if pattern else None)
    for key, lens, pattern in _CATEGORY_CUE_SPECS
)

KIND_GROUPS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("Benchmarks & datasets", ("benchmark", "dataset")),
    ("Methods", ("method",)),
    ("Surveys, position & analysis", ("survey", "position", "analysis")),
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
class Classification:
    kind: str
    confidence: str
    cues: tuple[str, ...]


@dataclass(frozen=True)
class Candidate:
    paper: Paper
    score: int
    signals: tuple[str, ...]
    classification: Classification
    lenses: tuple[str, ...]
    category_guess: str


@dataclass(frozen=True)
class KnownEntries:
    ids: frozenset[str]
    names: frozenset[str]
    titles: frozenset[str]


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


def _is_retryable(error: BaseException) -> bool:
    if isinstance(error, urllib.error.HTTPError):
        return error.code in RETRYABLE_HTTP_CODES
    return isinstance(
        error,
        (
            urllib.error.URLError,
            TimeoutError,
            socket.timeout,
            ConnectionError,
            http.client.HTTPException,
        ),
    )


def fetch_feed(
    query: str,
    start: int,
    max_results: int,
    timeout: int = 60,
    opener: Callable[..., object] = urllib.request.urlopen,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> bytes:
    """Fetch one arXiv API page, retrying transient failures.

    Up to ``FETCH_ATTEMPTS`` attempts are made, sleeping 5 s then 15 s between
    them. Network errors, timeouts, dropped connections (``ConnectionError``,
    ``http.client.HTTPException``) and HTTP 406/429/5xx are retried; any other
    HTTP error is raised immediately.
    """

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
        headers={"User-Agent": USER_AGENT, "Accept": "application/atom+xml"},
    )
    for attempt in range(FETCH_ATTEMPTS):
        try:
            with opener(request, timeout=timeout) as response:  # type: ignore[attr-defined]
                return response.read()
        except (
            urllib.error.URLError,
            TimeoutError,
            socket.timeout,
            ConnectionError,
            http.client.HTTPException,
        ) as error:
            if not _is_retryable(error) or attempt == FETCH_ATTEMPTS - 1:
                raise
            delay = RETRY_DELAYS_SECONDS[min(attempt, len(RETRY_DELAYS_SECONDS) - 1)]
            print(
                f"arXiv request failed ({error}); retrying in {delay:g} s "
                f"(attempt {attempt + 2} of {FETCH_ATTEMPTS})",
                file=sys.stderr,
            )
            sleep_fn(delay)
    raise AssertionError("unreachable")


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
    short_page_retried = False

    while scanned_results < max_results:
        if pages:
            sleep_fn(REQUEST_DELAY_SECONDS)
        requested = min(page_size, max_results - scanned_results)
        page = parse_feed_page(fetcher(query, start, requested))
        pages += 1
        if page.total_results is not None:
            # Never let a glitchy page shrink a total already reported for this
            # (date-bounded, append-only) query.
            total_results = (
                page.total_results
                if total_results is None
                else max(total_results, page.total_results)
            )

        for paper in page.papers:
            if paper.published >= cutoff:
                papers_by_id.setdefault(paper.arxiv_id, paper)

        raw_count = page.raw_entry_count
        scanned_results += raw_count
        start += raw_count
        reached_cutoff = any(paper.published < cutoff for paper in page.papers)
        exhausted_page = raw_count == 0 or raw_count < requested
        exhausted_total = total_results is not None and start >= total_results

        if exhausted_page and not reached_cutoff and not exhausted_total and total_results is not None:
            # arXiv sometimes answers HTTP 200 with an empty or short page while
            # more results remain. Retry once from the current offset, then give
            # up loudly instead of reporting a silently incomplete scan.
            if not short_page_retried:
                short_page_retried = True
                continue
            truncated = True
            break
        short_page_retried = False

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


def load_known(catalog_path: Path) -> KnownEntries:
    """Collect arXiv IDs, names and titles from the catalog.

    Reads ``papers`` (catalog v2) and, for backwards tolerance, ``benchmarks``.
    """

    with catalog_path.open(encoding="utf-8") as handle:
        catalog = json.load(handle)
    records: list[object] = []
    for key in ("papers", "benchmarks"):
        value = catalog.get(key, [])
        if isinstance(value, list):
            records.extend(value)
    ids: set[str] = set()
    names: set[str] = set()
    titles: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            continue
        name = record.get("name")
        if isinstance(name, str) and name.strip():
            names.add(name)
        title = record.get("title")
        if isinstance(title, str) and title.strip():
            titles.add(title)
        url = record.get("url")
        if isinstance(url, str):
            arxiv_id = extract_arxiv_id(url)
            if arxiv_id:
                ids.add(arxiv_id)
        explicit_arxiv_id = record.get("arxiv_id")
        if isinstance(explicit_arxiv_id, str) and explicit_arxiv_id.strip():
            ids.add(explicit_arxiv_id.strip())
    return KnownEntries(ids=frozenset(ids), names=frozenset(names), titles=frozenset(titles))


def title_matches_known_name(title: str, known_names: Iterable[str]) -> bool:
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


_SIGNAL_PATTERNS: dict[str, re.Pattern[str]] = {}


def _signal_pattern(signal: str) -> re.Pattern[str]:
    pattern = _SIGNAL_PATTERNS.get(signal)
    if pattern is None:
        pattern = re.compile(SIGNAL_PATTERN_OVERRIDES.get(signal, re.escape(signal)), re.I)
        _SIGNAL_PATTERNS[signal] = pattern
    return pattern


def _matching_signals(text: str, signals: dict[str, int]) -> list[str]:
    return [signal for signal in signals if _signal_pattern(signal).search(text)]


def score_paper(paper: Paper) -> tuple[int, tuple[str, ...]]:
    """Score relevance; 0 unless a personalization and a system signal both match."""

    text = f"{paper.title} {paper.abstract}".casefold()
    personalization = _matching_signals(text, PERSONALIZATION_SIGNALS)
    systems = _matching_signals(text, SYSTEM_SIGNALS)
    if not personalization or not systems:
        return 0, ()
    evaluation = _matching_signals(text, EVALUATION_SIGNALS)
    negative = _matching_signals(text, NEGATIVE_SIGNALS)
    score = sum(PERSONALIZATION_SIGNALS[item] for item in personalization)
    score += sum(SYSTEM_SIGNALS[item] for item in systems)
    score += sum(EVALUATION_SIGNALS[item] for item in evaluation)
    score += sum(NEGATIVE_SIGNALS[item] for item in negative)
    return score, tuple(personalization + systems + evaluation + negative)


def _benchmark_matches(text: str, patterns: tuple[re.Pattern[str], ...]) -> list[str]:
    return [match.group(0).casefold() for pattern in patterns for match in pattern.finditer(text)]


def classify_kind(paper: Paper) -> Classification:
    """Guess the paper kind: survey > position > benchmark/dataset > analysis > method."""

    title = paper.title
    title_lower = title.casefold()
    abstract_lower = paper.abstract.casefold()

    title_survey = SURVEY_TITLE_RE.search(title)
    abstract_survey = [cue for cue in SURVEY_ABSTRACT_CUES if cue in abstract_lower]
    if title_survey or abstract_survey:
        cues = ([title_survey.group(0).casefold()] if title_survey else []) + abstract_survey
        return Classification("survey", "high" if title_survey else "medium", tuple(cues))

    title_bench = _benchmark_matches(title, TITLE_BENCHMARK_PATTERNS)
    abstract_bench = _benchmark_matches(paper.abstract, ABSTRACT_BENCHMARK_PATTERNS)
    has_benchmark_cue = bool(title_bench or abstract_bench)

    strict_proposal = PROPOSAL_RE.search(paper.abstract)
    broad_proposal = BROAD_PROPOSAL_RE.search(paper.abstract)
    analysis = [m.group(0).casefold() for p in ANALYSIS_PATTERNS for m in p.finditer(paper.abstract)]
    competing_cue = has_benchmark_cue or bool(strict_proposal or broad_proposal or analysis)

    strong_title = (["position:"] if title_lower.lstrip().startswith("position:") else []) + [
        cue for cue in POSITION_STRONG_TITLE_CUES if cue in title_lower
    ]
    weak_title = [cue for cue in POSITION_WEAK_TITLE_CUES if cue in title_lower]
    abstract_position = [m.group(0).casefold() for m in POSITION_ABSTRACT_RE.finditer(paper.abstract)]
    if strong_title:
        return Classification("position", "high", tuple(strong_title + abstract_position))
    if abstract_position and not competing_cue:
        return Classification(
            "position",
            "high" if weak_title else "medium",
            tuple(weak_title + abstract_position),
        )

    if has_benchmark_cue:
        matched = title_bench + abstract_bench
        is_dataset = any("dataset" in m or "corpus" in m for m in matched) and not any(
            "bench" in m for m in matched
        )
        cues = tuple(dict.fromkeys(matched))
        return Classification(
            "dataset" if is_dataset else "benchmark",
            "high" if title_bench else "medium",
            cues,
        )

    if analysis and not strict_proposal:
        return Classification("analysis", "medium", tuple(dict.fromkeys(analysis)))

    proposals = [match.group(0).strip().casefold() for match in (strict_proposal, broad_proposal) if match]
    if proposals:
        return Classification("method", "medium", tuple(dict.fromkeys(proposals)))
    return Classification("method", "low", ())


def _distinct_hits(pattern: re.Pattern[str], text: str) -> int:
    return len({match.group(0).casefold() for match in pattern.finditer(text)})


def detect_lenses(paper: Paper) -> tuple[str, ...]:
    """Return trend lenses whose cues occur in the title or abstract."""

    text = f"{paper.title} {paper.abstract}"
    return tuple(lens for lens in LENSES if LENS_PATTERNS[lens].search(text))


def suggest_category(paper: Paper, kind: str, lenses: tuple[str, ...]) -> str:
    """Guess a spec section-3 category key by cue counts (highest wins, ties by order).

    ``kind`` is part of the interface but intentionally unused: the guess is
    purely topic-based, so a survey and a method on the same topic get the
    same category.
    """

    text = f"{paper.title} {paper.abstract}"
    best_key = FALLBACK_CATEGORY
    best_hits = 0
    for key, lens, pattern in CATEGORY_CUES:
        if lens is not None:
            if lens not in lenses:
                continue
            if lens == "multimodal" and "agent" in lenses:
                continue
            hits = _distinct_hits(LENS_PATTERNS[lens], text)
        else:
            assert pattern is not None
            hits = _distinct_hits(pattern, text)
        if hits > best_hits:
            best_key, best_hits = key, hits
    return best_key


def _is_known(paper: Paper, known: KnownEntries, normalized_known: frozenset[str]) -> bool:
    return (
        paper.arxiv_id in known.ids
        or normalize_title(paper.title) in normalized_known
        or title_matches_known_name(paper.title, known.names)
    )


def discover_candidates(
    papers: Iterable[Paper],
    known: KnownEntries,
    cutoff: datetime,
    minimum_score: int,
) -> list[Candidate]:
    normalized_known = frozenset(normalize_title(item) for item in known.names | known.titles)
    candidates: list[Candidate] = []
    for paper in papers:
        if paper.published < cutoff or _is_known(paper, known, normalized_known):
            continue
        score, signals = score_paper(paper)
        if score < minimum_score:
            continue
        classification = classify_kind(paper)
        lenses = detect_lenses(paper)
        candidates.append(
            Candidate(
                paper=paper,
                score=score,
                signals=signals,
                classification=classification,
                lenses=lenses,
                category_guess=suggest_category(paper, classification.kind, lenses),
            )
        )
    return sorted(candidates, key=lambda item: (-item.score, -item.paper.published.timestamp()))


def _render_candidate(candidate: Candidate) -> list[str]:
    paper = candidate.paper
    authors = ", ".join(paper.authors[:5])
    if len(paper.authors) > 5:
        authors += ", et al."
    category_text = ", ".join(paper.categories) or "not reported"
    classification = candidate.classification
    lenses = ", ".join(candidate.lenses) or "none"
    return [
        f"- [ ] **[{paper.title}]({paper.url})**",
        f"  - arXiv: `{paper.arxiv_id}` · submitted: `{paper.published.date()}` · score: `{candidate.score}`",
        f"  - Authors: {authors or 'not reported'}",
        f"  - Categories: {category_text}",
        f"  - Signals: {', '.join(candidate.signals)}",
        f"  - Kind guess: {classification.kind} ({classification.confidence}) · "
        f"Category guess: `{candidate.category_guess}` · Lenses: {lenses}",
    ]


def render_markdown(
    candidates: list[Candidate],
    generated_at: datetime,
    cutoff: datetime,
    query: str,
    scan_result: ScanResult | None = None,
    kinds: tuple[str, ...] | None = None,
) -> str:
    """Render the triage report, grouped by kind; ``kinds`` limits what is shown."""

    selected = set(KINDS if kinds is None else kinds)
    shown = [item for item in candidates if item.classification.kind in selected]
    groups = [
        (heading, [item for item in shown if item.classification.kind in group_kinds])
        for heading, group_kinds in KIND_GROUPS
        if selected.intersection(group_kinds)
    ]
    group_counts = {
        heading: sum(1 for item in shown if item.classification.kind in group_kinds)
        for heading, group_kinds in KIND_GROUPS
    }
    lines = [
        "<!-- personalized-ai-benchmark-discovery-report -->",
        "## arXiv personalized-AI paper discovery report",
        "",
        f"Generated: **{generated_at.date().isoformat()} UTC**  ",
        f"Window: **{cutoff.date().isoformat()} to {generated_at.date().isoformat()} UTC (inclusive)**  ",
        f"Candidates: **{len(shown)}**  ",
        (
            f"Kinds: benchmark/dataset {group_counts['Benchmarks & datasets']} · "
            f"method {group_counts['Methods']} · "
            f"survey/position/analysis {group_counts['Surveys, position & analysis']}"
            + ("  " if scan_result is not None or kinds is not None else "")
        ),
    ]
    if kinds is not None:
        lines.append(
            f"Kind filter: **{', '.join(kind for kind in KINDS if kind in selected)}**"
            + ("  " if scan_result is not None else "")
        )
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
            "> Kind, category and lens guesses are keyword heuristics, not decisions.",
            "",
        ]
    )
    if scan_result is not None and scan_result.truncated:
        lines.extend(
            [
                "> [!WARNING]",
                "> This scan hit its retrieval cap and is incomplete. Its results must not be treated as a finished backfill.",
                "",
            ]
        )
    if not shown:
        lines.extend(["No new candidates passed the keyword filter in this window.", ""])
    else:
        for heading, members in groups:
            lines.extend([f"### {heading} ({len(members)})", ""])
            if not members:
                lines.extend(["No candidates of this kind in this window.", ""])
                continue
            for candidate in members:
                lines.extend(_render_candidate(candidate))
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


def parse_kinds(value: str) -> tuple[str, ...]:
    kinds = tuple(dict.fromkeys(item.strip().casefold() for item in value.split(",") if item.strip()))
    unknown = [kind for kind in kinds if kind not in KINDS]
    if not kinds or unknown:
        raise ValueError(
            f"unknown kind(s) {', '.join(unknown) or '(empty)'}; choose from {', '.join(KINDS)}"
        )
    return kinds


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("data/catalog.json"))
    parser.add_argument("--feed-file", type=Path, help="read an Atom feed instead of calling arXiv")
    parser.add_argument("--output", type=Path, help="write Markdown here instead of stdout")
    window = parser.add_mutually_exclusive_group()
    window.add_argument("--lookback-days", type=int)
    window.add_argument("--start-date", type=date.fromisoformat, help="inclusive UTC historical boundary")
    parser.add_argument("--max-results", type=int, default=2000)
    parser.add_argument("--page-size", type=int, default=100)
    parser.add_argument("--minimum-score", type=int, default=6)
    parser.add_argument(
        "--fail-on-truncation",
        action="store_true",
        help="exit with code 3 when max-results stops the scan early (default: exit 0)",
    )
    parser.add_argument(
        "--kinds",
        help=f"comma-separated kinds to include in the report ({','.join(KINDS)})",
    )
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
    try:
        kinds = parse_kinds(args.kinds) if args.kinds is not None else None
    except ValueError as exc:
        print(f"--kinds: {exc}", file=sys.stderr)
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
        known = load_known(args.catalog)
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
                fetcher=fetch_feed,
            )
    except (OSError, ValueError, KeyError, json.JSONDecodeError, ET.ParseError) as exc:
        print(f"Discovery failed: {exc}", file=sys.stderr)
        return 2

    all_candidates = discover_candidates(
        scan_result.papers,
        known=known,
        cutoff=cutoff,
        minimum_score=args.minimum_score,
    )
    report = render_markdown(
        all_candidates,
        generated_at,
        cutoff,
        bounded_query,
        scan_result=scan_result,
        kinds=kinds,
    )
    shown = [
        item for item in all_candidates if kinds is None or item.classification.kind in kinds
    ]
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Wrote {len(shown)} candidate(s) to {args.output}.")
    else:
        print(report)
    if scan_result.truncated:
        print(
            "Discovery stopped at max-results before the API result set was exhausted; "
            "increase the cap or narrow the date window.",
            file=sys.stderr,
        )
        if args.fail_on_truncation:
            return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
