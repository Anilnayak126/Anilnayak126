"""Render the public GitHub calendar without credentials or third-party packages."""
import json
from html import escape
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import os


COLORS = ["#243859", "#4266da", "#328efa", "#26cde6", "#8bfff0"]


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "td" and "data-date" in fields:
            level = int(fields["data-level"])
            if level not in range(5):
                raise ValueError("Unknown GitHub contribution level")
            self.days[date.fromisoformat(fields["data-date"])] = level


def render(days):
    end = max(days)
    start = end - timedelta(days=25 * 7 + (end.weekday() + 1) % 7)
    dates = [start + timedelta(days=i) for i in range((end - start).days + 1)]
    active = sum(days[d] > 0 for d in dates)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 width="960" height="320" viewBox="0 0 960 320" font-family="Arial, sans-serif" fill="#ecfaff">
<title>{active} active days from {start} through {end}</title>
<rect width="960" height="320" rx="22" fill="#081329"/>
<text x="40" y="48" font-size="26" font-weight="bold">{active} active days</text>
<text x="920" y="47" text-anchor="end" font-size="20" fill="#a3cafa">{start:%d %b %Y} — {end:%d %b %Y}</text>
<defs>''']
    for i, color in enumerate(COLORS):
        h = 3 + 10 * i
        parts.append(f'''<g id="day{i}" fill="{color}">
<path d="M-14 -{h}l14 -8 14 8v{h}l-14 8-14-8Z"/>
<path d="M-14 -{h}l14 8v{h}l-14-8Z" fill="#000" opacity=".23"/>
<path d="M14 -{h}l-14 8v{h}l14-8Z" fill="#000" opacity=".45"/></g>''')
    parts.append("</defs>")
    for index, day in enumerate(dates):
        week, row = divmod(index, 7)
        x, y = 140 + 31 * week - 15 * row, 105 + 2 * week + 16 * row
        parts.append(f'<use xlink:href="#day{days[day]}" x="{x}" y="{y}"/>')
    parts.append('<text x="40" y="292" font-size="18">GitHub contribution levels</text>')
    for i in range(5):
        parts.append(f'<rect x="{733+i*25}" y="278" width="20" height="16" rx="4" fill="{COLORS[i]}"/>')
    parts.append('<text x="680" y="292" font-size="18">Less</text><text x="870" y="292" font-size="18">More</text></svg>')
    return "\n".join(parts) + "\n"


def github(path):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request("https://api.github.com/" + path, headers=headers)
    try:
        with urlopen(request, timeout=25) as response:
            return json.load(response)
    except HTTPError as error:
        if error.code == 403 or error.code == 429:
            reset = error.headers.get("X-RateLimit-Reset", "unknown")
            raise RuntimeError(f"GitHub API rate limit exceeded (HTTP {error.code}, reset epoch {reset}).") from error
        raise


def public_metrics():
    stars = 0
    for page in range(1, 51):
        repos = github(f"users/Anilnayak126/repos?per_page=100&page={page}")
        stars += sum(repo["stargazers_count"] for repo in repos if not repo["fork"])
        if len(repos) < 100:
            break
    else:
        raise ValueError("Repository list truncated")

    def prs(query):
        data = github(f"search/issues?q=author:Anilnayak126+is:pr{query}&per_page=1")
        if data["incomplete_results"]:
            raise ValueError("Incomplete PR search")
        return data["total_count"]

    return stars, prs(""), prs("+is:merged")


def stats(days, stars, authored, merged):
    end = max(days)
    run = best = active = 0
    for offset in reversed(range(365)):
        contributed = days[end - timedelta(days=offset)] > 0
        active += contributed
        run = run + 1 if contributed else 0
        best = max(best, run)
    values = [(stars, "Stars received"), (authored, "PRs authored"), (merged, "PRs merged"),
              (active, "Active days"), (run, "Current streak"), (best, "Best streak")]
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="320" viewBox="0 0 960 320"
 font-family="Arial, sans-serif" fill="#ecfaff">
<rect width="960" height="320" rx="22" fill="#081329"/>
<path d="M32 159H928M320 67V140M640 67V140M320 217V293M640 217V293" stroke="#243859" stroke-width="2"/>
<g fill="#89faff" font-size="19" letter-spacing="2">
<text x="32" y="39">PUBLIC REPOSITORIES &amp; PULL REQUESTS</text>
<text x="32" y="197">365 DAYS OF ACTIVITY</text></g>
<text x="926" y="39" text-anchor="end" fill="#a3cafa" font-size="19">{end:%d %b %Y}</text>''']
    for index, (value, label) in enumerate(values):
        x, y = 160 + index % 3 * 320, 103 + index // 3 * 153
        unit = (" day" if value == 1 else " days") if index >= 4 else ""
        parts.append(f'''<g text-anchor="middle">
<text x="{x}" y="{y}" font-size="44" font-weight="bold">{value}{unit}</text>
<text x="{x}" y="{y+32}" font-size="23" fill="#a3cafa">{label}</text></g>''')
    return "\n".join(parts) + "</svg>\n"


