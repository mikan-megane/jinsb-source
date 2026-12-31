# jinsb-source

Unofficial SideStore source for [34306/jinsb](https://github.com/34306/jinsb).

jinsb releases land on GitHub several times a day. This repo mirrors the
release IPAs into an AltStore/SideStore source feed (`source.json`), so
SideStore shows an **Update** button whenever a new version is out instead of
re-installing the IPA by hand.

## Add to SideStore

In SideStore: **Sources → +** and paste:

`https://raw.githubusercontent.com/mikan-megane/jinsb-source/main/source.json`

Then install jinsb from the source once. Later versions appear as updates.

## How it updates

`.github/workflows/update.yml` runs hourly, calls `tools/update_source.py`,
which reads the GitHub releases of `34306/jinsb` and rewrites `source.json`
when a new release with a `jinsb.ipa` asset appears.

## Notes

- jinsb does **not** work inside LiveContainer (it converts apps to arm64).
  Install the IPA directly in SideStore so the arm64e slice is kept.
- Bundle ID: `com.34306.jinsb`. Minimum iOS of the current build: 26.5
  (the app itself targets iOS 27.0–27.2.1).
- Unofficial mirror for personal use; all app rights belong to the author.
