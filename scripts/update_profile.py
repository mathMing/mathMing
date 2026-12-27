#!/usr/bin/env python3
"""Self-hosted GitHub profile updater for mathMing/mathMing.

Updates:
1. Dynamic readouts in assets/neural-pulse-lattice.svg:
   - Version stamp (v.YYYY.MM · ONLINE)
   - public repos (non-fork public repository count)
   - contrib/yr (past-year total contributions from contributionCalendar)
2. Bounded recent-activity table in README.md and README_zh.md:
   <!-- AUTO:RECENT_REPOS:START --> ... <!-- AUTO:RECENT_REPOS:END -->

Privacy invariant:
- Repository list queries are strictly locked to `privacy: PUBLIC, isFork: false`,
  so private repositories are never written to public files even if METRICS_TOKEN
  grants private scope.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SHANGHAI_TZ = dt.timezone(dt.timedelta(hours=8))

USER = os.environ.get("PROFILE_USER", "mathMing")
PROFILE_REPO = f"{USER}/{USER}".lower()
ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "neural-pulse-lattice.svg"
README_EN = ROOT / "README.md"
README_ZH = ROOT / "README_zh.md"

START_MARKER = "<!-- AUTO:RECENT_REPOS:START -->"
END_MARKER = "<!-- AUTO:RECENT_REPOS:END -->"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    publicCount: repositories(privacy: PUBLIC, isFork: false) {
      totalCount
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
      }
    }
    recentRepos: repositories(
      first: 20
      privacy: PUBLIC
      isFork: false
      orderBy: {field: PUSHED_AT, direction: DESC}
    ) {
      nodes {
        name
        nameWithOwner
        url
        description
        isArchived
        isPrivate
        isEmpty
        stargazerCount
        pushedAt
        homepageUrl
        primaryLanguage {
          name
        }
        latestRelease {
          tagName
        }
        refs(refPrefix: "refs/tags/", first: 1, orderBy: {field: TAG_COMMIT_DATE, direction: DESC}) {
          nodes {
            name
          }
        }
      }
    }
  }
}
"""


def fetch_github_data(token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USER}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{USER}-profile-updater",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}: {body[:400]}") from exc
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def format_int(value: int) -> str:
    return f"{int(value):,}"


