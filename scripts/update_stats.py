"""Fetch public GitHub stats for VigneshMurugesan15 and regenerate assets/stats.svg."""

import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "VigneshMurugesan15")
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"


def fetch_json(url: str) -> object:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-stats-updater",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100")

    public_repos = user.get("public_repos", 0)
    followers = user.get("followers", 0)
    stars = sum(repo.get("stargazers_count", 0) for repo in repos if isinstance(repo, dict))

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 130" width="860" height="130" role="img" aria-label="GitHub Stats">
  <rect x="1" y="1" width="858" height="128" rx="16" fill="#0d1117" stroke="#30363d" stroke-width="1.5" />

  <text x="32" y="34" fill="#8b949e" font-family="Segoe UI, Ubuntu, sans-serif" font-size="12" font-weight="700" letter-spacing="1">
    GITHUB SNAPSHOT • @{USERNAME}
  </text>

  <g transform="translate(32, 52)">
    <rect width="248" height="56" rx="10" fill="#161b22" stroke="#30363d" />
    <text x="18" y="24" fill="#8b949e" font-family="Segoe UI, Ubuntu, sans-serif" font-size="12">Public Repositories</text>
    <text x="18" y="46" fill="#58a6ff" font-family="Segoe UI, Ubuntu, sans-serif" font-size="20" font-weight="700">{public_repos}</text>
  </g>

  <g transform="translate(306, 52)">
    <rect width="248" height="56" rx="10" fill="#161b22" stroke="#30363d" />
    <text x="18" y="24" fill="#8b949e" font-family="Segoe UI, Ubuntu, sans-serif" font-size="12">Followers</text>
    <text x="18" y="46" fill="#3fb950" font-family="Segoe UI, Ubuntu, sans-serif" font-size="20" font-weight="700">{followers}</text>
  </g>

  <g transform="translate(580, 52)">
    <rect width="248" height="56" rx="10" fill="#161b22" stroke="#30363d" />
    <text x="18" y="24" fill="#8b949e" font-family="Segoe UI, Ubuntu, sans-serif" font-size="12">Total Stars</text>
    <text x="18" y="46" fill="#a371f7" font-family="Segoe UI, Ubuntu, sans-serif" font-size="20" font-weight="700">{stars}</text>
  </g>
</svg>
"""
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Updated {OUT_PATH}: repos={public_repos}, followers={followers}, stars={stars}")


if __name__ == "__main__":
    main()
