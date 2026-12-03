# Profile maintenance and sources

The public profile is `README.md` in **Pranjhi/Pranjhi**. GitHub renders its native Markdown; custom artwork lives in `assets/universe/`. See [DESIGN.md](DESIGN.md) for the implemented visual system and [artwork provenance](assets/universe/PROVENANCE.md) for evidence and screenshot origins.

## Generate and check

Python 3 is sufficient for artwork, tests and validation; these tasks use the standard library.

```sh
python3 scripts/build_brand.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/validate_profile.py
```

The artwork generator writes 21 local SVGs, including desktop/mobile hero, role strip, stack, seven credential/recognition pairs and footer. Commit the generated SVGs with source changes. Existing certificate scans and real project screenshots are preserved.

## Local preview

```sh
python3 -m venv .preview-venv
.preview-venv/bin/python -m pip install -r requirements-preview.txt
.preview-venv/bin/python scripts/preview_profile.py --port 8766
```

Open `http://127.0.0.1:8766/` for dark or `/light` for light. Review desktop and mobile layouts. This is an approximation of GitHub's layout and sanitizer; Python Markdown also does not render Markdown inside HTML disclosures exactly like GitHub. Verify the final profile on GitHub. GitHub and image proxies control SVG animation behavior and caching; all visuals retain static content, alt text and native link fallbacks. The annual calendar is an overview at phone widths, not a touch-sized data explorer.

## Activity data and Actions

`.github/workflows/check-profile.yml` runs tests and local link/SVG validation for profile PRs and changes to main. `.github/workflows/profile-assets.yml` refreshes daily at **02:17 UTC (07:47 India time)**, on manual dispatch, and on relevant pushes to main. Its repository guard limits it to `Pranjhi/Pranjhi`.

The refresh uses the built-in `github.token` with `contents: write`; no personal token or additional secret is required. Checkout and the contribution-snake action are pinned to commit SHAs. Concurrent refresh jobs queue, and generated changes are committed by `github-actions[bot]` with `[skip ci]`. Main must allow this bot to push; otherwise refresh fails and committed snapshots remain visible.

`scripts/update_activity.py` reads public owned repositories through GitHub REST, aggregates language bytes from public non-fork repositories, and reads the authenticated GraphQL contribution calendar. Stars/forks exclude fork repositories; public repository count includes them. Language shares measure bytes, not proficiency. Streaks are calculated only within the returned calendar window and tolerate an unfinished current day. Data is fetched and validated before rendering/writing; API failure leaves the previous snapshot available. Dates on cards identify their data snapshot.

For an optional local refresh, provide `GH_TOKEN` or `GITHUB_TOKEN` through your environment, then run `python3 scripts/update_activity.py`; do not commit credentials. Prefer Actions for normal refreshes. `Platane/snk` generates the animated snake from the account's contribution calendar.

## Content authenticity

- Five running applications use retained real screenshots. All five demo URLs returned HTTP 200 during the final check on 4 December 2026 (India time).
- Portfolio and Spider Buddy link to honest technical notes because public application-source repositories are not published.
- Claude Architect verification, issuer and dates are recorded in the provenance document. Course completions remain distinct from exam credentials.
- Star Performer and solved-problem totals preserve supplied profile facts; independent verification is not claimed. Professional recognition is not a GitHub-native achievement badge.
- The current scope is the personal profile repository. Application repositories and Data Refinery are outside this task.

## Final local review

The final label-removal pass was checked at desktop (1280px) and mobile (390px): the hero and credential titles render without the removed decorative kickers, navigation anchors resolve, all README images load, and the mobile document has no horizontal overflow. All 18 regression tests and the local profile validator pass. The prior broader desktop/mobile light/dark captures remain local review evidence; they are ignored by Git.

The PR and its Actions checks are the publishing record. GitHub's live renderer remains the final authority for Markdown, image proxy behavior and animation support.
