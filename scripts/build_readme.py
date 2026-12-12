#!/usr/bin/env python3
"""Generate the Awesome AI4AI README from verified structured data."""

import json
import re
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAPERS = json.loads((ROOT / "data" / "papers.json").read_text())
AUDIT = json.loads((ROOT / "data" / "closure_audit.json").read_text())
WEEKLY = json.loads((ROOT / "data" / "weekly_picks.json").read_text())
CATALOG_META = json.loads((ROOT / "data" / "catalog_meta.json").read_text())
FEATURED_BLOGS = json.loads((ROOT / "data" / "featured_blogs.json").read_text())

VENUE_MONTH = {
    "ICLR": "05", "NeurIPS": "12", "ACL": "07", "EMNLP": "11",
    "ICML": "07", "AAAI": "02", "KDD": "08", "COLM": "10",
}

SECTION_LAYOUT = [
    ("benchmarks", "🧪 Benchmarks", [
        ("benchmarks", None),
    ]),
    ("harness", "🛠️ Harness Design", [
        ("harness-design", None),
    ]),
    ("model", "🧠 Model Design", [
        ("model-design", None),
    ]),
]
SECTION_ART = {
    "benchmarks": (
        "assets/benchmarks.png",
        "92%",
        "Figure 3 from the companion survey: What Is AI4AI? A Taxonomy",
    ),
    "harness": (
        "assets/harness-design.png",
        "92%",
        "Evidence chain for reliable harness interventions",
    ),
    "model": (
        "assets/model-design.png",
        "100%",
        "Model-side interventions across plan, execute, feedback, and repair",
    ),
}
COLLECTION_PREVIEW_LIMIT = 12
COLLECTION_TABLE_BYTES = 225_000
CATALOG_DIR = ROOT / "catalog"
GITHUB_RANKING_LIMIT = 10
GITHUB_RISING_WINDOW_MONTHS = 18
VALID_SECTIONS = {
    "targets/data",
    "targets/weights",
    "targets/harness",
    "targets/substrate",
    "targets/evaluator",
    "targets/research",
    "evidence/benchmarks",
    "evidence/measurement",
    "foundations/long-horizon",
    "foundations/self-improvement",
    "analyses",
}
VALID_COLLECTIONS = {"benchmarks", "harness-design", "model-design"}


def sort_whats_new(readme):
    """Sort resolved update entries newest first, keeping undated notes last."""
    section = re.search(r"(## What's New\n)(.*?)(?=<details\b|\n## |\Z)", readme, re.S)
    if not section:
        raise ValueError("README template is missing What's New")
    entries = re.findall(r"^- .*?(?=^- |\Z)", section[2], re.M | re.S)

    def update_date(entry):
        match = re.match(r"^- .*?\*\*(\d{4}-\d{2}-\d{2})\b", entry)
        return date.fromisoformat(match[1]).isoformat() if match else ""

    # Stable sorting preserves editorial order for entries on the same date.
    entries.sort(key=update_date, reverse=True)
    prefix = section[2].split("- ", 1)[0].strip()
    content = ((prefix + "\n\n") if prefix else "\n")
    content += "\n".join(entry.rstrip() for entry in entries) + "\n\n"
    return readme[:section.start(2)] + content + readme[section.end(2):]


