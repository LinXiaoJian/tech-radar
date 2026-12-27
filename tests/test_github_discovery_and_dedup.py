import asyncio
from datetime import date, datetime, timezone

import httpx

from src.ai.summarizer import DailySummarizer
from src.models import (
    ClassificationResult,
    ContentAnalysis,
    ContentArtifact,
    ContentBlock,
    ContentItem,
    GitHubSourceConfig,
    ProcessingResult,
    SourceType,
)
from src.processing.history import (
    HistorySearchTool,
    filter_previously_published_items,
    restore_pages_post_markdown,
)
from src.scrapers.github import GitHubScraper
from src.services.pages import save_pages_post


NOISY_README = """<!-- header comment -->
<div align="center">
  <img src="https://img.shields.io/badge/build-passing-brightgreen" alt="build" />
  <picture><source srcset="a.png"/><img src="b.png"/></picture>
</div>

[![Stars](https://img.shields.io/github/stars/acme/fast-cli)](https://github.com/acme/fast-cli)
[![License](https://codecov.io/gh/acme/fast-cli/branch/main/graph/badge.svg)](LICENSE)

# fast-cli

A zero-config terminal profiler for Python and Rust microservices.

## Key Features
- Live flamegraphs over SSH without root privileges
- Automatic Tokio & asyncio task stall detection
"""


def test_github_search_builds_recent_query_and_cleans_readme():
    captured_requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured_requests.append(request)
        if request.url.path == "/search/repositories":
            return httpx.Response(
                200,
                json={
                    "total_count": 1,
                    "items": [
                        {
                            "id": 987654,
                            "full_name": "acme/fast-cli",
                            "html_url": "https://github.com/acme/fast-cli",
                            "description": "Zero-config terminal profiler.",
                            "stargazers_count": 420,
                            "language": "Rust",
                            "topics": ["cli", "profiler", "devtools"],
                            "created_at": "2026-12-23T08:30:00Z",
                            "pushed_at": "2026-12-26T18:00:00Z",
                            "owner": {"login": "acme"},
                        }
                    ],
                },
            )
        if request.url.path == "/repos/acme/fast-cli/readme":
            return httpx.Response(200, text=NOISY_README)
        return httpx.Response(404)

    source = GitHubSourceConfig(
        type="search",
        created_within_days=7,
        min_stars=120,
        max_items=5,
        fetch_readme=True,
        readme_max_chars=400,
        category="github-new",
        profile="tech-news",
    )

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            scraper = GitHubScraper([source], client)
            return await scraper.fetch(datetime(2026, 12, 26, tzinfo=timezone.utc))

    result = asyncio.run(run())
    assert result.status == "success"
    assert len(result.items) == 1

    search_req = captured_requests[0]
    q = search_req.url.params["q"]
    assert "archived:false" in q
    assert "fork:false" in q
    assert "stars:>=120" in q
    assert "created:>=" in q
    assert search_req.url.params["sort"] == "stars"
    assert search_req.url.params["per_page"] == "5"

    item = result.items[0]
    assert item.title == "acme/fast-cli"
    assert str(item.url) == "https://github.com/acme/fast-cli"
    assert item.metadata["stars_total"] == 420
    assert item.metadata["language"] == "Rust"
    assert item.metadata["category"] == "github-new"
    assert "shields.io" not in (item.content or "")
    assert "codecov.io" not in (item.content or "")
    assert "Live flamegraphs over SSH" in (item.content or "")


def test_trending_fetches_readme_when_enabled_and_tolerates_404():
    html = """
    <html><body>
    <article class="Box-row">
      <h2><a href="/org/with-readme">org / with-readme</a></h2>
      <p>Tool with README.</p>
      <div><span itemprop="programmingLanguage">Python</span>
      <a href="/org/with-readme/stargazers">500</a>
      <span class="d-inline-block float-sm-right">120 stars today</span></div>
    </article>
    <article class="Box-row">
      <h2><a href="/org/no-readme">org / no-readme</a></h2>
      <p>Tool without README.</p>
      <div><span itemprop="programmingLanguage">Go</span>
      <a href="/org/no-readme/stargazers">300</a>
      <span class="d-inline-block float-sm-right">80 stars today</span></div>
    </article>
    </body></html>
    """

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.host == "github.com":
            return httpx.Response(200, text=html)
        if request.url.path == "/repos/org/with-readme/readme":
            return httpx.Response(200, text="# With Readme\nSolves local container builds.")
        return httpx.Response(404)

    source = GitHubSourceConfig(type="trending", fetch_readme=True, readme_max_chars=500)

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            scraper = GitHubScraper([source], client)
            return await scraper.fetch(datetime(2026, 12, 26, tzinfo=timezone.utc))

    result = asyncio.run(run())
    assert result.status == "success"
    assert len(result.items) == 2
    by_title = {item.title: item for item in result.items}
    assert "Solves local container builds." in (by_title["org/with-readme"].content or "")
    assert "Tool without README." in (by_title["org/no-readme"].content or "")


