#!/usr/bin/env python3
"""Fast offline integrity checks for generated Markdown and repository assets."""

import hashlib
import json
import re
import subprocess
from datetime import date
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = [
    ROOT / "README.md",
    ROOT / "EVIDENCE.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / "data" / "README.md",
    *sorted((ROOT / "highlights").glob("*.md")),
    *sorted((ROOT / "catalog").glob("*.md")),
]
REQUIRED_ASSETS = {
    "assets/benchmarks.png",
    "assets/harness-design.png",
    "assets/logo.png",
    "assets/methodology.png",
    "assets/model-design.png",
}
VALID_COLLECTIONS = {"benchmarks", "harness-design", "model-design"}
VALID_NEWS_KINDS = {
    "Blog", "Harness release", "Model release", "Model update", "News",
    "Open-weight release", "Paper", "Research release", "Tooling release",
}
SURVEY_COLLECTION_BASELINE = {
    "benchmarks": 111,
    "harness-design": 98,
    "model-design": 26,
}
COLLECTION_HEADINGS = [
    ("benchmarks", "## 🧪 Benchmarks"),
    ("harness-design", "## 🛠️ Harness Design"),
    ("model-design", "## 🧠 Model Design"),
]
VENUE_MONTH = {
    "ICLR": "05", "NeurIPS": "12", "ACL": "07", "EMNLP": "11",
    "ICML": "07", "AAAI": "02", "KDD": "08", "COLM": "10",
}
OLD_BRANDING = (
    "Awesome Long-Horizon",
    "Awesome-Long-Horizon",
    "awesome-long-horizon",
    "Update Till Solved",
)
PRIVATE_MARKERS = {
    "absolute macOS home path": "/" + "Users/",
    "absolute Linux home path": "/" + "home/",
    "local file URL": "file" + "://",
    "corporate email": "@" + "bytedance.com",
    "internal domain": "." + "byted.org",
}
SECRET_PATTERNS = {
    "private key": re.compile(
        r"-----BEGIN (?:RSA|OPENSSH|EC|DSA) PRIVATE KEY-----"
    ),
    "GitHub token": re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"
    ),
    "OpenAI-style secret": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "AWS access key": re.compile(r"\bAKIA[A-Z0-9]{16}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
}
# Maintainer and automation addresses allowed to author commits. Anything else
# must use a @users.noreply.github.com address so contributors do not leak a
# private inbox into the public history.
PUBLIC_AUTOMATION_EMAILS = {
    "cursoragent@cursor.com",
    "noreply@anthropic.com",
    "noreply@github.com",
    "wukaiwork@outlook.com",
}

failures = []


COLLECTION_PREVIEW_LIMIT = 12


def paper_sort_date(paper):
    if paper.get("first_public_date"):
        return paper["first_public_date"]
    value = str(paper["date"])
    if re.fullmatch(r"\d{4}-\d{2}", value):
        return value
    if re.fullmatch(r"\d{4}", value):
        venue = str(paper["venue"]).split(" ", 1)[0]
        return f"{value}-{VENUE_MONTH.get(venue, '06')}"
    return "0000-00"


def preview_sort_key(paper):
    citations = paper.get("citations") or 0
    stars = paper.get("github_stars") or 0
    has_signal = citations > 0 or stars >= 100
    return (
        has_signal,
        citations,
        stars,
        paper_sort_date(paper),
        paper["title"],
    )


def collection_preview(papers, limit=COLLECTION_PREVIEW_LIMIT):
    return sorted(papers, key=preview_sort_key, reverse=True)[:limit]


def collection_section_end(readme, start):
    for heading in ("## 🔬 Evidence Audit", "## 📚 How We Curate"):
        index = readme.find(heading, start)
        if index != -1:
            return index
    raise ValueError("README is missing Evidence Audit / How We Curate")


ignored_parts = {".git", ".venv", "__pycache__", ".pytest_cache"}
ignored_files = {".DS_Store", "preview_local.html"}
if (ROOT / ".git").exists():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    ignored = subprocess.run(
        ["git", "check-ignore", "--no-index", "--stdin", "-z"],
        input=tracked, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=ROOT,
    )
    if ignored.returncode not in (0, 1):
        failures.append("could not check tracked files against .gitignore")
    for relative in ignored.stdout.decode().split("\0"):
        if relative:
            failures.append(f"tracked file is excluded by .gitignore: {relative}")
    public_paths = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT,
    ).decode().split("\0")
    paths_to_scan = [ROOT / name for name in public_paths if name]
