"""Build the GitHub stats cards (light + dark SVGs) from the GitHub API.

Run by .github/workflows/cards.yml every day. Needs GITHUB_TOKEN in the env.
Usage: python scripts/build_cards.py <username>
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from html import escape

USER = sys.argv[1] if len(sys.argv) > 1 else "pugazhjs9"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    name
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

THEMES = {
    "light": {"bg": "#ffffff", "border": "#d0d7de", "title": "#0969da", "text": "#1f2328",
              "muted": "#59636e", "bar": "#0969da", "track": "#eaeef2"},
    "dark": {"bg": "#0d1117", "border": "#30363d", "title": "#58a6ff", "text": "#e6edf3",
             "muted": "#9198a1", "bar": "#3fb950", "track": "#21262d"},
}
FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def gql(cursor=None):
    body = json.dumps({"query": QUERY, "variables": {"login": USER, "cursor": cursor}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql", data=body,
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
                 "User-Agent": "profile-cards"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        sys.exit(f"GitHub API error: {data['errors']}")
    return data["data"]["user"]


def fetch():
    user = gql()
    repos = user["repositories"]["nodes"]
    page = user["repositories"]["pageInfo"]
    while page["hasNextPage"]:
        more = gql(page["endCursor"])["repositories"]
        repos += more["nodes"]
        page = more["pageInfo"]
    langs, colors = Counter(), {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] += e["size"]
            colors[e["node"]["name"]] = e["node"]["color"] or "#8b949e"
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    days = [d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]]
    longest = run = 0
    for c in days:
        run = run + 1 if c else 0
        longest = max(longest, run)
    first_day = cal["weeks"][0]["contributionDays"][0]["date"]
    return {
        "stats": [
            ("Contributions (last year)", cal["totalContributions"]),
            ("Commits (last year)", user["contributionsCollection"]["totalCommitContributions"]),
            ("Active days (last year)", sum(1 for c in days if c)),
            ("Longest streak (days)", longest),
            ("Public repositories", user["repositories"]["totalCount"]),
        ],
        "langs": langs.most_common(6),
        "colors": colors,
        "weeks": weeks,
        "first_day": first_day,
    }


def frame(t, w, h, title, inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>'
            f'<text x="24" y="36" fill="{t["title"]}" style="{FONT};font-size:17px;font-weight:600">{escape(title)}</text>'
            f'{inner}</svg>')


def overview(d, t):
    rows = "".join(
        f'<text x="24" y="{72 + i*28}" fill="{t["muted"]}" style="{FONT};font-size:14px">{escape(k)}</text>'
        f'<text x="396" y="{72 + i*28}" text-anchor="end" fill="{t["text"]}" style="{FONT};font-size:14px;font-weight:600">{v:,}</text>'
        for i, (k, v) in enumerate(d["stats"]))
    return frame(t, 420, 230, "GitHub at a glance", rows)


def languages(d, t):
    total = sum(s for _, s in d["langs"]) or 1
    parts, x = [], 24
    for name, size in d["langs"]:
        w = 372 * size / total
        parts.append(f'<rect x="{x:.1f}" y="56" width="{w:.1f}" height="10" fill="{d["colors"][name]}"/>')
        x += w
    bar = (f'<clipPath id="c"><rect x="24" y="56" width="372" height="10" rx="5"/></clipPath>'
           f'<g clip-path="url(#c)">{"".join(parts)}</g>')
    items = ""
    for i, (name, size) in enumerate(d["langs"]):
        cx, cy = 24 + (i % 2) * 190, 98 + (i // 2) * 30
        items += (f'<circle cx="{cx+5}" cy="{cy-5}" r="5" fill="{d["colors"][name]}"/>'
                  f'<text x="{cx+16}" y="{cy}" fill="{t["text"]}" style="{FONT};font-size:14px">{escape(name)} '
                  f'<tspan fill="{t["muted"]}">{100*size/total:.1f}%</tspan></text>')
    return frame(t, 420, 230, "Languages by code size", bar + items)


def activity(d, t):
    weeks, W, H = d["weeks"], 860, 210
    left, top, plot_w, plot_h = 44, 56, W - 68, H - 96
    peak = max(weeks) or 1
    step = plot_w / len(weeks)
    bars = ""
    for i, c in enumerate(weeks):
        h = plot_h * c / peak
        bars += (f'<rect x="{left + i*step + 1:.1f}" y="{top + plot_h - h:.1f}" width="{max(step-2, 1):.1f}" '
                 f'height="{max(h, 0.5):.1f}" rx="1.5" fill="{t["bar"]}"><title>{c}</title></rect>')
    axis = (f'<line x1="{left}" y1="{top+plot_h}" x2="{left+plot_w}" y2="{top+plot_h}" stroke="{t["track"]}"/>'
            f'<text x="{left-8}" y="{top+5}" text-anchor="end" fill="{t["muted"]}" style="{FONT};font-size:11px">{peak}</text>'
            f'<text x="{left-8}" y="{top+plot_h}" text-anchor="end" fill="{t["muted"]}" style="{FONT};font-size:11px">0</text>'
            f'<text x="{left}" y="{H-18}" fill="{t["muted"]}" style="{FONT};font-size:12px">12 months ago</text>'
            f'<text x="{left+plot_w}" y="{H-18}" text-anchor="end" fill="{t["muted"]}" style="{FONT};font-size:12px">this week</text>')
    return frame(t, W, H, "Contributions per week, last 12 months", axis + bars)


def main():
    d = fetch()
    os.makedirs(OUT, exist_ok=True)
    for mode, t in THEMES.items():
        for name, fn in (("overview", overview), ("languages", languages), ("activity", activity)):
            with open(os.path.join(OUT, f"{name}-{mode}.svg"), "w") as f:
                f.write(fn(d, t))
    print("built cards:", ", ".join(f"{k}={v}" for k, v in d["stats"]))


if __name__ == "__main__":
    main()
