#!/usr/bin/env python3
"""Generate monochrome GitHub stats SVGs from the GitHub GraphQL API.

Writes assets/stats-card.svg, assets/streak-card.svg and
assets/contribution-graph.svg. Needs GITHUB_TOKEN and LOGIN in the
environment. `--demo OUTDIR` renders fake data for a visual check.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

FONT = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
BORDER = "#30363d"
LEVELS = ["#161616", "#3a3a3a", "#6e6e6e", "#a8a8a8", "#ffffff"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100) {
      totalCount
      nodes { stargazerCount }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "irahax-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise SystemExit(f"GraphQL error: {payload.get('errors') or 'user not found'}")
    user = payload["data"]["user"]
    cc = user["contributionsCollection"]
    days = [
        (dt.date.fromisoformat(d["date"]), d["contributionCount"])
        for w in cc["contributionCalendar"]["weeks"]
        for d in w["contributionDays"]
    ]
    return {
        "login": login,
        "followers": user["followers"]["totalCount"],
        "repos": user["repositories"]["totalCount"],
        "stars": sum(n["stargazerCount"] for n in user["repositories"]["nodes"]),
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "total": cc["contributionCalendar"]["totalContributions"],
        "days": days,
    }


def streaks(days):
    today = dt.date.today()
    longest = run = 0
    longest_end = None
    for date, count in days:
        run = run + 1 if count > 0 else 0
        if run > longest:
            longest, longest_end = run, date
    counts = {d: c for d, c in days}
    cur_end = today if counts.get(today, 0) > 0 else today - dt.timedelta(days=1)
    current, d = 0, cur_end
    while counts.get(d, 0) > 0:
        current += 1
        d -= dt.timedelta(days=1)
    return current, longest, longest_end


def card(width, height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none">'
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" '
        f'fill="#000000" stroke="{BORDER}"/>{body}</svg>\n'
    )


def text(x, y, s, size=14, fill="#ffffff", weight=400, anchor="start", family=FONT, spacing=0):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
        f'letter-spacing="{spacing}">{s}</text>'
    )


def stats_card(d):
    rows = [
        ("Total stars", d["stars"]),
        ("Commits (last year)", d["commits"]),
        ("Pull requests", d["prs"]),
        ("Issues", d["issues"]),
        ("Repositories", d["repos"]),
        ("Followers", d["followers"]),
    ]
    body = text(25, 36, f'{d["login"]} · GitHub stats', 18, weight=700)
    for i, (label, value) in enumerate(rows):
        y = 68 + i * 21
        body += text(25, y, label, 14, "#aaaaaa")
        body += text(470, y, f"{value:,}", 14, weight=700, anchor="end")
    return card(495, 195, body)


def streak_card(d):
    current, longest, longest_end = streaks(d["days"])
    cols = [
        (82, f'{d["total"]:,}', "Contributions", "last year"),
        (247, str(current), "Current streak", "days"),
        (412, str(longest), "Longest streak", "days"),
    ]
    body = ""
    for x, big, label, sub in cols:
        body += text(x, 98, big, 34, weight=700, anchor="middle")
        body += text(x, 126, label, 13, "#ffffff", anchor="middle")
        body += text(x, 146, sub, 12, "#8b949e", anchor="middle")
    body += f'<path d="M165 62 V160 M330 62 V160" stroke="{BORDER}"/>'
    body += text(25, 36, "Streak", 18, weight=700)
    return card(495, 195, body)


def contribution_graph(d):
    days = d["days"]
    pitch, size = 14, 11
    left, top = 46, 52
    # GitHub weeks start on Sunday; weekday(): Mon=0..Sun=6
    weeks, cur = [], []
    for date, count in days:
        if cur and date.weekday() == 6:
            weeks.append(cur)
            cur = []
        cur.append((date, count))
    if cur:
        weeks.append(cur)

    peak = max((c for _, c in days), default=0) or 1

    def level(c):
        if c <= 0:
            return 0
        return min(4, 1 + int(3 * (c - 1) / max(peak - 1, 1)) if peak > 1 else 4)

    width = left + len(weeks) * pitch + 22
    height = top + 7 * pitch + 44
    body = text(25, 32, f'{d["total"]:,} contributions in the last year', 16, weight=700)
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        body += text(14, top + row * pitch + 9, label, 10, "#8b949e", family=MONO)
    last_month = None
    for wi, week in enumerate(weeks):
        x = left + wi * pitch
        month = week[0][0].month
        if month != last_month and week[0][0].day <= 7:
            body += text(x, top - 8, week[0][0].strftime("%b"), 10, "#8b949e", family=MONO)
        last_month = month
        for date, count in week:
            row = (date.weekday() + 1) % 7
            y = top + row * pitch
            body += (
                f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2" '
                f'fill="{LEVELS[level(count)]}"><title>{date}: {count}</title></rect>'
            )
    ly = height - 22
    lx = width - 22 - 5 * pitch - 70
    body += text(lx, ly + 9, "Less", 10, "#8b949e", family=MONO, anchor="end")
    for i, color in enumerate(LEVELS):
        body += f'<rect x="{lx + 8 + i * pitch}" y="{ly}" width="{size}" height="{size}" rx="2" fill="{color}"/>'
    body += text(lx + 8 + 5 * pitch + 4, ly + 9, "More", 10, "#8b949e", family=MONO)
    return card(width, height, body)


def write_all(d, outdir):
    os.makedirs(outdir, exist_ok=True)
    for name, svg in (
        ("stats-card.svg", stats_card(d)),
        ("streak-card.svg", streak_card(d)),
        ("contribution-graph.svg", contribution_graph(d)),
    ):
        with open(os.path.join(outdir, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", os.path.join(outdir, name))


def demo_data():
    import random

    random.seed(7)
    today = dt.date.today()
    start = today - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)
    days, day = [], start
    while day <= today:
        days.append((day, random.choice([0, 0, 0, 1, 2, 3, 5, 9])))
        day += dt.timedelta(days=1)
    return {
        "login": "demo", "followers": 12, "repos": 9, "stars": 34, "commits": 410,
        "prs": 18, "issues": 6, "total": sum(c for _, c in days), "days": days,
    }


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--demo":
        write_all(demo_data(), sys.argv[2])
    else:
        write_all(
            fetch(os.environ["LOGIN"], os.environ["GITHUB_TOKEN"]),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"),
        )