def escape_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def truncate(text: str, limit: int = 108) -> str:
    cleaned = re.sub(r"\s+", " ", (text or "").strip())
    if len(cleaned) <= limit:
        return cleaned
    cut = cleaned[: limit - 1]
    if " " in cut[limit // 2 :]:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(" ,;·(") + "…"


def build_recent_table(nodes: list[dict], lang: str, max_items: int = 6) -> str:
    selected: list[dict] = []
    for node in nodes:
        if node.get("isPrivate") or node.get("isArchived") or node.get("isEmpty"):
            continue
        if (node.get("nameWithOwner") or "").lower() == PROFILE_REPO:
            continue
        desc = (node.get("description") or "").strip()
        # Prioritize substantive public projects with descriptions (fallback later only if short)
        if not desc:
            continue
        selected.append(node)
        if len(selected) >= max_items:
            break

    now_str = dt.datetime.now(SHANGHAI_TZ).strftime("%Y-%m-%d")
    if lang == "zh":
        lines = [
            "| 仓库 | 语言 | Star / 版本 | 最近更新 | 简介 |",
            "| :--- | :--- | :---: | :---: | :--- |",
        ]
    else:
        lines = [
            "| Repository | Language | Stars / Tag | Updated | Summary |",
            "| :--- | :--- | :---: | :---: | :--- |",
        ]

    for r in selected:
        name = escape_cell(r["name"])
        url = r["url"]
        hp = (r.get("homepageUrl") or "").strip()
        repo_cell = f"**[{name}]({url})**"
        if hp.startswith("https://"):
            demo_label = "Demo" if lang == "en" else "在线"
            repo_cell += f" · [{demo_label}]({hp})"

        pl = (r.get("primaryLanguage") or {}).get("name") or "—"
        lang_cell = f"`{escape_cell(pl)}`" if pl != "—" else "—"

        stars = int(r.get("stargazerCount") or 0)
        tag = None
        if r.get("latestRelease") and r["latestRelease"].get("tagName"):
            tag = r["latestRelease"]["tagName"]
        elif r.get("refs") and r["refs"].get("nodes"):
            tag = r["refs"]["nodes"][0]["name"]
        badge_parts = [f"★ {stars}"]
        if tag:
            badge_parts.append(f"`{escape_cell(tag)}`")
        meta_cell = " · ".join(badge_parts)

        pushed = (r.get("pushedAt") or "")[:10] or "—"
        summary = escape_cell(truncate(r.get("description") or "", 108))
        lines.append(f"| {repo_cell} | {lang_cell} | {meta_cell} | `{pushed}` | {summary} |")

    if lang == "zh":
        lines.append("")
        lines.append(f"<sub>自动同步于 `{now_str}`（Asia/Shanghai）· 仅统计公开非 fork 原创仓库</sub>")
    else:
        lines.append("")
        lines.append(f"<sub>Auto-synced on `{now_str}` (Asia/Shanghai) · public non-fork repositories only</sub>")

    return "\n".join(lines)


def update_svg(public_repos: int, total_contribs: int) -> bool:
    orig = SVG_PATH.read_text(encoding="utf-8")
    updated = orig

    stamp = dt.datetime.now(SHANGHAI_TZ).strftime("v.%Y.%m · ONLINE")
    updated, n_stamp = re.subn(
        r"v\.\d{4}\.\d{2} · ONLINE",
        stamp,
        updated,
        count=1,
    )
    if n_stamp != 1:
        raise RuntimeError("Could not find version stamp slot in neural-pulse-lattice.svg")

    updated, n_repos = re.subn(
        r'(<text[^>]*data-slot="stat_four_value"[^>]*>)[^<]*(</text>)',
        rf"\g<1>{format_int(public_repos)}\g<2>",
        updated,
        count=1,
    )
    if n_repos != 1:
        raise RuntimeError("Could not find stat_four_value slot in neural-pulse-lattice.svg")

    updated, n_contrib = re.subn(
        r'(<text[^>]*data-slot="stat_five_value"[^>]*>)[^<]*(</text>)',
        rf"\g<1>{format_int(total_contribs)}\g<2>",
        updated,
        count=1,
    )
    if n_contrib != 1:
        raise RuntimeError("Could not find stat_five_value slot in neural-pulse-lattice.svg")

    # Validate XML before writing
    ET.fromstring(updated)

    if updated != orig:
        SVG_PATH.write_text(updated, encoding="utf-8", newline="\n")
        return True
    return False


def replace_marker_block(path: Path, body: str) -> bool:
    orig = path.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        flags=re.DOTALL,
    )
    replacement = f"{START_MARKER}\n{body}\n{END_MARKER}"
    updated, count = pattern.subn(lambda _: replacement, orig, count=1)
    if count != 1:
        raise RuntimeError(f"Markers not found in {path.name}")
    if updated != orig:
        path.write_text(updated, encoding="utf-8", newline="\n")
        return True
    return False


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("ERROR: GITHUB_TOKEN is required", file=sys.stderr)
        return 1

    user_data = fetch_github_data(token)
    public_repos = int(user_data["publicCount"]["totalCount"])
    total_contribs = int(user_data["contributionsCollection"]["contributionCalendar"]["totalContributions"])
    recent_nodes = user_data["recentRepos"]["nodes"] or []

    svg_changed = update_svg(public_repos, total_contribs)
    en_changed = replace_marker_block(README_EN, build_recent_table(recent_nodes, lang="en"))
    zh_changed = replace_marker_block(README_ZH, build_recent_table(recent_nodes, lang="zh"))

    print(
        f"Stats: public_repos={public_repos}, contrib_yr={total_contribs} | "
        f"changed: svg={svg_changed}, readme_en={en_changed}, readme_zh={zh_changed}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