def validate():
    required = {
        "title", "venue", "date", "arxiv_id", "url", "citations", "code",
        "sections", "collections",
    }
    failures = []
    for key, paper in PAPERS.items():
        missing = sorted(required - set(paper))
        unknown = sorted(set(paper["sections"]) - VALID_SECTIONS)
        unknown_collections = sorted(
            set(paper.get("collections", [])) - VALID_COLLECTIONS
        )
        if missing:
            failures.append(f"{key}: missing {', '.join(missing)}")
        if unknown:
            failures.append(f"{key}: unknown sections {', '.join(unknown)}")
        if unknown_collections:
            failures.append(
                f"{key}: unknown collections {', '.join(unknown_collections)}"
            )
        if paper["arxiv_id"] and not re.fullmatch(r"\d{4}\.\d{4,5}", paper["arxiv_id"]):
            failures.append(f"{key}: malformed arXiv id {paper['arxiv_id']}")
        if paper["url"] and not paper["url"].startswith(("https://", "http://")):
            failures.append(f"{key}: malformed URL {paper['url']}")
    required_news = {"date", "kind", "source", "title", "url", "why"}
    for index, item in enumerate(WEEKLY.get("items", []), 1):
        missing = sorted(required_news - set(item))
        if missing:
            failures.append(
                f"weekly news item {index}: missing {', '.join(missing)}"
            )
        if item.get("url") and not item["url"].startswith("https://"):
            failures.append(f"weekly news item {index}: malformed URL")
    required_blog = {"date", "source", "title", "url", "why"}
    for index, item in enumerate(FEATURED_BLOGS.get("items", []), 1):
        missing = sorted(required_blog - set(item))
        if missing:
            failures.append(
                f"featured blog {index}: missing {', '.join(missing)}"
            )
        if item.get("url") and not item["url"].startswith("https://"):
            failures.append(f"featured blog {index}: malformed URL")
        if "|" in f"{item.get('title', '')}{item.get('why', '')}":
            failures.append(f"featured blog {index}: title/why must not contain |")
    audit_keys = {record["bib_key"] for record in AUDIT["records"]}
    missing_audit = sorted(audit_keys - set(PAPERS))
    if missing_audit:
        failures.append("audit records missing from catalog: " + ", ".join(missing_audit))
    if failures:
        raise SystemExit("\n".join(failures))


validate()


def sort_date(paper):
    value = str(paper["date"])
    if re.fullmatch(r"\d{4}-\d{2}", value):
        return value
    if re.fullmatch(r"\d{4}", value):
        venue = str(paper["venue"]).split(" ", 1)[0]
        return f"{value}-{VENUE_MONTH.get(venue, '06')}"
    return "0000-00"


def display_date(paper):
    if re.fullmatch(r"\d{4}", str(paper["date"])):
        return str(paper["date"])
    value = sort_date(paper)
    value = value if value != "0000-00" else str(paper["date"])
    return value


def effective_year(paper):
    """Group rankings by first public appearance, never later venue year."""
    value = sort_date(paper)
    return int(value[:4]) if value[:4].isdigit() else None


def title_cell(paper):
    title = paper["title"].replace("|", "\\|")
    return f"[**{title}**]({paper['url']})" if paper.get("url") else f"**{title}**"


def code_cell(paper):
    url = paper.get("code")
    if not url:
        return "—"
    if "github.com" in url:
        stars = paper.get("github_stars")
        suffix = f" · ★ {stars:,}" if stars is not None else ""
        return f"[GitHub]({url}){suffix}"
    return f"[Project]({url})"


def paper_table(papers, citations=True):
    headers = ["Paper", "Date"]
    if citations:
        headers.append("Citations")
    headers.append("Code")
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join(":--" if header == "Paper" else ":--:" for header in headers) + "|",
    ]
    for paper in papers:
        venue = str(paper["venue"]).replace("|", "\\|")
        # arXiv is already identified by the paper link. Repeating its label
        # and identifier across thousands of rows can truncate GitHub's README.
        label = title_cell(paper)
        if not venue.lower().startswith("arxiv"):
            label += f"<br><sub>{venue}</sub>"
        cells = [
            label,
            display_date(paper),
        ]
        if citations:
            cells.append(str(paper["citations"]) if paper["citations"] is not None else "—")
        cells.append(code_cell(paper))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def in_collection(collection):
    papers = [
        paper for paper in PAPERS.values()
        if collection in paper.get("collections", [])
    ]
    return sorted(
        papers, key=lambda paper: paper.get("first_public_date") or sort_date(paper),
        reverse=True,
    )


def months_since(value, today):
    year, month = map(int, value.split("-"))
    return max(1, (today.year - year) * 12 + today.month - month)


def github_slug(url):
    match = re.fullmatch(
        r"https://github\.com/([^/]+)/([^/#?]+?)(?:\.git)?/?", url or ""
    )
    return "/".join(match.groups()) if match else None


def preview_sort_key(paper):
    """Prefer papers with citations or adoption; fall back to recency."""
    citations = paper.get("citations") or 0
    stars = paper.get("github_stars") or 0
    has_signal = citations > 0 or stars >= 100
    return (
        has_signal,
        citations,
        stars,
        paper.get("first_public_date") or sort_date(paper),
        paper["title"],
    )