else:
    paths_to_scan = ROOT.rglob("*")

for path in paths_to_scan:
    if (
        not path.is_file()
        or path.name in ignored_files
        or ignored_parts.intersection(path.relative_to(ROOT).parts)
    ):
        continue
    payload = path.read_bytes()
    if b"\0" in payload:
        continue
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        continue
    relative = path.relative_to(ROOT)
    for label, marker in PRIVATE_MARKERS.items():
        if marker.lower() in text.lower():
            failures.append(f"{relative} contains {label}")
    for label, pattern in SECRET_PATTERNS.items():
        if pattern.search(text):
            failures.append(f"{relative} contains a possible {label}")

commit_metadata = ""
if (ROOT / ".git").exists():
    try:
        commit_metadata = subprocess.check_output(
            ["git", "log", "-1", "--format=%ae%n%ce%n%B"],
            cwd=ROOT,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        failures.append("could not inspect commit metadata")
for email in re.findall(r"[\w.+-]+@[\w.-]+", commit_metadata):
    if (
        email.lower() not in PUBLIC_AUTOMATION_EMAILS
        and not email.lower().endswith(
            ("@users.noreply.github.com", "@noreply.github.com")
        )
    ):
        failures.append(f"commit metadata exposes a non-noreply email: {email}")

for relative in REQUIRED_ASSETS:
    path = ROOT / relative
    if not path.is_file() or path.stat().st_size == 0:
        failures.append(f"missing asset: {relative}")

for path in MARKDOWN:
    text = path.read_text()
    if path.parent.name == "catalog" and len(text.encode("utf-8")) > 230_000:
        failures.append(f"{path.relative_to(ROOT)} exceeds the GitHub rendering budget")
    if "<!--" in text and path.name == "README.md":
        failures.append("README.md still contains generator placeholders")
    for old in OLD_BRANDING:
        if old in text:
            failures.append(f"{path.relative_to(ROOT)} contains old branding: {old}")
    targets = re.findall(r"\]\(([^)]+)\)", text)
    targets += re.findall(r"""src=["']([^"']+)["']""", text)
    for target in targets:
        target = target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / unquote(target)).resolve()
        if not resolved.exists():
            failures.append(
                f"{path.relative_to(ROOT)} has missing local target: {target}"
            )

papers = json.loads((ROOT / "data" / "papers.json").read_text())
weekly = json.loads((ROOT / "data" / "weekly_picks.json").read_text())
featured_blogs = json.loads((ROOT / "data" / "featured_blogs.json").read_text())
audit = json.loads((ROOT / "data" / "closure_audit.json").read_text())
catalog_meta = json.loads((ROOT / "data" / "catalog_meta.json").read_text())

if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", catalog_meta.get("citations_as_of", "")):
    failures.append("catalog_meta.json has an invalid citations_as_of date")
if not re.fullmatch(
    r"\d{4}-\d{2}-\d{2}", catalog_meta.get("github_stars_as_of", "")
):
    failures.append("catalog_meta.json has an invalid github_stars_as_of date")
if set(catalog_meta.get("public_collections", [])) != VALID_COLLECTIONS:
    failures.append("catalog_meta.json does not declare the three public collections")
metadata_baseline = catalog_meta.get("survey_baseline", {})
for collection, expected in SURVEY_COLLECTION_BASELINE.items():
    if metadata_baseline.get(collection) != expected:
        failures.append(f"catalog_meta.json has a stale {collection} baseline")
if metadata_baseline.get("unique_papers") != 223:
    failures.append("catalog_meta.json has a stale unique-paper baseline")

try:
    weekly_updated = date.fromisoformat(weekly["updated"])
except (KeyError, ValueError):
    weekly_updated = None
    failures.append("weekly_picks.json has an invalid updated date")
news_items = weekly.get("items", [])
if not 1 <= len(news_items) <= 11:
    failures.append("weekly_picks.json must contain 1–11 news items")
if not weekly.get("selection"):
    failures.append("weekly_picks.json has no selection policy")
