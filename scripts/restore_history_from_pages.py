"""Restore recent published digests from origin/gh-pages into data/summaries/.

In stateless GitHub Actions runs, ``data/summaries/`` starts empty while previous
daily posts live on the ``gh-pages`` branch under ``_posts/YYYY-MM-DD-summary-<lang>.md``.
Restoring them before ``horizon`` runs enables both:
  1. Cross-day URL deduplication (``collection.dedup_history_days``)
  2. Historical context lookup (``history_search`` BM25 tool)
"""

from __future__ import annotations

import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from src.processing.history import restore_pages_post_markdown

_POST_PATH_RE = re.compile(r"^(?:docs/)?_posts/(\d{4}-\d{2}-\d{2})-summary-([A-Za-z0-9_-]+)\.md$")


def _run_git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def restore_from_gh_pages(summaries_dir: Path, max_age_days: int = 90) -> int:
    remote_check = _run_git("ls-remote", "--heads", "origin", "refs/heads/gh-pages")
    if remote_check.returncode != 0 or not remote_check.stdout.strip():
        print("No remote gh-pages branch yet; skipping history restore.")
        return 0

    fetch = _run_git("fetch", "--depth=1", "origin", "gh-pages")
    if fetch.returncode != 0:
        print(f"Warning: failed to fetch gh-pages: {fetch.stderr.strip()}", file=sys.stderr)
        return 0

    tree = _run_git("ls-tree", "-r", "--name-only", "FETCH_HEAD", "--", "_posts")
    if tree.returncode != 0 or not tree.stdout.strip():
        return 0

    cutoff = datetime.now(timezone.utc).date() - timedelta(days=max_age_days)
    summaries_dir.mkdir(parents=True, exist_ok=True)
    restored_count = 0

    for rel_path in tree.stdout.splitlines():
        match = _POST_PATH_RE.match(rel_path.strip())
        if not match:
            continue
        digest_date_str, lang = match.group(1), match.group(2)
        try:
            if date.fromisoformat(digest_date_str) < cutoff:
                continue
        except ValueError:
            continue

        target = summaries_dir / f"horizon-{digest_date_str}-{lang}.md"
        if target.exists():
            continue

        blob = _run_git("show", f"FETCH_HEAD:{rel_path.strip()}")
        if blob.returncode != 0:
            continue

        target.write_text(
            restore_pages_post_markdown(blob.stdout, digest_date_str),
            encoding="utf-8",
        )
        restored_count += 1

    print(f"Restored {restored_count} historical digest(s) from gh-pages into {summaries_dir}.")
    return restored_count


if __name__ == "__main__":
    restore_from_gh_pages(Path("data/summaries"))