def collection_preview(papers, limit=COLLECTION_PREVIEW_LIMIT):
    """High-signal homepage preview; complete newest-first lists live in catalog/."""
    return sorted(papers, key=preview_sort_key, reverse=True)[:limit]


def rising_stars(limit=10, window=18):
    as_of = (
        CATALOG_META.get("metrics_refresh", {}).get("checked_on")
        or CATALOG_META["citations_as_of"]
    )
    today = date.fromisoformat(as_of)
    ranked = []
    for paper in PAPERS.values():
        if not paper.get("collections"):
            continue
        value = sort_date(paper)
        if value == "0000-00" or paper["citations"] is None:
            continue
        age = months_since(value, today)
        if age <= window and paper["citations"] > 0:
            ranked.append((paper["citations"] / age, paper))
    ranked.sort(key=lambda item: (-item[0], item[1]["title"]))
    return ranked[:limit]


def most_starred_repos(limit=GITHUB_RANKING_LIMIT):
    best = {}
    for paper in PAPERS.values():
        if not paper.get("collections"):
            continue
        slug = github_slug(paper.get("code"))
        stars = paper.get("github_stars")
        if not slug or stars is None:
            continue
        previous = best.get(slug)
        if previous is None or stars > previous[0] or (
            stars == previous[0] and paper["title"] < previous[1]["title"]
        ):
            best[slug] = (stars, paper)
    ranked = sorted(best.values(), key=lambda item: (-item[0], item[1]["title"]))
    return ranked[:limit]


def rising_github_repos(limit=GITHUB_RANKING_LIMIT, window=GITHUB_RISING_WINDOW_MONTHS):
    snapshot = (
        CATALOG_META.get("metrics_refresh", {}).get("checked_on")
        or CATALOG_META.get("github_stars_as_of")
        or CATALOG_META["citations_as_of"]
    )
    today = date.fromisoformat(snapshot)
    best = {}
    for paper in PAPERS.values():
        if not paper.get("collections"):
            continue
        slug = github_slug(paper.get("code"))
        stars = paper.get("github_stars")
        if not slug or not stars:
            continue
        value = sort_date(paper)
        if value == "0000-00":
            continue
        age = months_since(value, today)
        if age > window:
            continue
        velocity = stars / age
        previous = best.get(slug)
        if previous is None or velocity > previous[0] or (
            velocity == previous[0] and stars > previous[1]
        ):
            best[slug] = (velocity, stars, age, paper)
    ranked = sorted(
        best.values(),
        key=lambda item: (-item[0], -item[1], item[3]["title"]),
    )
    return ranked[:limit]


def top_by_year(year, limit=12):
    papers = [
        paper for paper in PAPERS.values()
        if paper.get("collections")
        and effective_year(paper) == year
        and paper["citations"] is not None
    ]
    return sorted(papers, key=lambda paper: -paper["citations"])[:limit]


audit_records = AUDIT["records"]

header = (ROOT / "scripts" / "header.md").read_text()
featured_marker = "<!--FEATURED_CONTENT-->"
if header.count(featured_marker) != 1:
    raise SystemExit(f"scripts/header.md must contain exactly one {featured_marker} marker")
header_lead, header_remainder = header.split(featured_marker)
parts = [header_lead.rstrip(), ""]

featured_items = FEATURED_BLOGS.get("items", [])
if featured_items:
    parts += [
        '<a id="featured-blogs"></a>',
        "",
        "## 📰 Featured Engineering Blogs",
        "",
        f"> **Updated {FEATURED_BLOGS.get('updated', WEEKLY['updated'])}.** "
        f"{FEATURED_BLOGS.get('selection', 'Primary-source engineering posts for builders.')}",
        "",
        "| Date · Source | Post | Why it matters |",
        "|:--|:--|:--|",
    ]
    for item in sorted(featured_items, key=lambda blog: blog["date"], reverse=True):
        blog_date = item["date"].replace("-", "‑")
        parts.append(
            f"| {blog_date}<br><sub>{item['source']}</sub> | "
            f"[**{item['title']}**]({item['url']}) | "
            f"{item['why']} |"
        )
    parts.append("")