def _make_item(slug: str, url: str) -> ContentItem:
    return ContentItem(
        id=f"github:trending:{slug}",
        source_type=SourceType.GITHUB,
        title=slug,
        url=url,
        published_at=datetime(2026, 12, 27, tzinfo=timezone.utc),
    )


def test_cross_day_history_dedup_skips_recent_urls_but_keeps_same_day_and_new_releases(tmp_path):
    (tmp_path / "horizon-2026-12-20-zh.md").write_text(
        "# Horizon 每日简报 - 2026-12-20\n\n"
        "### [org/repeat-repo](https://github.com/org/repeat-repo) ⭐️ 8.5/10\n\n"
        "上周已推过的热门工具。\n\n---\n",
        encoding="utf-8",
    )
    (tmp_path / "horizon-2026-11-01-zh.md").write_text(
        "# Horizon 每日简报 - 2026-11-01\n\n"
        "### [org/old-repo](https://github.com/org/old-repo) ⭐️ 8.0/10\n\n"
        "两个月前推过的项目。\n\n---\n",
        encoding="utf-8",
    )
    (tmp_path / "horizon-2026-12-27-zh.md").write_text(
        "# Horizon 每日简报 - 2026-12-27\n\n"
        "### [org/today-rerun](https://github.com/org/today-rerun) ⭐️ 8.2/10\n\n"
        "当天手动重跑不应把自己过滤为空。\n\n---\n",
        encoding="utf-8",
    )

    candidates = [
        _make_item("org/repeat-repo", "https://github.com/org/repeat-repo?utm_source=hn"),
        _make_item("org/repeat-repo-v2", "https://github.com/org/repeat-repo/releases/tag/v2.0.0"),
        _make_item("org/old-repo", "https://github.com/org/old-repo"),
        _make_item("org/today-rerun", "https://github.com/org/today-rerun"),
        _make_item("org/brand-new", "https://github.com/org/brand-new"),
    ]

    kept = filter_previously_published_items(
        candidates, tmp_path, days=14, today=date(2026, 12, 27)
    )

    assert [item.title for item in kept] == [
        "org/repeat-repo-v2",
        "org/old-repo",
        "org/today-rerun",
        "org/brand-new",
    ]


def test_restore_pages_post_roundtrips_for_history_dedup_and_search(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    item = ContentItem(
        id="github:search:1",
        source_type=SourceType.GITHUB,
        title="acme/agent-box",
        url="https://github.com/acme/agent-box",
        published_at=datetime(2026, 12, 25, tzinfo=timezone.utc),
        processing=ProcessingResult(
            classification=ClassificationResult(profile="tech-news", method="source_override"),
            analysis=ContentAnalysis(score=8.5, reason="Useful", summary="Sandboxed CLI.", tags=["CLI"]),
            artifacts={
                "zh": ContentArtifact(
                    language="zh",
                    title="acme/agent-box：轻量沙箱运行器",
                    blocks=[
                        ContentBlock(
                            id="summary",
                            title="摘要",
                            content="提供零配置的容器级本地 AI Agent 沙箱隔离。",
                            primary=True,
                        )
                    ],
                )
            },
        ),
    )
    digest_md = asyncio.run(DailySummarizer().generate_summary([item], "2026-12-25", 10, language="zh"))
    pages_post = save_pages_post(digest_md, "2026-12-25", "zh")

    summaries_dir = tmp_path / "summaries"
    summaries_dir.mkdir()
    restored = restore_pages_post_markdown(pages_post.read_text(encoding="utf-8"), "2026-12-25")
    (summaries_dir / "horizon-2026-12-25-zh.md").write_text(restored, encoding="utf-8")

    # 1) Cross-day dedup recognizes the restored GitHub URL
    kept = filter_previously_published_items(
        [_make_item("acme/agent-box", "https://github.com/acme/agent-box")],
        summaries_dir,
        days=14,
        today=date(2026, 12, 27),
    )
    assert kept == []

    # 2) HistorySearchTool BM25 search also indexes the restored summary
    tool = HistorySearchTool(summaries_dir)
    hits = asyncio.run(tool.execute({"query": "沙箱隔离"}, before=date(2026, 12, 27)))
    assert len(hits) == 1
    assert hits[0]["url"] == "https://github.com/acme/agent-box"
