#!/usr/bin/env python3
"""
Export the public English Daato Freshdesk knowledge base to Markdown.

The script intentionally uses only Python's standard library so the export can
be repeated from a clean workstation without package installation.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import html
import json
import os
import posixpath
import re
import shutil
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Callable, Iterable


BASE_URL = "https://daato.freshdesk.com"
SEED_URLS = [
    f"{BASE_URL}/en/support/home",
    f"{BASE_URL}/en/support/solutions",
]
ARTICLE_PATH_RE = re.compile(r"^/(?:[a-z]{2}/)?support/solutions/articles/(\d+)(?:-[^/?#]*)?$")
ARTICLE_HREF_RE = re.compile(
    r"""href=["']([^"']*(?:/en)?/support/solutions/articles/\d+(?:-[^"'/?#]*)?)["']""",
    re.IGNORECASE,
)
DEFAULT_SSL_CONTEXT = ssl.create_default_context()
INSECURE_SSL_CONTEXT = ssl._create_unverified_context()
VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


@dataclasses.dataclass
class Node:
    tag: str
    attrs: dict[str, str]
    children: list["Node | str"]

    def text(self) -> str:
        parts: list[str] = []

        def walk(item: Node | str) -> None:
            if isinstance(item, str):
                parts.append(item)
                return
            for child in item.children:
                walk(child)

        walk(self)
        return normalize_ws("".join(parts))


class TreeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("document", {}, [])
        self.stack = [self.root]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        node = Node(tag, {k.lower(): v or "" for k, v in attrs}, [])
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag.lower() not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        for idx in range(len(self.stack) - 1, 0, -1):
            if self.stack[idx].tag == tag:
                del self.stack[idx:]
                return

    def handle_data(self, data: str) -> None:
        if data:
            self.stack[-1].children.append(data)


@dataclasses.dataclass
class Article:
    article_id: str
    source_url: str
    canonical_url: str
    title: str
    modified: str
    breadcrumbs: list[str]
    category: str
    folder: str
    content: Node
    html: str
    discovered_order: int
    markdown_path: str = ""
    asset_count: int = 0


def normalize_ws(value: str) -> str:
    value = value.replace("\xa0", " ")
    value = re.sub(r"[ \t\r\n]+", " ", value)
    return value.strip()


def clean_slug(value: str, fallback: str = "untitled") -> str:
    value = urllib.parse.unquote(html.unescape(value))
    value = value.replace("&", " and ")
    value = value.replace("CO₂", "CO2").replace("co₂", "co2")
    value = value.replace("–", "-").replace("—", "-")
    value = re.sub(r"[^A-Za-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-").lower()
    return value or fallback


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def parse_html(raw: str) -> Node:
    parser = TreeBuilder()
    parser.feed(raw)
    parser.close()
    return parser.root


def class_names(node: Node) -> set[str]:
    return set(node.attrs.get("class", "").split())


def has_class(node: Node, class_name: str) -> bool:
    return class_name in class_names(node)


def walk_nodes(node: Node) -> Iterable[Node]:
    yield node
    for child in node.children:
        if isinstance(child, Node):
            yield from walk_nodes(child)


def find_first(node: Node, predicate: Callable[[Node], bool]) -> Node | None:
    for item in walk_nodes(node):
        if predicate(item):
            return item
    return None


def find_all(node: Node, predicate: Callable[[Node], bool]) -> list[Node]:
    return [item for item in walk_nodes(node) if predicate(item)]


def child_nodes(node: Node, tag: str | None = None) -> list[Node]:
    out: list[Node] = []
    for child in node.children:
        if isinstance(child, Node) and (tag is None or child.tag == tag):
            out.append(child)
    return out


def get_meta(root: Node, *, attr: str, value: str, content_attr: str = "content") -> str:
    node = find_first(root, lambda n: n.tag == "meta" and n.attrs.get(attr) == value)
    return node.attrs.get(content_attr, "") if node else ""