required_news_fields = {"date", "kind", "source", "title", "url", "why"}
news_urls = []
for index, item in enumerate(news_items, 1):
    missing_fields = sorted(required_news_fields - set(item))
    if missing_fields:
        failures.append(
            f"weekly news item {index} is missing: {', '.join(missing_fields)}"
        )
        continue
    news_urls.append(item["url"])
    if item["kind"] not in VALID_NEWS_KINDS:
        failures.append(f"weekly news item {index} has an invalid kind: {item['kind']}")
    if not item["url"].startswith("https://"):
        failures.append(f"weekly news item {index} has an invalid URL")
    try:
        published = date.fromisoformat(item["date"])
    except ValueError:
        failures.append(f"weekly news item {index} has an invalid date")
        continue
    if weekly_updated and not 0 <= (weekly_updated - published).days <= 30:
        failures.append(f"news item {index} falls outside the rolling 30-day window")
if len(news_urls) != len(set(news_urls)):
    failures.append("weekly_picks.json contains duplicate news URLs")
current_archive = ROOT / "highlights" / f"{weekly['updated']}.md"
if not current_archive.is_file():
    failures.append(f"current weekly edition is not archived: {current_archive.name}")
else:
    fingerprint = hashlib.sha256(
        json.dumps(
            weekly, sort_keys=True, ensure_ascii=False, separators=(",", ":")
        ).encode()
    ).hexdigest()
    if f"<!-- weekly-news-sha256:{fingerprint} -->" not in current_archive.read_text():
        failures.append("current weekly archive does not match weekly_picks.json")

try:
    featured_updated = date.fromisoformat(featured_blogs["updated"])
except (KeyError, ValueError):
    featured_updated = None
    failures.append("featured_blogs.json has an invalid updated date")
featured_items = featured_blogs.get("items", [])
if not 1 <= len(featured_items) <= 12:
    failures.append("featured_blogs.json must contain 1–12 engineering blog items")
if not featured_blogs.get("selection"):
    failures.append("featured_blogs.json has no selection policy")
if featured_updated and weekly_updated and (weekly_updated - featured_updated).days > 30:
    failures.append(
        f"featured_blogs.json is stale ({featured_updated.isoformat()} vs weekly "
        f"{weekly_updated.isoformat()}); review primary engineering blogs and update it"
    )
required_blog_fields = {"date", "source", "title", "url", "why"}
blog_urls = []
blog_dates = []
for index, item in enumerate(featured_items, 1):
    missing_fields = sorted(required_blog_fields - set(item))
    if missing_fields:
        failures.append(
            f"featured blog item {index} is missing: {', '.join(missing_fields)}"
        )
        continue
    blog_urls.append(item["url"])
    blog_dates.append(item["date"])
    if not item["url"].startswith("https://"):
        failures.append(f"featured blog item {index} has an invalid URL")
    if "|" in str(item["title"]) or "|" in str(item["why"]):
        failures.append(f"featured blog item {index} contains '|' in title or why")
    try:
        published = date.fromisoformat(item["date"])
    except ValueError:
        failures.append(f"featured blog item {index} has an invalid date")
        continue
    if featured_updated and published > featured_updated:
        failures.append(f"featured blog item {index} date is newer than featured_blogs updated")
if len(blog_urls) != len(set(blog_urls)):
    failures.append("featured_blogs.json contains duplicate blog URLs")
if blog_dates != sorted(blog_dates, reverse=True):
    failures.append("featured_blogs.json items are not sorted newest first")

audit_keys = [record["bib_key"] for record in audit["records"]]
missing = sorted(set(audit_keys) - set(papers))
if missing:
    failures.append("audit records absent from papers.json: " + ", ".join(missing))

audit_by_key = {record["bib_key"]: record for record in audit["records"]}
for key, record in audit_by_key.items():
    expected = {
        "target": record["target_layer"],
        "evidence": record["evidence_profile"],
        "source_tier": record["verification"]["source_tier"],
        "confidence": record["verification"]["confidence"],
    }
    if papers[key].get("audit") != expected:
        failures.append(f"duplicated audit metadata drifted for: {key}")

