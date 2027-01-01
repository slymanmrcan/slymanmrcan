"""Draw the profile cards from GitHub's contribution calendar and public, non-fork repos."""

from datetime import date, datetime, timedelta, timezone
from itertools import groupby
import json
from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree

QUERY = """
query($endCursor: String) {
  user(login: "slymanmrcan") {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
    repositories(first: 100, after: $endCursor, ownerAffiliations: [OWNER],
                 privacy: PUBLIC, isFork: false) {
      nodes { stargazerCount }
      pageInfo { hasNextPage endCursor }
    }
  }
}
"""


def public_stats():
    result = subprocess.check_output([
        "gh", "api", "graphql", "--paginate", "--slurp", "-f", "query=" + QUERY
    ])
    users = [page["data"]["user"] for page in json.loads(result)]
    repos = [repo for user in users for repo in user["repositories"]["nodes"]]
    calendar = users[0]["contributionsCollection"]["contributionCalendar"]
    counts = {date.fromisoformat(day["date"]): day["contributionCount"]
              for week in calendar["weeks"] for day in week["contributionDays"]}
    # Use 52 complete seven-day periods. Missing dates must fail the run, not become zeros.
    today = datetime.now(timezone.utc).date()
    days = [counts[today - timedelta(days=i)] for i in range(364, 0, -1)]
    return today, days, len(repos), sum(repo["stargazerCount"] for repo in repos)


def render(today, days, repos, stars, compact):
    weeks = [sum(days[i:i + 7]) for i in range(0, 364, 7)]
    streak = max((len(list(run)) for active, run in groupby(days, bool) if active), default=0)
    period = f"{today - timedelta(days=364):%d %b %Y} – {today - timedelta(days=1):%d %b %Y}"
    width, height = (640, 520) if compact else (1200, 390)
    left = 32 if compact else 46
    base = height - 56
    step = (width - 2 * left) / 52
    peak = max(weeks)
    metrics = [
        ("Contributions", sum(days), "#62f5ff", "M1 13h6l4-10 6 19 4-9h6"),
        ("Best streak (days)", streak, "#b09aff", "M16 1 4 15h9l-2 10 13-15h-9z"),
        ("Original repos", repos, "#ff7ac8", "M5 21V5q0-3 3-3h14v18H8a3 3 0 0 0 0 6h14M10 7h7"),
        ("Stars earned", stars, "#ffbc73", "m14 1 4 8 9 1-7 7 2 9-8-5-8 5 2-9-7-7 9-1z"),
    ]
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="Arial,Helvetica,sans-serif" fill="#f4f8ff">
  <title>GitHub activity · {period}</title>
  <desc>{sum(days):,} contributions, longest streak of {streak} day{"s" if streak != 1 else ""}. {repos} public non-fork repositories with {stars} stars. Contributions per week, oldest first: {', '.join(map(str, weeks))}.</desc>
  <defs>
    <linearGradient id="sky"><stop stop-color="#0d142e"/><stop offset="1" stop-color="#15112a"/></linearGradient>
    <linearGradient id="bar" x2="0" y2="1"><stop stop-color="#51f7ff"/><stop offset=".48" stop-color="#578bfc"/><stop offset="1" stop-color="#845bff" stop-opacity=".36"/></linearGradient>
    <linearGradient id="peak" x2="0" y2="1"><stop stop-color="#ffca81"/><stop offset=".35" stop-color="#ff609e"/><stop offset="1" stop-color="#bf54f3" stop-opacity=".5"/></linearGradient>
    <pattern id="lines" width="1" height="6" patternUnits="userSpaceOnUse"><path d="M0 0h1" stroke="#0c1229" stroke-opacity=".56" stroke-width="2"/></pattern>
  </defs>
  <style>
    @media (prefers-reduced-motion: no-preference) {{
      .pulse {{ animation: light 3s ease-in-out infinite alternate }}
      @keyframes light {{ to {{ opacity:.45 }} }}
    }}
  </style>
  <rect width="100%" height="100%" rx="22" fill="url(#sky)"/>"""]
    columns = 2 if compact else 4
    cell = (width - 2 * left + 16) / columns
    for index, (label, value, color, icon) in enumerate(metrics):
        x, y = left + index % columns * cell, 34 + index // columns * 124
        parts.append(f"""  <g transform="translate({x} {y})">
    <path d="{icon}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="38" y="22" fill="#cbd6ee" font-size="25">{label}</text>
    <text y="87" fill="{color}" font-size="58" font-weight="700" letter-spacing="-2">{value:,}</text>
  </g>""")

    caption = base - 148
    parts.append(f"""  <path d="M{left} {caption - 45}H{width - left}" stroke="#434164"/>
  <text x="{left}" y="{caption}" font-size="23" font-weight="700">Weekly contributions</text>
  <text x="{width-left}" y="{caption}" text-anchor="end" font-size="22" fill="#ffb49a">Peak · {peak:,}</text>""")
    for offset in (0, 55, 110):
        parts.append(f'  <path d="M{left} {base-offset}H{width-left}" stroke="#343858"/>')
    for i, count in enumerate(weeks):
        if count:
            x = left + i * step
            h = max(4, round(110 * count / peak))
            fill = "peak" if count == peak else "bar"
            parts.append(f'  <rect x="{x:.2f}" y="{base-h}" width="{step*.73:.2f}" height="{h}" rx="2" fill="url(#{fill})"/>')
    parts.append(f"""  <rect x="{left}" y="{base-110}" width="{width-2*left}" height="110" fill="url(#lines)"/>
  <circle class="pulse" cx="{left+5}" cy="{base+27}" r="5" fill="#62f5ff"/>
  <text x="{left+21}" y="{base+35}" fill="#cbd6ee" font-size="21">{period}</text>
  <text x="{width-left}" y="{base+35}" fill="#cbd6ee" font-size="21" text-anchor="end">{sum(map(bool, days))} active days</text>
</svg>""")
    svg = "\n".join(parts) + "\n"
    ElementTree.fromstring(svg)
    return svg


if __name__ == "__main__":
    output = Path(sys.argv[1])
    stats = public_stats()
    for name, compact in [("activity.svg", False), ("activity-compact.svg", True)]:
        (output / name).write_text(render(*stats, compact), encoding="utf-8")
