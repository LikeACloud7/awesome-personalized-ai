#!/usr/bin/env python3
"""Render README regions (stats, taxonomy, lenses, catalog) from data/catalog.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "data" / "catalog.json"
DEFAULT_README = ROOT / "README.md"

STATS_START = "<!-- STATS:START -->"
STATS_END = "<!-- STATS:END -->"
TAXONOMY_START = "<!-- TAXONOMY:START -->"
TAXONOMY_END = "<!-- TAXONOMY:END -->"
LENSES_START = "<!-- LENSES:START -->"
LENSES_END = "<!-- LENSES:END -->"
CATALOG_START = "<!-- CATALOG:START -->"
CATALOG_END = "<!-- CATALOG:END -->"

# Order follows the taxonomy table in the design spec (section 3).
CATEGORY_META = {
    "preference-elicitation-and-alignment": (
        "🎯 Preference Discovery & Personalized Alignment",
        "Eliciting, inferring, resolving, and following user preferences; personalized and pluralistic alignment and personalized reward models.",
    ),
    "user-modeling-and-simulation": (
        "👤 User Modeling, Profiles & Simulation",
        "Profile inference, user embeddings, demographic and psychological traits, and LLM user simulators and their fidelity.",
    ),
    "long-term-memory-and-lifelong-personalization": (
        "🧠 Long-Term Memory & Lifelong Personalization",
        "Memory writing, retrieval, updating, and forgetting; cross-session consistency, preference drift, and lifelong adaptation.",
    ),
    "personalized-generation-and-dialogue": (
        "💬 Personalized Generation & Dialogue",
        "User-conditioned writing, QA, summarization, style, and dialogue, plus per-user adaptation methods evaluated on generation tasks.",
    ),
    "personalized-tool-use-and-planning": (
        "🛠️ Personalized Tool Use & Planning",
        "Personalized tool selection, argument grounding, API/MCP personalization, and personalized plans.",
    ),
    "personalized-web-gui-and-embodied-agents": (
        "🖥️ Web, GUI & Embodied Agents",
        "Browser, mobile, desktop, cross-app, smart-home, and robot agents conditioned on the user.",
    ),
    "proactive-and-long-horizon-agents": (
        "⏳ Proactive & Long-Horizon Agents",
        "Proactivity, when to intervene, stateful workspace agents, routines, hidden intent, and evolving tasks across sessions.",
    ),
    "multimodal-personalization": (
        "🖼️ Multimodal Personalization",
        "Personalized VLM/MLLM assistants, visual preference, image-, video-, and audio-grounded user memory, and egocentric assistants.",
    ),
    "recommendation-search-and-decision-support": (
        "🔎 Recommendation, Search & Decision Support",
        "LLM-based recommendation, personalized search and deep research, shopping assistants, and user-specific decision support.",
    ),
    "safety-privacy-and-appropriateness": (
        "🛡️ Safety, Privacy & Appropriate Personalization",
        "Over-personalization, sycophancy, selective non-use, leakage, access control, memory poisoning, manipulation, and personalized safety.",
    ),
}

# Derived lenses (design spec section 2.5): key -> (summary title, mermaid label).
LENS_META = {
    "long-term": ("⏳ Long-term personalization", "Long-term"),
    "multimodal": ("🖼️ Multimodal personalization", "Multimodal"),
    "domain": ("🏥 Domain-specific personalization", "Domain-specific"),
    "foundations": ("🧱 Foundations & controls", "Foundations & controls"),
    "approaches": ("🧰 Method approaches", "Method approaches"),
}

RELATIONSHIP_META = {
    "direct": ("🟢", "Direct"),
    "component": ("🔵", "Component"),
    "foundation": ("🟡", "Foundation"),
    "adjacent": ("⚪", "Adjacent"),
}

EVALUATION_KINDS = ("benchmark", "dataset", "protocol", "hybrid", "substrate")
METHOD_KINDS = ("method",)
SURVEY_KINDS = ("survey", "position", "analysis")
ALL_KINDS = EVALUATION_KINDS + METHOD_KINDS + SURVEY_KINDS
LONG_TERM_HORIZONS = ("multi-session", "lifelong")
CONTROL_RELATIONSHIPS = ("foundation", "adjacent")
# GUI-only agents (text + gui) are not multimodal for lens purposes.
MULTIMODAL_MODALITIES = ("image", "video", "audio", "embodied", "sensor")

STATUS_LEGEND = (
    "<sub>Status: ✅ peer-reviewed · 🧪 preprint · 🚧 submission/under review · "
    "⚠️ withdrawn · ℹ️ other/published · Facets: horizon · modality · domain</sub>"
)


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


# ---------------------------------------------------------------- helpers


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


def slugify(name: str) -> str:
    return re.sub(r"[\W_]+", "-", name.lower()).strip("-")


def paper_anchor(paper: dict) -> str:
    """Base anchor `p-<slug>`; see `anchor_map` for collision handling."""
    return f"p-{slugify(paper['name'])}"


def anchor_map(papers: list[dict]) -> dict[str, str]:
    """Map each paper name to a unique anchor.

    Distinct names can share a slug (e.g. `TravelPlanner` and `TravelPlanner+`).
    Names are processed in casefold order; the first keeps `p-<slug>`, later
    ones get `-2`, `-3`, ... so anchors do not depend on catalog order.
    """
    anchors: dict[str, str] = {}
    used: set[str] = set()
    for paper in sorted(papers, key=lambda item: (item["name"].casefold(), item["name"])):
        base = paper_anchor(paper)
        anchor, suffix = base, 2
        while anchor in used:
            anchor, suffix = f"{base}-{suffix}", suffix + 1
        used.add(anchor)
        anchors[paper["name"]] = anchor
    return anchors


def is_evaluation(paper: dict) -> bool:
    return paper["kind"] in EVALUATION_KINDS


def is_long_term(paper: dict) -> bool:
    return paper["horizon"] in LONG_TERM_HORIZONS


def is_multimodal(paper: dict) -> bool:
    return any(modality in MULTIMODAL_MODALITIES for modality in paper["modality"])


def specific_domains(paper: dict) -> list[str]:
    return [domain for domain in paper["domain"] if domain != "general"]


def is_control(paper: dict) -> bool:
    return paper["relationship"] in CONTROL_RELATIONSHIPS


def sort_papers(papers: list[dict]) -> list[dict]:
    return sorted(papers, key=lambda item: (-item["year"], item["name"].casefold()))


def plural(count: int) -> str:
    return f"{count} paper" if count == 1 else f"{count} papers"


def plain_title(title: str) -> str:
    """Category title without its leading emoji."""
    return title.split(" ", 1)[1] if " " in title else title


def check_papers(papers: list[dict]) -> None:
    unknown_categories = sorted({p["category"] for p in papers} - set(CATEGORY_META))
    if unknown_categories:
        raise ValueError(f"Unknown categories: {', '.join(unknown_categories)}")
    unknown_kinds = sorted({p["kind"] for p in papers} - set(ALL_KINDS))
    if unknown_kinds:
        raise ValueError(f"Unknown kinds: {', '.join(unknown_kinds)}")


# ---------------------------------------------------------------- stats


def render_stats(data: dict) -> str:
    papers = data["papers"]
    evaluations = [p for p in papers if is_evaluation(p)]
    relationships = Counter(p["relationship"] for p in evaluations)
    kinds = Counter(p["kind"] for p in papers)
    methods = sum(kinds[k] for k in METHOD_KINDS)
    surveys = kinds["survey"] + kinds["position"]
    analyses = kinds["analysis"]
    return "\n".join(
        [
            STATS_START,
            f"> **Snapshot: {data['last_updated']}.** This living census tracks "
            f"**{len(papers)} papers**: **{len(evaluations)} evaluation resources** "
            f"({relationships['direct']} direct · {relationships['component']} component · "
            f"{relationships['foundation']} foundation · {relationships['adjacent']} adjacent), "
            f"**{methods} methods**, **{surveys} surveys & position papers**, and "
            f"**{analyses} analyses**. Counts refer to catalog entries, not unique datasets.",
            STATS_END,
        ]
    )


# ---------------------------------------------------------------- taxonomy


def mermaid_text(text: str) -> str:
    return text.replace("&", "&amp;").replace('"', "&quot;")


def render_taxonomy(papers: list[dict]) -> str:
    counts = Counter(p["category"] for p in papers)
    lines = [
        TAXONOMY_START,
        "```mermaid",
        "flowchart TB",
        '    P["Personalized AI Research"]',
        "",
    ]
    category_ids = []
    for index, (key, (title, _description)) in enumerate(CATEGORY_META.items(), start=1):
        node = f"C{index}"
        category_ids.append(node)
        label = f"{mermaid_text(plain_title(title))}<br/>{plural(counts[key])}"
        lines.append(f'    P --> {node}["{label}"]')
    lines.extend(["", '    subgraph Lenses["Trend lenses (derived)"]', "        direction LR"])
    lens_ids = []
    for index, (_key, (_title, label)) in enumerate(LENS_META.items(), start=1):
        node = f"L{index}"
        lens_ids.append(node)
        lines.append(f'        {node}["{mermaid_text(label)}"]')
    lines.extend(
        [
            "    end",
            "    P -.-> Lenses",
            "",
            "    classDef root fill:#ede7f6,stroke:#5e35b1,color:#311b92",
            "    classDef category fill:#e3f2fd,stroke:#1565c0,color:#0d47a1",
            "    classDef lens fill:#fff8e1,stroke:#f9a825,color:#5d4037",
            "",
            "    class P root",
            f"    class {','.join(category_ids)} category",
            f"    class {','.join(lens_ids)} lens",
            "```",
            TAXONOMY_END,
        ]
    )
    return "\n".join(lines)


# ---------------------------------------------------------------- lenses


LENS_TABLE_HEADER = [
    "| Paper | Kind | Category | Year | Relationship |",
    "|---|---|---|---:|---|",
]


def category_link(key: str) -> str:
    return f"[{CATEGORY_META[key][0]}](#{key})"


def relationship_label(relationship: str) -> str:
    icon, label = RELATIONSHIP_META[relationship]
    return f"{icon} {label}"


def lens_table(papers: list[dict], anchors: dict[str, str]) -> list[str]:
    if not papers:
        return ["_No papers yet._"]
    lines = list(LENS_TABLE_HEADER)
    for paper in sort_papers(papers):
        lines.append(
            f"| [{escape_cell(paper['name'])}](#{anchors[paper['name']]}) "
            f"| {paper['kind']} | {category_link(paper['category'])} | {paper['year']} "
            f"| {relationship_label(paper['relationship'])} |"
        )
    return lines


def details(title: str, count: int, body: list[str]) -> list[str]:
    return [
        "<details>",
        f"<summary><b>{title}</b> · {plural(count)}</summary>",
        "",
        *body,
        "",
        "</details>",
        "",
    ]


def render_lenses(papers: list[dict]) -> str:
    anchors = anchor_map(papers)
    lines = [LENSES_START]

    long_term = [p for p in papers if is_long_term(p)]
    lines.extend(details(LENS_META["long-term"][0], len(long_term), lens_table(long_term, anchors)))

    multimodal = [p for p in papers if is_multimodal(p)]
    lines.extend(details(LENS_META["multimodal"][0], len(multimodal), lens_table(multimodal, anchors)))

    domain_papers = [p for p in papers if specific_domains(p)]
    domain_counts = Counter(d for p in domain_papers for d in specific_domains(p))
    domain_body: list[str] = []
    for domain, _count in sorted(domain_counts.items(), key=lambda item: (-item[1], item[0])):
        members = [p for p in domain_papers if domain in p["domain"]]
        domain_body.extend([f"#### {domain}", "", *lens_table(members, anchors), ""])
    if not domain_body:
        domain_body = ["_No papers yet._"]
    else:
        domain_body.pop()
    lines.extend(details(LENS_META["domain"][0], len(domain_papers), domain_body))

    controls = [p for p in papers if is_control(p)]
    lines.extend(details(LENS_META["foundations"][0], len(controls), lens_table(controls, anchors)))

    methods = [p for p in papers if p.get("approach")]
    approach_members: dict[str, list[dict]] = {}
    for paper in methods:
        for approach in paper["approach"]:
            approach_members.setdefault(approach, []).append(paper)
    approach_body: list[str] = []
    for approach, members in sorted(
        approach_members.items(), key=lambda item: (-len(item[1]), item[0])
    ):
        names = ", ".join(
            f"[{escape_cell(p['name'])}](#{anchors[p['name']]})" for p in sort_papers(members)
        )
        approach_body.append(f"- **{approach}** — {names}")
    lines.extend(
        details(LENS_META["approaches"][0], len(methods), approach_body or ["_No papers yet._"])
    )

    if lines[-1] == "":
        lines.pop()
    lines.append(LENSES_END)
    return "\n".join(lines)


# ---------------------------------------------------------------- catalog


SUBTABLES = (
    (
        "Benchmarks & datasets",
        lambda p: is_evaluation(p) and not is_control(p),
        "| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |",
        "|---|---|---|---|---|",
    ),
    (
        "Methods",
        lambda p: p["kind"] in METHOD_KINDS,
        "| Paper | Release | Approach | Evaluated on | Contribution & caveat |",
        "|---|---|---|---|---|",
    ),
    (
        "Surveys, position & analysis",
        lambda p: p["kind"] in SURVEY_KINDS,
        "| Paper | Release | Kind | Scope & caveat |",
        "|---|---|---|---|",
    ),
    (
        "Foundations & controls",
        lambda p: is_evaluation(p) and is_control(p),
        "| Resource | Release | Relationship · kind | User evidence & scale | Evaluation target & caveat |",
        "|---|---|---|---|---|",
    ),
)


def name_cell(paper: dict, anchors: dict[str, str]) -> str:
    cell = f'<a id="{anchors[paper["name"]]}"></a>[**{escape_cell(paper["name"])}**]({paper["url"]})'
    if not is_evaluation(paper) and paper.get("title"):
        cell += f"<br><i>{escape_cell(paper['title'])}</i>"
    facets = f"{paper['horizon']} · {'+'.join(paper['modality'])}"
    domains = specific_domains(paper)
    if domains:
        facets += " · " + ", ".join(domains)
    cell += f"<br><sub>{escape_cell(facets)}</sub>"
    cell += f"<br><sub>{escape_cell(' · '.join(paper['tags'][:5]))}</sub>"
    return cell


def release_cell(paper: dict) -> str:
    return (
        f"**{paper['year']}**<br><sub>{status_marker(paper['status'])} "
        f"{escape_cell(paper['status'])}</sub>"
    )


def caveat_sub(paper: dict) -> str:
    return f"<br><sub>⚠ {escape_cell(paper['caveat'])}</sub>"


def evaluated_on_cell(paper: dict, anchors: dict[str, str]) -> str:
    items = paper.get("evaluated_on") or []
    if not items:
        return "—"
    rendered = []
    for name in items:
        if name in anchors:
            rendered.append(f"[{escape_cell(name)}](#{anchors[name]})")
        else:
            rendered.append(escape_cell(name))
    return " · ".join(rendered)


def render_row(paper: dict, anchors: dict[str, str]) -> str:
    name = name_cell(paper, anchors)
    release = release_cell(paper)
    if is_evaluation(paper):
        icon, relationship = RELATIONSHIP_META[paper["relationship"]]
        relation = f"{icon} **{relationship}**<br><sub>{escape_cell(paper['kind'])}</sub>"
        evidence = f"{escape_cell(paper['user_signal'])}<br><sub>{escape_cell(paper['scale'])}</sub>"
        target = f"{escape_cell(paper['metrics'])}{caveat_sub(paper)}"
        return f"| {name} | {release} | {relation} | {evidence} | {target} |"
    contribution = f"{escape_cell(paper['contribution'])}{caveat_sub(paper)}"
    if paper["kind"] in METHOD_KINDS:
        approach = " · ".join(paper["approach"])
        evaluated = evaluated_on_cell(paper, anchors)
        return f"| {name} | {release} | {approach} | {evaluated} | {contribution} |"
    kind = f"**{paper['kind']}**<br><sub>{relationship_label(paper['relationship'])}</sub>"
    return f"| {name} | {release} | {kind} | {contribution} |"


def render_index(papers: list[dict]) -> list[str]:
    lines = [
        "### Category index",
        "",
        "| Category | Benchmarks & datasets | Methods | Surveys & analyses | Total |",
        "|---|---:|---:|---:|---:|",
    ]
    totals = [0, 0, 0, 0]
    for key, (title, _description) in CATEGORY_META.items():
        members = [p for p in papers if p["category"] == key]
        row = [
            sum(1 for p in members if is_evaluation(p)),
            sum(1 for p in members if p["kind"] in METHOD_KINDS),
            sum(1 for p in members if p["kind"] in SURVEY_KINDS),
            len(members),
        ]
        totals = [a + b for a, b in zip(totals, row)]
        lines.append(f"| [{title}](#{key}) | " + " | ".join(map(str, row)) + " |")
    lines.append("| **Total** | " + " | ".join(f"**{n}**" for n in totals) + " |")
    lines.extend(
        [
            "",
            "<sub>The Benchmarks & datasets column counts all evaluation resources, "
            "including foundations and controls.</sub>",
        ]
    )
    return lines


def render_catalog(papers: list[dict]) -> str:
    check_papers(papers)
    anchors = anchor_map(papers)
    lines = [CATALOG_START]
    lines.extend(render_index(papers))
    lines.extend(["", STATUS_LEGEND, ""])

    for key, (title, description) in CATEGORY_META.items():
        members = [p for p in papers if p["category"] == key]
        lines.extend(
            [
                f'<a id="{key}"></a>',
                f"### {title} <sub>({len(members)})</sub>",
                "",
                description,
                "",
            ]
        )
        if not members:
            lines.extend(["_No papers yet._", ""])
            continue
        for heading, predicate, header, separator in SUBTABLES:
            rows = [p for p in members if predicate(p)]
            if not rows:
                continue
            lines.extend([f"#### {heading}", "", header, separator])
            lines.extend(render_row(p, anchors) for p in sort_papers(rows))
            lines.append("")

    lines.append(CATALOG_END)
    return "\n".join(lines)


# ---------------------------------------------------------------- build


def replace_region(text: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(
        rf"{re.escape(start)}.*?{re.escape(end)}",
        flags=re.DOTALL,
    )
    if len(pattern.findall(text)) != 1 or text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"Expected exactly one region bounded by {start} and {end}")
    return pattern.sub(lambda _match: replacement, text)


def build(catalog_path: Path, readme_path: Path) -> str:
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    papers = data["papers"]
    check_papers(papers)
    rendered = readme_path.read_text(encoding="utf-8")
    for start, end, region in (
        (STATS_START, STATS_END, render_stats(data)),
        (TAXONOMY_START, TAXONOMY_END, render_taxonomy(papers)),
        (LENSES_START, LENSES_END, render_lenses(papers)),
        (CATALOG_START, CATALOG_END, render_catalog(papers)),
    ):
        rendered = replace_region(rendered, start, end, region)
    return rendered


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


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
        print(f"{display_path(args.readme)} is synchronized with {display_path(args.catalog)}.")
        return 0
    args.readme.write_text(rendered, encoding="utf-8")
    print(f"Rendered {display_path(args.readme)} from {display_path(args.catalog)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