for key, paper in papers.items():
    if not re.fullmatch(r"\d{4}(?:-\d{2})?", str(paper["date"])):
        failures.append(f"invalid first-appearance date for {key}: {paper['date']}")
    if paper.get("audit") and key not in audit_by_key:
        failures.append(f"paper has audit metadata without source record: {key}")
    if "github.com" in (paper.get("code") or ""):
        stars = paper.get("github_stars")
        if isinstance(stars, bool) or not isinstance(stars, int) or stars < 0:
            failures.append(f"GitHub code record has no valid star count: {key}")
    collections = paper.get("collections")
    if not isinstance(collections, list):
        failures.append(f"paper has no collections list: {key}")
        continue
    unknown = sorted(set(collections) - VALID_COLLECTIONS)
    if unknown:
        failures.append(f"paper has unknown collections ({', '.join(unknown)}): {key}")
    if len(collections) != len(set(collections)):
        failures.append(f"paper has duplicate collection assignments: {key}")

for collection, minimum in SURVEY_COLLECTION_BASELINE.items():
    count = sum(collection in paper.get("collections", []) for paper in papers.values())
    if count < minimum:
        failures.append(
            f"{collection} collection fell below survey baseline: {count} < {minimum}"
        )

public_papers = sum(bool(paper.get("collections")) for paper in papers.values())
if public_papers < 223:
    failures.append(f"public survey catalog fell below 223 unique papers: {public_papers}")

readme = (ROOT / "README.md").read_text()
# Keep a conservative source-size budget: GitHub truncated the growing
# catalog mid-table even though local Markdown previews rendered every row.
readme_bytes = len(readme.encode("utf-8"))
if readme_bytes > 500_000:
    failures.append(
        f"README exceeds the GitHub rendering budget: {readme_bytes:,} > 500,000 bytes; "
        "reduce redundant formatting and verify the live page through its footer"
    )
updates_section = re.search(
    r"## What's New\n(.*?)(?=<details\b|\n## |\Z)", readme, re.S
)
if not updates_section:
    failures.append("README is missing What's New")
else:
    update_entries = re.findall(r"^- .+", updates_section[1], re.M)
    update_dates = []
    for entry in update_entries:
        match = re.match(r"^- .*?\*\*(\d{4}-\d{2}-\d{2})\b", entry)
        value = match[1] if match else ""
        if value:
            try:
                date.fromisoformat(value)
            except ValueError:
                failures.append(f"What's New has an invalid date: {value}")
        update_dates.append(value)
    if not update_entries:
        failures.append("What's New contains no update entries")
    if update_dates != sorted(update_dates, reverse=True):
        failures.append("What's New must be newest first, with undated notes last")

news_heading = f"## 📅 Weekly News · Top {len(news_items)}"
if news_heading not in readme:
    failures.append("README is missing the news heading")
else:
    news_section = readme[
        readme.index(news_heading):readme.index("## 📈 Live Rankings")
    ]
    for item in news_items:
        title = str(item.get("title", "")).replace("|", "\\|")
        fragment = f"[**{title}**]({item.get('url', '')})"
        if news_section.count(fragment) != 1:
            failures.append(f"README does not render news exactly once: {title}")
    if [item.get("date") for item in news_items] != sorted(
        (item.get("date") for item in news_items), reverse=True
    ):
        failures.append("news items are not newest first")

blogs_heading = "## 📰 Featured Engineering Blogs"
if blogs_heading not in readme:
    failures.append("README is missing the Featured Engineering Blogs heading")
else:
    rankings_pos = readme.index("## 📈 Live Rankings")
    blogs_pos = readme.index(blogs_heading)
    benchmarks_pos = readme.index("## 🧪 Benchmarks")
    if not (rankings_pos < blogs_pos < benchmarks_pos):
        failures.append(
            "Featured Engineering Blogs must appear after Live Rankings and before Benchmarks"
        )
    blogs_section = readme[blogs_pos:benchmarks_pos]
    for item in featured_items:
        title = str(item.get("title", "")).replace("|", "\\|")
        fragment = f"[**{title}**]({item.get('url', '')})"
        if blogs_section.count(fragment) != 1:
            failures.append(f"README does not render featured blog exactly once: {title}")

catalog_index_path = ROOT / "catalog" / "README.md"
if not catalog_index_path.is_file():
    failures.append("missing full collection index")