parts += [
    '<a id="monthly-news"></a>',
    '<a id="weekly-news"></a>',
    "",
    f"## 📅 Weekly News · Top {len(WEEKLY['items'])}",
    "",
    f"> **Updated {WEEKLY['updated']}** · {WEEKLY['cadence']}",
    ">",
    f"> **How we select:** {WEEKLY['selection']}",
    "",
    "| Date · Type | News | Why it matters |",
    "|:--|:--|:--|",
]
for item in WEEKLY["items"]:
    news_date = item["date"].replace("-", "‑")
    parts.append(
        f"| {news_date}<br><sub>{item['kind']}</sub> | "
        f"[**{item['title']}**]({item['url']})<br><sub>{item['source']}</sub> | "
        f"{item['why']} |"
    )
parts += [
    "",
    "> **Want next week's news?** Watch the repository. Citation counts, rankings, and the "
    "weekly news picks are published with maintainer updates. "
    "[Browse past editions →](highlights/README.md)",
    "",
    "## 📈 Live Rankings",
    "",
    f"> Last complete citation snapshot: **{CATALOG_META['citations_as_of']}**, using "
    f"{' and '.join(CATALOG_META['citation_sources'])}. Rankings are discovery aids, "
    "not quality scores; audit evidence remains independent of popularity. "
    f"Last complete GitHub stars snapshot: **{CATALOG_META['github_stars_as_of']}**. "
    f"{CATALOG_META['citation_policy']} {CATALOG_META['year_grouping']}",
    "",
    "### Top Ranking Papers by Average Monthly Citations",
    "",
]

metrics_refresh = CATALOG_META.get("metrics_refresh")
if metrics_refresh:
    # Insert coverage before the ranking heading so partial updates are visible
    # without presenting retained historical counts as newly verified values.
    retained_count = len(metrics_refresh["citation_records_retained"])
    unknown_count = len(metrics_refresh["citation_records_unindexed"])
    note = (
        f'> **Latest metric check: {metrics_refresh["checked_on"]}.** '
        f'Title-verified citations for {metrics_refresh["citation_records_verified"]}/'
        f'{metrics_refresh["citation_records_checked"]} catalog records; '
        f'{retained_count} records retain prior verified counts and '
        f'{unknown_count} records remain without a verified index count. '
        f'GitHub stars refreshed for {metrics_refresh["github_records_verified"]} records '
        f'across {metrics_refresh["github_repositories_verified"]} repositories. '
    )
    unavailable_repos = metrics_refresh.get("github_repositories_unavailable", [])
    if unavailable_repos:
        repository_noun = "repository" if len(unavailable_repos) == 1 else "repositories"
        note += (
            f'{len(unavailable_repos)} configured GitHub {repository_noun} '
            'could not be refreshed; previous star counts are retained. '
        )
    note += 'Complete snapshot dates advance only when every relevant record is verified.'
    parts[-3:-3] = ["", note]

rising = rising_stars()
if rising:
    parts += [
        "| Paper | Venue | Date | Citations | Avg. cites/month | Code |",
        "|:--|:--:|:--:|:--:|:--:|:--:|",
    ]
    for velocity, paper in rising:
        parts.append(
            "| " + " | ".join([
                title_cell(paper), str(paper["venue"]), display_date(paper),
                str(paper["citations"]), f"**{velocity:.1f}**",
                code_cell(paper),
            ]) + " |"
        )
else:
    parts.append("_Citation data will appear after the first maintainer refresh._")

parts += ["", "### 🏆 Most-Cited Papers by Year", ""]
years = sorted({
    effective_year(paper)
    for paper in PAPERS.values()
    if paper.get("collections") and effective_year(paper)
}, reverse=True)
for year in years[:4]:
    papers = top_by_year(year)
    if not papers:
        continue
    parts += [
        "<details open markdown=\"1\">" if year == years[0] else "<details markdown=\"1\">",
        f"<summary><b>Top {len(papers)} of {year}</b> by citations</summary>",
        "",
        paper_table(papers, citations=True),
        "",
        "</details>",
        "",
    ]