def get_canonical(root: Node, fallback: str) -> str:
    node = find_first(root, lambda n: n.tag == "link" and n.attrs.get("rel") == "canonical")
    return node.attrs.get("href", fallback) if node else fallback


def article_id_from_url(url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    path = parsed.path
    match = ARTICLE_PATH_RE.match(path)
    return match.group(1) if match else None


def article_id_from_link_target(url: str) -> str | None:
    article_id = article_id_from_url(url)
    if article_id:
        return article_id
    decoded = urllib.parse.unquote(url)
    match = re.search(r"/(?:[a-z]{2}/)?support/solutions/articles/(\d+)(?:-[^\s)'\"<>]*)?", decoded)
    return match.group(1) if match else None


def normalize_url(url: str, base_url: str) -> str:
    full = urllib.parse.urljoin(base_url, html.unescape(url))
    parsed = urllib.parse.urlparse(full)
    return urllib.parse.urlunparse((parsed.scheme, parsed.netloc, parsed.path, "", "", ""))


def extract_article_links(raw: str, page_url: str) -> list[str]:
    links: list[str] = []
    seen_ids: set[str] = set()
    for href in ARTICLE_HREF_RE.findall(raw):
        url = normalize_url(href, page_url)
        article_id = article_id_from_url(url)
        if not article_id or article_id in seen_ids:
            continue
        seen_ids.add(article_id)
        links.append(url)
    return links


def extract_breadcrumbs(root: Node, raw: str) -> list[str]:
    ol = find_first(root, lambda n: n.tag == "ol" and has_class(n, "breadcrumb"))
    if not ol:
        return []

    crumbs: list[str] = []
    seen: set[str] = set()
    for link in find_all(ol, lambda n: n.tag == "a"):
        text = link.text()
        if not text or text == "...":
            continue
        if text in {"Home", "Knowledge base"}:
            continue
        if text not in seen:
            seen.add(text)
            crumbs.append(text)
    return crumbs


def open_url(request: urllib.request.Request, timeout: int):
    try:
        return urllib.request.urlopen(request, timeout=timeout, context=DEFAULT_SSL_CONTEXT)
    except urllib.error.URLError as exc:
        reason = getattr(exc, "reason", None)
        if isinstance(reason, ssl.SSLCertVerificationError):
            return urllib.request.urlopen(request, timeout=timeout, context=INSECURE_SSL_CONTEXT)
        raise


def fetch(url: str, retries: int = 3, timeout: int = 20) -> tuple[str, str, str]:
    headers = {
        "User-Agent": "DaatoDocsExporter/1.0 (+https://daato.freshdesk.com)",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en",
    }
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            request = urllib.request.Request(url, headers=headers)
            with open_url(request, timeout=timeout) as response:
                final_url = response.geturl()
                charset = response.headers.get_content_charset() or "utf-8"
                body = response.read().decode(charset, errors="replace")
                return body, final_url, response.headers.get("content-type", "")
        except Exception as exc:  # noqa: BLE001 - keep retry logic compact.
            last_error = exc
            if attempt < retries:
                time.sleep(1.5 * attempt)
    raise RuntimeError(f"Failed to fetch {url}: {last_error}") from last_error


def parse_article(raw: str, source_url: str, final_url: str, order: int) -> Article | None:
    root = parse_html(raw)
    content = find_first(root, lambda n: n.tag == "div" and has_class(n, "fw-content--single-article"))
    if not content:
        return None

    title_node = find_first(root, lambda n: n.tag == "h1" and has_class(n, "fw-page-title"))
    title = title_node.text() if title_node else get_meta(root, attr="property", value="og:title")
    title = title or "Untitled article"

    canonical_url = get_canonical(root, final_url)
    article_id = article_id_from_url(canonical_url) or article_id_from_url(final_url) or article_id_from_url(source_url)
    if not article_id:
        return None

    meta_info = find_first(root, lambda n: n.tag == "div" and has_class(n, "fw-search-meta-info"))
    modified = ""
    if meta_info:
        paragraph = find_first(meta_info, lambda n: n.tag == "p")
        if paragraph:
            modified = paragraph.text()
            modified = re.sub(r"^Modified on\s+", "", modified, flags=re.IGNORECASE)

    breadcrumbs = extract_breadcrumbs(root, raw)
    category = breadcrumbs[0] if len(breadcrumbs) >= 1 else "Uncategorized"
    folder = breadcrumbs[1] if len(breadcrumbs) >= 2 else "General"

    return Article(
        article_id=article_id,
        source_url=source_url,
        canonical_url=canonical_url,
        title=title,
        modified=modified,
        breadcrumbs=breadcrumbs,
        category=category,
        folder=folder,
        content=content,
        html=raw,
        discovered_order=order,
    )


class MarkdownConverter:
    def __init__(
        self,
        *,
        source_url: str,
        article_id: str,
        output_root: Path,
        markdown_path: str,
        article_paths: dict[str, str],
        download_assets: bool,
    ) -> None:
        self.source_url = source_url
        self.article_id = article_id
        self.output_root = output_root
        self.markdown_path = markdown_path
        self.markdown_dir = posixpath.dirname(markdown_path) or "."
        self.article_paths = article_paths
        self.download_assets = download_assets
        self.assets_seen: dict[str, str] = {}
        self.asset_count = 0

    def convert(self, node: Node) -> str:
        return clean_markdown(self.render_children(node))

    def render(self, item: Node | str) -> str:
        if isinstance(item, str):
            return item.replace("\xa0", " ")

        tag = item.tag
        if tag in {"script", "style"}:
            return ""
        if tag in {"strong", "b"}:
            text = clean_inline(self.render_children(item))
            return f"**{text}**" if text else ""
        if tag in {"em", "i"}:
            text = clean_inline(self.render_children(item))
            return f"*{text}*" if text else ""
        if tag == "code":
            text = item.text()
            return f"`{text}`" if text else ""
        if tag == "a":
            return self.render_link(item)
        if tag == "br":
            return "\n"
        if tag == "img":
            return self.render_image(item)
        if tag == "iframe":
            return self.render_iframe(item)
        if tag in {"p", "div", "section", "article"}:
            text = self.render_children(item).strip()
            return f"{text}\n\n" if text else ""
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            level = int(tag[1])
            text = clean_inline(self.render_children(item))
            return f"\n\n{'#' * level} {text}\n\n" if text else ""
        if tag in {"ul", "ol"}:
            return self.render_list(item, ordered=(tag == "ol"))
        if tag == "li":
            return self.render_children(item).strip()
        if tag == "blockquote":
            body = clean_markdown(self.render_children(item))
            quoted = "\n".join(f"> {line}" if line else ">" for line in body.splitlines())
            return f"\n\n{quoted}\n\n"
        if tag == "pre":
            text = item.text()
            return f"\n\n```\n{text}\n```\n\n" if text else ""
        if tag == "hr":
            return "\n\n---\n\n"
        if tag == "table":
            return self.render_table(item)
        if tag in {"thead", "tbody", "tfoot", "tr", "td", "th", "span", "center"}:
            return self.render_children(item)
        return self.render_children(item)

    def render_children(self, node: Node) -> str:
        return "".join(self.render(child) for child in node.children)

    def render_link(self, node: Node) -> str:
        href = node.attrs.get("href", "").strip()
        text = clean_inline(self.render_children(node))
        if not text:
            return ""
        if not href:
            return text
        url = self.rewrite_url(href)
        if text == url:
            return f"<{url}>"
        return f"[{text}]({url})"

    def render_image(self, node: Node) -> str:
        src = node.attrs.get("src") or node.attrs.get("data-src") or ""
        if not src:
            return ""
        alt = clean_inline(node.attrs.get("alt", "")) or "Image"
        url = self.rewrite_asset_url(src)
        return f"\n\n![{alt}]({url})\n\n"

    def render_iframe(self, node: Node) -> str:
        src = node.attrs.get("src", "").strip()
        if not src:
            return ""
        title = clean_inline(node.attrs.get("title", "")) or "Embedded video"
        url = urllib.parse.urljoin(self.source_url, html.unescape(src))
        return f"\n\n> Video: [{title}]({url})\n\n"

    def render_list(self, node: Node, *, ordered: bool) -> str:
        lines: list[str] = []
        items = child_nodes(node, "li")
        for idx, item in enumerate(items, start=1):
            prefix = f"{idx}. " if ordered else "- "
            body = clean_markdown(self.render_children(item)).strip()
            if not body:
                continue
            body_lines = body.splitlines()
            lines.append(prefix + body_lines[0])
            for line in body_lines[1:]:
                lines.append(("   " if ordered else "  ") + line if line else "")
        return "\n".join(lines) + "\n\n" if lines else ""

    def render_table(self, node: Node) -> str:
        rows = []
        for tr in find_all(node, lambda n: n.tag == "tr"):
            cells = []
            for cell in child_nodes(tr):
                if cell.tag not in {"th", "td"}:
                    continue
                text = clean_inline(self.render_children(cell))
                text = text.replace("|", "\\|")
                cells.append(text)
            if cells:
                rows.append(cells)
        if not rows:
            return ""

        width = max(len(row) for row in rows)
        rows = [row + [""] * (width - len(row)) for row in rows]
        header = rows[0]
        out = [
            "| " + " | ".join(header) + " |",
            "| " + " | ".join("---" for _ in header) + " |",
        ]
        for row in rows[1:]:
            out.append("| " + " | ".join(row) + " |")
        return "\n\n" + "\n".join(out) + "\n\n"

    def rewrite_url(self, href: str) -> str:
        full = urllib.parse.urljoin(self.source_url, html.unescape(href))
        article_id = article_id_from_link_target(full)
        if article_id and article_id in self.article_paths:
            target = self.article_paths[article_id]
            return relpath_posix(target, self.markdown_dir)
        return full

    def rewrite_asset_url(self, src: str) -> str:
        full = urllib.parse.urljoin(self.source_url, html.unescape(src))
        if not self.download_assets:
            return full
        if full in self.assets_seen:
            return relpath_posix(self.assets_seen[full], self.markdown_dir)

        self.asset_count += 1
        ext = asset_extension(full)
        asset_rel = f"assets/articles/{self.article_id}/image-{self.asset_count:03d}{ext}"
        asset_path = self.output_root / Path(asset_rel)
        asset_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            download_binary(full, asset_path)
            self.assets_seen[full] = asset_rel
            return relpath_posix(asset_rel, self.markdown_dir)
        except Exception as exc:  # noqa: BLE001 - keep export resilient.
            print(f"warning: failed to download asset {full}: {exc}", file=sys.stderr)
            self.asset_count -= 1
            return full


def clean_inline(value: str) -> str:
    value = value.replace("\xa0", " ")
    value = re.sub(r"[ \t\r\n]+", " ", value)
    return value.strip()


def clean_markdown(value: str) -> str:
    value = value.replace("\xa0", " ")
    value = re.sub(r"[ \t]+$", "", value, flags=re.MULTILINE)
    value = re.sub(r"\n{4,}", "\n\n\n", value)
    value = re.sub(r"\*\*\s+\*\*", "", value)
    return value.strip() + "\n"


def relpath_posix(target: str, start: str) -> str:
    return posixpath.relpath(target, start=start or ".")


def asset_extension(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    ext = posixpath.splitext(parsed.path)[1].lower()
    if ext and re.match(r"^\.[a-z0-9]{1,6}$", ext):
        return ext
    return ".png"


def download_binary(url: str, path: Path, timeout: int = 45) -> None:
    headers = {"User-Agent": "DaatoDocsExporter/1.0"}
    request = urllib.request.Request(url, headers=headers)
    with open_url(request, timeout=timeout) as response:
        data = response.read()
        path.write_bytes(data)


def assign_markdown_paths(articles: list[Article]) -> dict[str, str]:
    used: set[str] = set()
    paths: dict[str, str] = {}
    for article in sorted(articles, key=lambda item: item.discovered_order):
        category = clean_slug(article.category, "uncategorized")
        folder = clean_slug(article.folder, "general")
        url_slug = clean_slug(posixpath.basename(urllib.parse.urlparse(article.canonical_url).path), article.article_id)
        if not url_slug.startswith(article.article_id):
            url_slug = f"{article.article_id}-{url_slug}"
        rel = f"content/{category}/{folder}/{url_slug}.md"
        candidate = rel
        suffix = 2
        while candidate in used:
            candidate = rel.removesuffix(".md") + f"-{suffix}.md"
            suffix += 1
        article.markdown_path = candidate
        used.add(candidate)
        paths[article.article_id] = candidate
    return paths


def write_article(
    article: Article,
    output_root: Path,
    article_paths: dict[str, str],
    fetched_at: str,
    download_assets: bool,
) -> None:
    converter = MarkdownConverter(
        source_url=article.canonical_url,
        article_id=article.article_id,
        output_root=output_root,
        markdown_path=article.markdown_path,
        article_paths=article_paths,
        download_assets=download_assets,
    )
    body = converter.convert(article.content)
    article.asset_count = converter.asset_count

    frontmatter = [
        "---",
        f"title: {yaml_string(article.title)}",
        f"source_url: {yaml_string(article.canonical_url)}",
        f"article_id: {yaml_string(article.article_id)}",
        f"category: {yaml_string(article.category)}",
        f"folder: {yaml_string(article.folder)}",
        f"breadcrumbs: {yaml_string(article.breadcrumbs)}",
        f"modified: {yaml_string(article.modified)}",
        f"fetched_at: {yaml_string(fetched_at)}",
        "---",
        "",
        f"# {article.title}",
        "",
        f"Source: [{article.canonical_url}]({article.canonical_url})",
        "",
    ]
    if article.breadcrumbs:
        frontmatter.extend([f"Path: {' > '.join(article.breadcrumbs)}", ""])

    path = output_root / article.markdown_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(frontmatter).rstrip() + "\n\n" + body, encoding="utf-8")


def write_readme(output_root: Path, articles: list[Article], fetched_at: str) -> None:
    lines = [
        "# Daato Freshdesk Knowledge Base",
        "",
        "Markdown export of the public English Daato Freshdesk support center.",
        "",
        f"- Source: <{BASE_URL}/en/support/solutions>",
        f"- Fetched at: `{fetched_at}`",
        f"- Articles: `{len(articles)}`",
        "",
        "## Article Index",
        "",
    ]

    sorted_articles = sorted(articles, key=lambda item: (item.category.lower(), item.folder.lower(), item.discovered_order))
    current_category = None
    current_folder = None
    for article in sorted_articles:
        if article.category != current_category:
            current_category = article.category
            current_folder = None
            lines.extend([f"### {article.category}", ""])
        if article.folder != current_folder:
            current_folder = article.folder
            lines.extend([f"#### {article.folder}", ""])
        lines.append(f"- [{article.title}]({article.markdown_path})")
    lines.append("")
    (output_root / "README.md").write_text("\n".join(lines), encoding="utf-8")


def write_metadata(output_root: Path, articles: list[Article], fetched_at: str) -> None:
    metadata = {
        "source": f"{BASE_URL}/en/support/solutions",
        "fetched_at": fetched_at,
        "article_count": len(articles),
        "articles": [
            {
                "article_id": article.article_id,
                "title": article.title,
                "source_url": article.canonical_url,
                "modified": article.modified,
                "breadcrumbs": article.breadcrumbs,
                "category": article.category,
                "folder": article.folder,
                "markdown_path": article.markdown_path,
                "asset_count": article.asset_count,
            }
            for article in sorted(articles, key=lambda item: item.discovered_order)
        ],
    }
    metadata_dir = output_root / "metadata"
    metadata_dir.mkdir(parents=True, exist_ok=True)
    (metadata_dir / "freshdesk-articles.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def clean_output(output_root: Path) -> None:
    for name in ["content", "assets", "metadata"]:
        path = output_root / name
        if path.exists():
            shutil.rmtree(path)
    readme = output_root / "README.md"
    if readme.exists():
        readme.unlink()


def crawl(delay: float) -> list[Article]:
    discovered: dict[str, str] = {}
    queue: list[str] = []
    order_by_id: dict[str, int] = {}

    def add_url(url: str) -> None:
        article_id = article_id_from_url(url)
        if not article_id or article_id in discovered:
            return
        discovered[article_id] = url
        order_by_id[article_id] = len(order_by_id) + 1
        queue.append(url)

    for seed in SEED_URLS:
        print(f"fetching seed {seed}", flush=True)
        raw, final_url, _ = fetch(seed)
        before = len(discovered)
        for url in extract_article_links(raw, final_url):
            add_url(url)
        print(f"seed discovered {len(discovered) - before} article links", flush=True)

    articles: dict[str, Article] = {}
    processed: set[str] = set()
    failures: list[tuple[str, str]] = []

    while queue:
        url = queue.pop(0)
        article_id = article_id_from_url(url)
        if not article_id or article_id in processed:
            continue
        processed.add(article_id)

        try:
            raw, final_url, _ = fetch(url)
            article = parse_article(raw, url, final_url, order_by_id.get(article_id, len(order_by_id) + 1))
            if article:
                articles[article.article_id] = article
                canonical_id = article.article_id
                discovered[canonical_id] = article.canonical_url
                for linked in extract_article_links(raw, final_url):
                    add_url(linked)
            else:
                failures.append((url, "no article content found"))
        except Exception as exc:  # noqa: BLE001 - continue with the rest of the export.
            failures.append((url, str(exc)))

        if len(processed) % 25 == 0:
            print(f"fetched {len(processed)} articles; queued {len(queue)}", flush=True)
        time.sleep(delay)

    if failures:
        print("Failures:", file=sys.stderr)
        for url, reason in failures:
            print(f"- {url}: {reason}", file=sys.stderr)

    return list(articles.values())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=str(Path.home() / "Projects" / "daato-docs" / "docs" / "99-source-freshdesk"),
    )
    parser.add_argument("--delay", type=float, default=0.15, help="Delay between article requests in seconds.")
    parser.add_argument("--no-assets", action="store_true", help="Do not download embedded images.")
    parser.add_argument("--no-clean", action="store_true", help="Do not remove previously generated output dirs.")
    args = parser.parse_args()

    output_root = Path(args.output).expanduser().resolve()
    output_root.mkdir(parents=True, exist_ok=True)
    if not args.no_clean:
        clean_output(output_root)

    fetched_at = dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")
    articles = crawl(delay=args.delay)
    article_paths = assign_markdown_paths(articles)

    for idx, article in enumerate(sorted(articles, key=lambda item: item.discovered_order), start=1):
        write_article(
            article,
            output_root,
            article_paths,
            fetched_at,
            download_assets=not args.no_assets,
        )
        if idx % 25 == 0:
            print(f"wrote {idx} markdown files", flush=True)

    write_readme(output_root, articles, fetched_at)
    write_metadata(output_root, articles, fetched_at)
    print(f"done: wrote {len(articles)} articles to {output_root}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