else:
    catalog_index = catalog_index_path.read_text()
    if f"**{public_papers} public papers**" not in catalog_index:
        failures.append("full collection index has a stale unique public count")
    for collection in VALID_COLLECTIONS:
        if f"]({collection}.md)" not in catalog_index:
            failures.append(f"full collection index does not link to {collection}")

collection_pages = []
for index, (collection, heading) in enumerate(COLLECTION_HEADINGS):
    if heading not in readme:
        failures.append(f"README is missing collection heading: {heading}")
        continue
    start = readme.index(heading)
    end = (
        readme.index(COLLECTION_HEADINGS[index + 1][1], start)
        if index + 1 < len(COLLECTION_HEADINGS)
        else collection_section_end(readme, start)
    )
    section = readme[start:end]
    if "| Paper | Date | Citations | Code |" not in section:
        failures.append(f"README {collection} table is missing the Citations column")
    mapped = [
        paper for paper in papers.values()
        if collection in paper.get("collections", [])
    ]
    if f"**{len(mapped)} papers**" not in section:
        failures.append(f"README has a stale {collection} paper count")
    full_path = ROOT / "catalog" / f"{collection}.md"
    if not full_path.is_file():
        failures.append(f"missing full collection page: {collection}")
        continue
    numbered = sorted(
        (int(match[1]), path)
        for path in full_path.parent.glob(f"{collection}-*.md")
        if (match := re.fullmatch(rf"{collection}-(\d+)\.md", path.name))
    )
    if [number for number, _ in numbered] != list(range(2, len(numbered) + 2)):
        failures.append(f"full {collection} collection has nonconsecutive pages")
    paths = [full_path, *(path for _, path in numbered)]
    pages = [path.read_text() for path in paths]
    collection_pages.extend(pages)
    for page_index, (path, page) in enumerate(zip(paths, pages)):
        if f"**{len(mapped)} papers**" not in page:
            failures.append(f"{path.name} has a stale collection count")
        if "| Paper | Date | Citations | Code |" not in page:
            failures.append(f"{path.name} is missing its paper table")
        if page_index and f"[← Previous page]({paths[page_index - 1].name})" not in page:
            failures.append(f"{path.name} is missing the previous-page link")
        if page_index + 1 < len(paths) and f"[Next page →]({paths[page_index + 1].name})" not in page:
            failures.append(f"{path.name} is missing the next-page link")
    full_text = "\n".join(pages)
    if f"](catalog/{collection}.md)" not in section:
        failures.append(f"README does not link to the full {collection} page")
    expected_preview = collection_preview(mapped)
    rendered_preview = re.findall(r"\[\*\*.*?\*\*\]\(([^)]+)\)", section)
    if rendered_preview != [paper["url"] for paper in expected_preview]:
        failures.append(
            f"README {collection} preview must show the top "
            f"{COLLECTION_PREVIEW_LIMIT} high-signal papers"
        )
    rendered_full = re.findall(r"\[\*\*.*?\*\*\]\(([^)]+)\)", full_text)
    if len(rendered_full) != len(mapped):
        failures.append(f"full {collection} page has extra or missing paper rows")
    positions = []
    for paper in mapped:
        title = str(paper["title"]).replace("|", "\\|")
        fragment = f"[**{title}**]({paper['url']})"
        occurrences = full_text.count(fragment)
        if occurrences != 1:
            failures.append(
                f"full page renders {occurrences} copies of {collection} paper: "
                f"{paper['title']}"
            )
        else:
            positions.append((paper_sort_date(paper), full_text.index(fragment)))
    ordered_positions = [position for _, position in sorted(
        positions, key=lambda item: item[0], reverse=True
    )]
    if ordered_positions != sorted(ordered_positions):
        failures.append(f"full {collection} collection is not newest first")

for key, paper in papers.items():
    if (
        not paper.get("collections")
        or "github.com" not in (paper.get("code") or "")
    ):
        continue
    expected = f"[GitHub]({paper['code']}) · ★ {paper['github_stars']:,}"
    if expected not in readme and not any(expected in page for page in collection_pages):
        failures.append(f"published catalog is missing GitHub stars for: {key}")

if failures:
    raise SystemExit("\n".join(failures))

print(
    f"repository check passed: {len(papers)} papers, "
    f"{public_papers} public, {len(audit['records'])} audit records, "
    f"{len(REQUIRED_ASSETS)} assets"
)