github_checked_on = (
    CATALOG_META.get("metrics_refresh", {}).get("checked_on")
    or CATALOG_META["github_stars_as_of"]
)
parts += [
    "### ⭐ Most-Starred Open-Source Projects",
    "",
    "> Unique GitHub repositories linked from the public catalog, ranked by current "
    f"star count. Latest star check: **{github_checked_on}**.",
    "",
]
starred = most_starred_repos()
if starred:
    parts += [
        "| Project | Stars | Linked paper | Date |",
        "|:--|:--:|:--|:--:|",
    ]
    for stars, paper in starred:
        parts.append(
            "| " + " | ".join([
                f"[**{github_slug(paper['code'])}**]({paper['code']})",
                f"**{stars:,}**",
                title_cell(paper),
                display_date(paper),
            ]) + " |"
        )
else:
    parts.append("_GitHub star data will appear after the next maintainer refresh._")

parts += [
    "",
    "### 🚀 Rising Open-Source Projects",
    "",
    "> Unique repositories first appearing in the last "
    f"{GITHUB_RISING_WINDOW_MONTHS} months, ranked by stars per month "
    f"(stars ÷ months since first public appearance). Latest star check: "
    f"**{github_checked_on}**.",
    "",
]
rising_repos = rising_github_repos()
if rising_repos:
    parts += [
        "| Project | Stars | ★ / month | Linked paper | Date |",
        "|:--|:--:|:--:|:--|:--:|",
    ]
    for velocity, stars, _age, paper in rising_repos:
        parts.append(
            "| " + " | ".join([
                f"[**{github_slug(paper['code'])}**]({paper['code']})",
                f"{stars:,}",
                f"**{velocity:,.0f}**",
                title_cell(paper),
                display_date(paper),
            ]) + " |"
        )
else:
    parts.append("_Rising open-source rankings will appear after the next maintainer refresh._")
parts.append("")

parts += [header_remainder.strip(), ""]
CATALOG_DIR.mkdir(exist_ok=True)
generated_collection_pages = set()
catalog_index = [
    "# Complete AI4AI paper collections", "",
    "[← Repository overview, news and rankings](../README.md)", "",
    f"**{sum(bool(p.get('collections')) for p in PAPERS.values())} public papers**. "
    "Collections overlap; each full list is newest first. "
    f"The repository overview previews {COLLECTION_PREVIEW_LIMIT} high-signal papers "
    "per collection (citations and adoption first).", "",
]

for section_group, section_title, subsections in SECTION_LAYOUT:
    parts += [f"## {section_title}", ""]
    image_path, image_width, image_alt = SECTION_ART[section_group]
    parts += [
        '<p align="center">',
        f'  <img src="{image_path}" width="{image_width}" alt="{image_alt}">',
        "</p>",
        "",
    ]
    for section, subsection_title in subsections:
        papers = in_collection(section)
        if not papers:
            continue
        if subsection_title:
            parts += [f"### {subsection_title}", ""]
        collection_path = f"catalog/{section}.md"
        table_header, delimiter, *rows = paper_table(papers, citations=True).splitlines()
        tables = [[table_header, delimiter]]
        header_bytes = len((table_header + "\n" + delimiter + "\n").encode("utf-8"))
        table_bytes = header_bytes
        for row in rows:
            row_bytes = len((row + "\n").encode("utf-8"))
            if table_bytes + row_bytes > COLLECTION_TABLE_BYTES:
                tables.append([table_header, delimiter])
                table_bytes = header_bytes
            tables[-1].append(row)
            table_bytes += row_bytes

        names = [f"{section}.md", *(
            f"{section}-{number}.md" for number in range(2, len(tables) + 1)
        )]
        for index, (name, table) in enumerate(zip(names, tables)):
            navigation = ["[← All collections](README.md)", "[News and rankings](../README.md)"]
            if index:
                navigation.append(f"[← Previous page]({names[index - 1]})")
            if len(tables) > 1:
                navigation.append(f"Page {index + 1} of {len(tables)}")
            if index + 1 < len(tables):
                navigation.append(f"[Next page →]({names[index + 1]})")
            links = " · ".join(navigation)
            full_page = [
                f"# {section_title}", "", links, "",
                f"**{len(papers)} papers** · Complete collection, newest first. "
                "Cross-collection papers appear once in each assigned collection.", "",
                *table, "", links.replace("[News and rankings]", "[Repository overview]"), "",
            ]
            page = CATALOG_DIR / name
            page.write_text("\n".join(full_page))
            generated_collection_pages.add(page)
        catalog_index += [f"- [{section_title} · {len(papers)} papers]({section}.md)"]
        preview = collection_preview(papers)
        parts += [
            f"> **{len(papers)} papers** · Complete collection is newest first under "
            f"[`catalog/{section}.md`]({collection_path}). The homepage preview below "
            "ranks by citations and GitHub adoption so builders see high-signal work first.",
            "",
            f"**[Browse all {len(papers)} papers →]({collection_path})** · "
            f"Top {len(preview)} high-signal papers shown below.",
            "",
            paper_table(preview, citations=True),
            "",
        ]

