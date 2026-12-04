# Profile maintenance and sources

The public profile is `README.md` in **Pranjhi/Pranjhi**. GitHub renders its native Markdown; current header artwork lives in `assets/profile/`. See [DESIGN.md](DESIGN.md) for the implemented personal engineering notebook and [current provenance](assets/profile/PROVENANCE.md) for artwork and screenshot origins. [Legacy provenance](assets/universe/PROVENANCE.md) preserves earlier evidence verification and PRANJHI.EXE asset history.

## Generate and check

Python 3 is sufficient for artwork, tests and validation; these tasks use the standard library.

```sh
python3 scripts/build_profile_header.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/validate_profile.py
```

The current generator writes seven static SVGs in `assets/profile/`: `intro.svg`, `intro-mobile.svg` and five `action-*.svg` link images. The introduction reuses Pranjhi's original footer motto, “Building useful things. Learning what comes next.” Midnight Violet artwork uses a diagonal gradient, border and rounded corners. Action labels are Live Demo, GitHub, Tech notes, Read PR and Upstream; native anchors provide their behavior. Commit all seven outputs with generator changes. The previous eight banner, role-strip and contact-badge SVGs remain historical, unused by the README; the current generator does not regenerate them.

The README leads with unchanged left-aligned native identity, role and contact links. A native HTML table has two 50% columns and three rows: five personal applications and one explicitly external Freewrite contribution. Existing real screenshots request width 390 and keep their natural aspect ratios. Descriptions and technology remain selectable text. Portfolio and Spider Buddy disclose unpublished application source and link technical notes. The native tool table, credential evidence, recognition and activity facts remain intact. The introduction scales to document width, with a mobile artwork variant selected at 600px.

The user first requested inspiration only from [sharma-prawal](https://github.com/sharma-prawal), inspected on 4 December 2026, then requested more originality after finding the prior arrangement too close. The preceding iteration used individual project entries. The latest explicit grid request supersedes that iteration's instruction against restoring a grid. The current README retains Pranjhi's own motto, facts and assets, without restoring the old name banner, rotating roles, colored contact badges or summary metrics. The live portfolio website is untouched.

### Archived artwork

`scripts/build_brand.py` remains available to regenerate the 21 legacy SVGs in `assets/universe/` (hero, roles, stack, seven credential/recognition pairs and footer). Run `python3 scripts/build_brand.py` only when maintaining that archive. These assets no longer describe the current README layout; their original authored-vector and evidence provenance remains in `assets/universe/PROVENANCE.md`.

## Local preview

```sh
python3 -m venv .preview-venv
.preview-venv/bin/python -m pip install -r requirements-preview.txt
.preview-venv/bin/python scripts/preview_profile.py --port 8768
```

Open `http://127.0.0.1:8768/` for dark or `/light` for light. Review desktop and mobile layouts. This is an approximation of GitHub's layout and sanitizer; Python Markdown also does not render Markdown inside HTML disclosures exactly like GitHub. Verify the final profile on GitHub. GitHub and image proxies control SVG animation behavior and caching; all visuals retain static content, alt text and native link fallbacks. The annual calendar is an overview at phone widths. The project table remains two columns on mobile, with wrapping text and host-managed image sizing. GitHub sets row heights; fixed card heights and aligned action baselines are not guaranteed. No custom README CSS, hover system, page background or project-grid breakpoint is shipped.

## Activity data and Actions

`.github/workflows/check-profile.yml` runs tests and local link/SVG validation for profile PRs and changes to main. `.github/workflows/profile-assets.yml` refreshes daily at **02:17 UTC (07:47 India time)**, on manual dispatch, and on relevant pushes to main. Its repository guard limits it to `Pranjhi/Pranjhi`.

The refresh uses the built-in `github.token` with `contents: write`; no personal token or additional secret is required. Checkout and the contribution-snake action are pinned to commit SHAs. Concurrent refresh jobs queue, and generated changes are committed by `github-actions[bot]` with `[skip ci]`. Main must allow this bot to push; otherwise refresh fails and committed snapshots remain visible.

`scripts/update_activity.py` reads public owned repositories through GitHub REST, aggregates language bytes from public non-fork repositories, and reads the authenticated GraphQL contribution calendar. Stars/forks exclude fork repositories; public repository count includes them. Language shares measure bytes, not proficiency. Streaks are calculated only within the returned calendar window and tolerate an unfinished current day. Data is fetched and validated before rendering/writing; API failure leaves the previous snapshot available. Dates on cards identify their data snapshot.

For an optional local refresh, provide `GH_TOKEN` or `GITHUB_TOKEN` through your environment, then run `python3 scripts/update_activity.py`; do not commit credentials. Prefer Actions for normal refreshes. `Platane/snk` generates the animated snake from the account's contribution calendar.

## Content authenticity

- Five running applications use retained real screenshots. All five demo URLs returned HTTP 200 during the final check on 4 December 2026 (India time).
- Portfolio and Spider Buddy link to honest technical notes because public application-source repositories are not published.
- Freewrite is explicitly labelled as an external contribution in the sixth table cell, not a sixth owned application. Its reused real raster is an unedited copy from `../growth/evidence/freewrite-conversation-id.jpg`, a local preview of an imported upstream public XML fixture illustrating the seven-line conversation-ID fix. [Upstream PR #5](https://github.com/Loupystudio-software/Freewrite/pull/5) was verified merged by maintainer Loupyboy at 00:12:30 UTC on 4 December 2026 (05:42:30 India time), merge commit `badffb17e6bb79c011b1085f778c42116123dad9`.
- Claude Architect verification, issuer and dates are recorded in the provenance document. Course completions remain distinct from exam credentials.
- Star Performer and solved-problem totals preserve supplied profile facts; independent verification is not claimed. Professional recognition is not a GitHub-native achievement badge.
- The current scope is the personal profile repository. Application repositories and Data Refinery are outside this task.

## Local review and remaining limits

Earlier desktop (1280px) and mobile (390px) screenshots of the preceding individual-entry layout in both light and dark themes are retained locally under `.impeccable/review/own-voice/`; they are ignored by Git. That earlier local preview showed no broken images or horizontal mobile overflow; those measurements do not establish the new grid's behavior. The fresh independent reviewer scored UI findings 1–5 resolved, then checked the refreshed documentation and scored finding 6 resolved. The final disposition is “ship” for all six reviewed findings; this was a finding-scoped verdict for the preceding layout, not an audit of this new grid.

For this refinement, all 18 regression tests, the local profile validator and diff check passed. The dark/light local preview is available at port 8768; final GitHub-native preview remains pending. The Impeccable context launcher and detector could not execute because of `Permission denied`; neither is claimed as passing. All five application demo URLs returned HTTP 200 when rechecked on 4 December 2026 (India time). An HTTP response confirms availability, not every application feature.

The PR and its Actions checks are the publishing record. GitHub's live renderer remains the final authority for Markdown, image proxy behavior, table sizing and animation support. The current local review does not establish final GitHub publication or a merged profile PR. The existing profile PR is the update destination; its final head and Actions results remain the publishing record. No live website deployment or PR merge occurred in this refinement.
