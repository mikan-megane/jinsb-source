#!/usr/bin/env python3
"""Generate a SideStore/AltStore source JSON for 34306/jinsb releases.

Polls the GitHub releases API and rewrites source.json next to this repo's
root. Run by .github/workflows/update.yml, but also works standalone:
    python3 tools/update_source.py
Uses GITHUB_TOKEN from the environment when present (Actions provides it).
"""
import json
import os
import sys
import urllib.request

REPO = "34306/jinsb"
API = f"https://api.github.com/repos/{REPO}/releases?per_page=30"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "source.json")
ICON = "https://github.com/34306.png"  # author's GitHub avatar, used as the icon


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "jinsb-source-gen"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def main():
    releases = fetch(API)
    if isinstance(releases, dict):
        sys.exit(f"GitHub API error: {releases.get('message')}")
    versions = []
    for rel in releases:
        if rel.get("draft"):
            continue
        asset = next((a for a in rel["assets"] if a["name"] == "jinsb.ipa"), None)
        if asset is None:
            continue
        entry = {
            "version": rel["tag_name"].lstrip("v"),
            "date": rel["published_at"],
            "downloadURL": asset["browser_download_url"],
            "size": asset["size"],
        }
        notes = (rel.get("body") or "").strip()
        if notes:
            entry["localizedDescription"] = notes
        versions.append(entry)
    if not versions:
        sys.exit("no releases with jinsb.ipa found")
    source = {
        "name": "jinsb (unofficial source)",
        "identifier": "page.loupe.jinsb-source",
        "subtitle": "Auto-generated from github.com/34306/jinsb releases",
        "iconURL": ICON,
        "apps": [
            {
                "name": "jinsb",
                "bundleIdentifier": "com.34306.jinsb",
                "developerName": "34306",
                "subtitle": "a random injection tool for sb and apps",
                "localizedDescription": "Unofficial SideStore source that mirrors the official GitHub releases of jinsb. Not affiliated with the author.",
                "iconURL": ICON,
                "tintColor": "#7d7aff",
                "versions": versions,
                "appPermissions": {"entitlements": [], "privacy": {}},
            }
        ],
        "news": [],
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(source, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"wrote {OUT} with {len(versions)} versions, latest {versions[0]['version']}")


if __name__ == "__main__":
    main()
