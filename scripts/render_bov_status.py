#!/usr/bin/env python3
"""Render a compact bov/tmux-style live status bar SVG from GitHub activity."""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

GITHUB_USER = os.environ.get("GITHUB_REPOSITORY_OWNER", "GigaOaxl")
API_TIMEOUT_SECONDS = 15
WINDOW_DAYS = 7
FONT_MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

THEMES = {
    "dark": dict(
        bg="#0c1322",
        border="#1e293b",
        left_bg="#38bdf8",
        left_fg="#0b1020",
        tab_active="#e2e8f0",
        tab_muted="#64748b",
        accent="#38bdf8",
        green="#34d399",
        amber="#fbbf24",
        text="#cbd5e1",
        sep="#334155",
    ),
    "light": dict(
        bg="#f1f5fb",
        border="#cbd5e1",
        left_bg="#0284c7",
        left_fg="#ffffff",
        tab_active="#0f172a",
        tab_muted="#64748b",
        accent="#0284c7",
        green="#059669",
        amber="#d97706",
        text="#334155",
        sep="#cbd5e1",
    ),
}


def fetch_github_stats(username: str, token: str | None) -> tuple[str, int, int]:
    """Return (latest_repo_name, commits_last_7_days, current_streak_days)."""
    latest_repo = "better-overview"
    commits_7d = 0
    streak_days = 0
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "giga-profile-bov-bar"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        req = urllib.request.Request(
            f"https://api.github.com/users/{username}/repos?sort=pushed&per_page=5&type=owner",
            headers=headers,
        )
        with urllib.request.urlopen(req, timeout=API_TIMEOUT_SECONDS) as resp:
            repos = json.loads(resp.read().decode())
        for repo in repos:
            if not repo.get("fork") and repo.get("name") != username:
                latest_repo = str(repo["name"])
                break
    except (OSError, ValueError, urllib.error.URLError):
        pass

    if token:
        now = datetime.now(timezone.utc)
        week_ago = now - timedelta(days=WINDOW_DAYS)
        year_ago = now - timedelta(days=365)
        query = """
        query($login: String!, $fromWeek: DateTime!, $fromYear: DateTime!, $to: DateTime!) {
          user(login: $login) {
            week: contributionsCollection(from: $fromWeek, to: $to) {
              contributionCalendar { totalContributions }
            }
            year: contributionsCollection(from: $fromYear, to: $to) {
              contributionCalendar {
                weeks { contributionDays { date contributionCount } }
              }
            }
          }
        }
        """
        payload = json.dumps({
            "query": query,
            "variables": {
                "login": username,
                "fromWeek": week_ago.isoformat(),
                "fromYear": year_ago.isoformat(),
                "to": now.isoformat(),
            },
        }).encode()
        try:
            gql_req = urllib.request.Request(
                "https://api.github.com/graphql",
                data=payload,
                headers={**headers, "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(gql_req, timeout=API_TIMEOUT_SECONDS) as resp:
                data = json.loads(resp.read().decode()).get("data", {}).get("user", {})
            commits_7d = int(data.get("week", {}).get("contributionCalendar", {}).get("totalContributions", 0))
            all_days = [
                day
                for week in data.get("year", {}).get("contributionCalendar", {}).get("weeks", [])
                for day in week.get("contributionDays", [])
            ]
            # Count consecutive active days ending today (or yesterday if today has no commit yet).
            today_str = now.strftime("%Y-%m-%d")
            ordered = list(reversed(all_days))
            if ordered and ordered[0].get("date") == today_str and ordered[0].get("contributionCount", 0) == 0:
                ordered = ordered[1:]
            for day in ordered:
                if day.get("contributionCount", 0) > 0:
                    streak_days += 1
                else:
                    break
        except (OSError, ValueError, urllib.error.URLError, KeyError, TypeError):
            pass

    return latest_repo, commits_7d, streak_days


def render_svg(mode: str, latest_repo: str, commits_7d: int, streak_days: int, updated_utc: str) -> str:
    t = THEMES[mode]
    repo_label = escape(latest_repo[:22])
    activity_text = f"{commits_7d} contribs / 7d" if commits_7d > 0 else "active on github"
    streak_text = f"streak {streak_days}d" if streak_days > 0 else "3/4 RAM ok"
    right_info = f"{activity_text}  |  {streak_text}  |  {updated_utc}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 38" width="880" height="38" role="img" aria-label="bov live status bar: {repo_label}, {escape(activity_text)}">
<style>
  .pulse {{ animation: bp 2.6s ease-in-out infinite; }}
  @keyframes bp {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
  @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none !important; }} }}
</style>
<rect x="1" y="1" width="878" height="36" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
<rect x="6" y="6" width="84" height="26" rx="5" fill="{t['left_bg']}"/>
<text x="48" y="22.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['left_fg']}">[bov]</text>

<circle cx="106" cy="19" r="3.5" fill="{t['green']}" class="pulse"/>
<text x="117" y="22.5" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t['tab_active']}">1:{repo_label}*</text>
<text x="295" y="22.5" font-family="{FONT_MONO}" font-size="11.5" fill="{t['tab_muted']}">2:homeserver</text>

<text x="864" y="22.5" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{t['text']}">{escape(right_info)}</text>
</svg>
'''


def main() -> None:
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets"
    output_dir.mkdir(parents=True, exist_ok=True)
    token = os.environ.get("GITHUB_TOKEN")
    latest_repo, commits_7d, streak_days = fetch_github_stats(GITHUB_USER, token)
    updated_utc = datetime.now(timezone.utc).strftime("%H:%M UTC")

    for mode in ("dark", "light"):
        (output_dir / f"bov-status-{mode}.svg").write_text(
            render_svg(mode, latest_repo, commits_7d, streak_days, updated_utc),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
