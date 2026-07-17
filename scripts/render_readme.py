#!/usr/bin/env python3
"""Render README catalog sections from the canonical JSON catalog."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "data" / "benchmarks.json"
DEFAULT_README = ROOT / "README.md"

STATS_START = "<!-- STATS:START -->"
STATS_END = "<!-- STATS:END -->"
CATALOG_START = "<!-- CATALOG:START -->"
CATALOG_END = "<!-- CATALOG:END -->"

CATEGORY_META = {
    "language-generation": (
        "💬 Language Generation & Dialogue",
        "Personalized writing, response generation, summarization, QA, and dialogue.",
    ),
    "preference-elicitation-and-alignment": (
        "🎯 Preference Discovery, Feedback & Alignment",
        "Preference inference, elicitation, personalized ranking, and pluralistic alignment.",
    ),
    "user-modeling-and-personal-memory": (
        "🧠 User Modeling & Personal Memory",
        "Profiles, preference evolution, personal RAG, and memory lifecycle components.",
    ),
    "tool-use-and-planning": (
        "🛠️ Tool Use & Planning",
        "Personalized tool selection, parameter grounding, planning, and memory-to-action transfer.",
    ),
    "web-and-gui-agents": (
        "🖥️ Web, Mobile & GUI Agents",
        "Personalized execution in browsers, smartphones, desktops, and cross-application environments.",
    ),
    "proactive-and-long-horizon-agents": (
        "⏳ Proactive & Long-Horizon Agents",
        "Persistent work, preference drift, routines, hidden intent, and safe intervention.",
    ),
    "personalized-recommendation-and-research": (
        "🔎 Recommendation & Deep Research",
        "Personalized retrieval, recommendation, ranking, and research-report generation.",
    ),
    "safety-privacy-and-appropriateness": (
        "🛡️ Safety, Privacy & Appropriate Personalization",
        "Selective non-use, over-personalization, access control, leakage, and safety regression.",
    ),
    "long-term-memory-foundations": (
        "🧱 Long-Term Memory Foundations",
        "Memory capabilities that support personalization without directly measuring user-specific utility.",
    ),
    "adjacent-agent-evaluation": (
        "🎛️ Adjacent Agent Controls",
        "General assistant and agent environments useful as controls, not direct evidence of personalization.",
    ),
}

RELATIONSHIP_META = {
    "direct": ("🟢", "Direct"),
    "component": ("🔵", "Component"),
    "foundation": ("🟡", "Foundation"),
    "adjacent": ("⚪", "Adjacent"),
}

RELATIONSHIP_ORDER = {
    "direct": 0,
    "component": 1,
    "foundation": 2,
    "adjacent": 3,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--readme", type=Path, default=DEFAULT_README)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if README is not synchronized with the catalog.",
    )
    return parser.parse_args()


def escape_cell(value: object) -> str:
    text = str(value).replace("|", r"\|")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def status_marker(status: str) -> str:
    normalized = status.lower()
    if "withdrawn" in normalized:
        return "⚠️"
    if "under review" in normalized or "submission" in normalized:
        return "🚧"
    if "preprint" in normalized:
        return "🧪"
    if "peer-reviewed" in normalized:
        return "✅"
    return "ℹ️"


def render_stats(data: dict, entries: list[dict]) -> str:
    counts = Counter(item["relationship"] for item in entries)
    direct_or_component = counts["direct"] + counts["component"]
    last_updated = data["last_updated"]
    return "\n".join(
        [
            STATS_START,
            f"> **Snapshot: {last_updated}.** This curated census tracks "
            f"**{len(entries)} named evaluation assets**: "
            f"**{direct_or_component} direct or component-level personalization resources**, "
            f"**{counts['foundation']} foundation benchmarks**, and "
            f"**{counts['adjacent']} adjacent controls**. Counts refer to evaluation "
            "assets—not necessarily unique papers or independent datasets.",
            STATS_END,
        ]
    )


def render_index(entries: list[dict]) -> list[str]:
    counts = Counter(item["category"] for item in entries)
    lines = [
        "### Category index",
        "",
        "| Category | Resources |",
        "|---|---:|",
    ]
    for key, (title, _) in CATEGORY_META.items():
        if counts[key]:
            lines.append(f"| [{title}](#{key}) | {counts[key]} |")
    return lines


def render_row(item: dict) -> str:
    icon, relationship = RELATIONSHIP_META[item["relationship"]]
    tags = " · ".join(item["tags"][:5])
    benchmark = (
        f"[**{escape_cell(item['name'])}**]({item['url']})"
        f"<br><sub>{escape_cell(tags)}</sub>"
    )
    release = (
        f"**{item['year']}**<br><sub>{status_marker(item['status'])} "
        f"{escape_cell(item['status'])}</sub>"
    )
    relation = (
        f"{icon} **{relationship}**"
        f"<br><sub>{escape_cell(item['resource_type'])}</sub>"
    )
    evidence = (
        f"{escape_cell(item['user_signal'])}"
        f"<br><sub>{escape_cell(item['scale'])}</sub>"
    )
    target = (
        f"{escape_cell(item['metrics'])}"
        f"<br><sub>⚠ {escape_cell(item['caveat'])}</sub>"
    )
    return f"| {benchmark} | {release} | {relation} | {evidence} | {target} |"


def render_catalog(entries: list[dict]) -> str:
    by_category: dict[str, list[dict]] = {key: [] for key in CATEGORY_META}
    for item in entries:
        by_category.setdefault(item["category"], []).append(item)

    lines = [CATALOG_START]
    lines.extend(render_index(entries))
    lines.extend(
        [
            "",
            "<sub>Status: ✅ peer-reviewed · 🧪 preprint · 🚧 submission/under review · ⚠️ withdrawn · ℹ️ other/published</sub>",
            "",
        ]
    )

    for key, (title, description) in CATEGORY_META.items():
        items = by_category.get(key, [])
        if not items:
            continue
        items.sort(
            key=lambda item: (
                RELATIONSHIP_ORDER[item["relationship"]],
                -item["year"],
                item["name"].casefold(),
            )
        )
        lines.extend(
            [
                f'<a id="{key}"></a>',
                f"### {title} <sub>({len(items)})</sub>",
                "",
                description,
                "",
                "| Resource | Release | Relationship | User evidence & scale | Evaluation target & caveat |",
                "|---|---|---|---|---|",
            ]
        )
        lines.extend(render_row(item) for item in items)
        lines.append("")

    unknown = sorted(set(by_category) - set(CATEGORY_META))
    if unknown:
        raise ValueError(f"Unknown categories: {', '.join(unknown)}")

    lines.extend(
        [
            CATALOG_END,
        ]
    )
    return "\n".join(lines)


def replace_region(text: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(
        rf"{re.escape(start)}.*?{re.escape(end)}",
        flags=re.DOTALL,
    )
    if len(pattern.findall(text)) != 1:
        raise ValueError(f"Expected exactly one region bounded by {start} and {end}")
    return pattern.sub(lambda _match: replacement, text)


def build(catalog_path: Path, readme_path: Path) -> str:
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    entries = data["benchmarks"]
    original = readme_path.read_text(encoding="utf-8")
    rendered = replace_region(
        original,
        STATS_START,
        STATS_END,
        render_stats(data, entries),
    )
    rendered = replace_region(
        rendered,
        CATALOG_START,
        CATALOG_END,
        render_catalog(entries),
    )
    return rendered


def main() -> int:
    args = parse_args()
    rendered = build(args.catalog, args.readme)
    current = args.readme.read_text(encoding="utf-8")
    if args.check:
        if rendered != current:
            print(
                "README.md is out of date. Run: python3 scripts/render_readme.py",
                file=sys.stderr,
            )
            return 1
        print("README.md is synchronized with data/benchmarks.json.")
        return 0
    args.readme.write_text(rendered, encoding="utf-8")
    print(f"Rendered {args.readme.relative_to(ROOT)} from {args.catalog.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