(CATALOG_DIR / "README.md").write_text("\n".join(catalog_index) + "\n")
for collection in VALID_COLLECTIONS:
    for page in CATALOG_DIR.glob(f"{collection}-*.md"):
        if re.fullmatch(rf"{collection}-\d+\.md", page.name) and page not in generated_collection_pages:
            page.unlink()

parts.append((ROOT / "scripts" / "footer.md").read_text().rstrip())
readme = "\n".join(parts) + "\n"

toc = [
    "- [🚀 Start Here](#-start-here)",
    "- [📰 Featured Engineering Blogs](#featured-blogs)",
    f"- [📅 Weekly News · Top {len(WEEKLY['items'])}](#weekly-news)",
    "- [📈 Live Rankings](#-live-rankings)",
    "  - [Top Ranking Papers by Average Monthly Citations](#top-ranking-papers-by-average-monthly-citations)",
    "  - [🏆 Most-Cited Papers by Year](#-most-cited-papers-by-year)",
    "  - [⭐ Most-Starred Open-Source Projects](#-most-starred-open-source-projects)",
    "  - [🚀 Rising Open-Source Projects](#-rising-open-source-projects)",
    "- [🧪 Benchmarks](#-benchmarks)",
    "- [🛠️ Harness Design](#-harness-design)",
    "- [🧠 Model Design](#-model-design)",
    "- [🔬 Evidence Audit (Companion Survey Appendix)](#-evidence-audit-companion-survey-appendix)",
    "- [📚 How We Curate](#-how-we-curate)",
    "- [🔗 Related Lists](#-related-lists)",
    "- [📄 Citation](#-citation)",
    "- [🤝 Contributing](#-contributing)",
]

readme = readme.replace("<!--TOC-->", "\n".join(toc))
readme = readme.replace("<!--LASTUPDATED-->", WEEKLY["updated"])
public_count = sum(bool(paper.get("collections")) for paper in PAPERS.values())
collection_counts = {
    collection: sum(collection in paper.get("collections", []) for paper in PAPERS.values())
    for collection in ("benchmarks", "harness-design", "model-design")
}
catalog_status = (
    f'<p><strong>Living catalog: {public_count} papers</strong> · '
    f'{collection_counts["benchmarks"]} benchmarks · '
    f'{collection_counts["harness-design"]} harness studies · '
    f'{collection_counts["model-design"]} model studies<br>'
    '<sub>Collections overlap. The original survey covers 223 papers.</sub></p>'
)
readme = readme.replace("<!--CATALOGSTATUS-->", catalog_status)
research = CATALOG_META.get("research_refresh")
research_update = ""
if research:
    additions = f'{research["added_papers"]} papers added'
    promoted = research.get("promoted_papers", 0)
    if promoted:
        additions += f'; {promoted} existing source-only record promoted to the public catalog'
    research_update = (
        f'- 📚 **{research["date"]} — {additions}.** '
        'Expanded Benchmarks, Harness Design, and Model Design with verified new and '
        'previously missed papers; rebuilt the full catalog and both ranking families.'
    )
readme = readme.replace("<!--RESEARCHUPDATE-->", research_update)
readme = sort_whats_new(readme)

(ROOT / "README.md").write_text(readme)
print(
    f"README.md written: {len(PAPERS)} catalog records, "
    f"{sum(bool(paper.get('collections')) for paper in PAPERS.values())} public papers, "
    f"{sum(bool(paper.get('code')) for paper in PAPERS.values())} code links, "
    f"{len(audit_records)} audited systems"
)
