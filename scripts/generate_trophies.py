#!/usr/bin/env python3
"""Generate a dark-mode GitHub achievements trophy strip from live public API data."""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from html import escape
from pathlib import Path

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER") or os.environ.get("USERNAME") or "og-adi"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_PATH = Path(os.environ.get("OUTPUT_PATH", "assets/trophies.svg"))


def gh_get(url: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-trophy-generator",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def rank_color(rank: str) -> tuple[str, str, str]:
    """Return (accent, badge_bg, glow_label_color) for a given rank."""
    return {
        "S": ("#F0B429", "#2D2410", "#F7C948"),
        "A": ("#58A6FF", "#12233A", "#79C0FF"),
        "B": ("#3FB950", "#122819", "#56D364"),
        "C": ("#8B949E", "#21262D", "#C9D1D9"),
    }.get(rank, ("#8B949E", "#21262D", "#C9D1D9"))


def compute_rank(value: int, s: int, a: int, b: int) -> tuple[str, float]:
    if value >= s:
        return "S", 1.0
    if value >= a:
        return "A", 0.72 + 0.25 * (value - a) / max(1, s - a)
    if value >= b:
        return "B", 0.42 + 0.28 * (value - b) / max(1, a - b)
    return "C", max(0.14, 0.40 * value / max(1, b))


def trophy_icon(accent: str) -> str:
    return (
        f'<g transform="translate(56, 28)">'
        f'<path d="M8 2h12v7a6 6 0 0 1-12 0V2z" fill="{accent}" fill-opacity="0.18" '
        f'stroke="{accent}" stroke-width="1.6" stroke-linejoin="round"/>'
        f'<path d="M8 4H4.5A2.5 2.5 0 0 0 7 9.5M20 4h3.5A2.5 2.5 0 0 1 21 9.5" '
        f'fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round"/>'
        f'<path d="M14 15v4M10 19h8" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round"/>'
        f'</g>'
    )


def render_svg(items: list[dict]) -> str:
    card_w, card_h, gap = 140, 118, 12
    total_w = len(items) * card_w + (len(items) - 1) * gap
    cards = []
    for i, item in enumerate(items):
        x = i * (card_w + gap)
        accent, badge_bg, rank_text = rank_color(item["rank"])
        bar_w = int(104 * item["progress"])
        title = escape(item["title"])
        value = escape(item["value"])
        sub = escape(item["sub"])
        rank = escape(item["rank"])
        cards.append(
            f"""
  <g transform="translate({x}, 0)">
    <rect x="0.75" y="0.75" width="{card_w - 1.5}" height="{card_h - 1.5}" rx="10" fill="#161B22" stroke="#30363D" stroke-width="1.2"/>
    <rect x="18" y="0.75" width="38" height="2.4" rx="1.2" fill="{accent}"/>
    <rect x="{card_w - 34}" y="10" width="24" height="16" rx="4" fill="{badge_bg}" stroke="{accent}" stroke-opacity="0.5" stroke-width="0.9"/>
    <text x="{card_w - 22}" y="21.5" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5" font-weight="700" fill="{rank_text}">{rank}</text>
    {trophy_icon(accent)}
    <text x="{card_w / 2}" y="68" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9" font-weight="600" letter-spacing="0.8" fill="#8B949E">{title}</text>
    <text x="{card_w / 2}" y="86" text-anchor="middle" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif" font-size="14" font-weight="700" fill="#F0F6FC">{value}</text>
    <rect x="18" y="96" width="104" height="4" rx="2" fill="#21262D"/>
    <rect x="18" y="96" width="{bar_w}" height="4" rx="2" fill="{accent}"/>
    <text x="{card_w / 2}" y="110" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="8.2" fill="#8B949E">{sub}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {card_h}" width="{total_w}" height="{card_h}" role="img" aria-label="GitHub Achievements Leaderboard for {escape(USERNAME)}">
  {"".join(cards)}
</svg>
"""


def main() -> int:
    user = gh_get(f"https://api.github.com/users/{USERNAME}")
    repos = []
    page = 1
    while True:
        chunk = gh_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner&page={page}")
        if not chunk:
            break
        repos.extend(chunk)
        if len(chunk) < 100:
            break
        page += 1

    created = datetime.fromisoformat(user["created_at"].replace("Z", "+00:00"))
    now = datetime.now(timezone.utc)
    years = max(0, (now - created).days // 365)
    join_year = created.year

    own_repos = [r for r in repos if not r.get("fork")]
    public_repos = len(own_repos)
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in own_repos)
    followers = int(user.get("followers", 0))
    languages = sorted({r["language"] for r in own_repos if r.get("language")})

    exp_rank, exp_prog = compute_rank(years, 8, 5, 2)
    repo_rank, repo_prog = compute_rank(public_repos, 30, 12, 5)
    star_rank, star_prog = compute_rank(total_stars, 50, 15, 3)
    foll_rank, foll_prog = compute_rank(followers, 50, 15, 5)
    fork_rank, fork_prog = compute_rank(total_forks, 25, 8, 1)
    lang_rank, lang_prog = compute_rank(len(languages), 8, 4, 2)

    items = [
        {"title": "EXPERIENCE", "value": f"{years}+ yrs", "sub": f"Joined {join_year}", "rank": exp_rank, "progress": exp_prog},
        {"title": "REPOSITORIES", "value": str(public_repos), "sub": "Original public", "rank": repo_rank, "progress": repo_prog},
        {"title": "STARS", "value": str(total_stars), "sub": "Total earned", "rank": star_rank, "progress": star_prog},
        {"title": "FOLLOWERS", "value": str(followers), "sub": "GitHub network", "rank": foll_rank, "progress": foll_prog},
        {"title": "FORKS", "value": str(total_forks), "sub": "Community forks", "rank": fork_rank, "progress": fork_prog},
        {"title": "LANGUAGES", "value": str(len(languages)), "sub": "Primary stacks", "rank": lang_rank, "progress": lang_prog},
    ]

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(render_svg(items), encoding="utf-8")
    print(f"Wrote {OUT_PATH} for {USERNAME}: repos={public_repos}, stars={total_stars}, forks={total_forks}, followers={followers}, langs={len(languages)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