class Achievements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.names = []

    def handle_starttag(self, tag, attrs):
        alt = dict(attrs).get("alt", "")
        if tag == "img" and alt.startswith("Achievement: "):
            name = alt.removeprefix("Achievement: ").strip()
            if name and name not in self.names:
                self.names.append(name)


def trophies(html):
    parser = Achievements()
    parser.feed(html)
    if not parser.names:
        raise ValueError("No public achievements found")
    symbols = {'Pull Shark': 'M-8 10V-10M-12-6l4-4 4 4M8 10V0Q8-6 2-6H0M4 6l4 4 4-4', 'Starstruck': 'M0-13L4-4 14-4 6 3 9 13 0 7-9 13-6 3-14-4-4-4Z', 'Quickdraw': 'M3-14L-10 2H0L-3 14 11-3H1Z', 'YOLO': 'M-11 9L10-10M-4-10H10V4'}
    height = 180 * ((len(parser.names) + 3) // 4)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}">
<defs>
<linearGradient id="ice" x2="1" y2="1"><stop stop-color="#89faff"/><stop offset=".55" stop-color="#328efa"/><stop offset="1" stop-color="#8254ff"/></linearGradient>
</defs>
<rect width="960" height="{height}" rx="22" fill="#081329"/>
'''
    for i, name in enumerate(parser.names):
        row, col = divmod(i, 4)
        width = 960 / min(4, len(parser.names) - row * 4)
        x, y = int(width * (col + 0.5)), 69 + row * 180
        symbol = symbols.get(name, symbols["Starstruck"])
        svg += f'''<g transform="translate({x} {y})">
<path d="M-27 24L-37 55-20 48-11 59 0 30 11 59 20 48 37 55 27 24Z" fill="url(#ice)"/>
<path d="M0-49L43-25V25L0 49-43 25V-25Z" fill="#142950" stroke="url(#ice)" stroke-width="3"/>
<circle r="32" fill="#081329" stroke="#328efa"/>
<path d="{symbol}" transform="scale(1.45)" fill="none" stroke="#89faff" stroke-linejoin="round" stroke-linecap="round" stroke-width="2.4"/>
<text y="89" font-family="Arial,sans-serif" font-weight="bold" text-anchor="middle" font-size="{min(24, 320 // len(name))}" fill="#ecfaff">{escape(name)}</text></g>
'''
    return svg + "</svg>\n"


if __name__ == "__main__":
    calendar = Calendar()
    with urlopen("https://github.com/users/Anilnayak126/contributions", timeout=25) as response:
        calendar.feed(response.read().decode())
    if not calendar.days or max(calendar.days) < date.today() - timedelta(days=2):
        raise ValueError("Missing or stale calendar. Keeping previous SVGs.")
    chart = render(calendar.days)
    summary = stats(calendar.days, *public_metrics())
    Path("assets/generated/activity.svg").write_text(chart)
    Path("assets/generated/stats.svg").write_text(summary)

    try:
        with urlopen("https://github.com/Anilnayak126", timeout=25) as page:
            badges = trophies(page.read().decode())
    except (OSError, ValueError):
        print("::warning::Keeping previous trophies. Public achievements unavailable.")
    else:
        Path("assets/generated/trophies.svg").write_text(badges)
