# Contribution history and artwork audit

Verified 4 December 2026 for personal account **Pranjhi (133675758)**. This audit covers the ten existing personal public repositories and their complete default-branch histories. No Data Refinery access, private-source inspection, history rewriting or backdated commits occurred.

## Why the old section looked empty

The prior generator requested only GitHub's default recent contribution window. The externally generated snake also always drew an annual grid, leaving almost all of the current view empty. The README repeated repository/streak numbers and hid the dated calendar beneath the animation.

The native profile shows real earlier activity outside that recent window:

| Calendar year | Contributions | Active days |
| --- | ---: | ---: |
| 2023 | 23 | 10 |
| 2024 | 3 | 2 |
| 2025 | 0 | 0 |
| 2026, through 4 December | 42 | 2 |

These are exact GitHub calendar counts observed during the audit, including GitHub-eligible event types; they are not counts of all Git commits or all professional work. They may change after future contributions or attribution updates. The public, machine-readable [snapshot](assets/activity-data.json) stores dates/counts and public metadata, never tokens, email addresses or private repository details.

## Repository and attribution investigation

Shallow local checkouts initially concealed earlier commits from local inspection. Retrieved their full public history using `git fetch --unshallow`, without pushing or changing any commit. Across the ten default branches, 58 commits were inspected: 45 authored under Pranjhi names, seven bot commits and six authored by another developer. Names alone do not prove attribution.

- The exact personal GitHub noreply identity is already configured and present in account email settings. A sample older Gmail-authored [Kanban commit](https://github.com/Pranjhi/Kanban-Board/commit/f9212bc56cf8f6151e0da5e2734e3299a6ed097b) resolves to GitHub account **Pranjhi**. No new email needed for that history.
- The original [Mobile Vista commit](https://github.com/Pranjhi/mobile-viesta-by-mern/commit/e32ca6c91e4fe8a7e506372c229ad63660dc142f), dated 20 February 2024, has an author address that GitHub does not associate with a user. It resembles a machine-local identity. Its dates and author metadata were preserved. Resolving ownership/association of that exact address requires an account-owner email decision; no address was added or commit rewritten.
- A sample [legacy kanban commit](https://github.com/Pranjhi/kanban/commit/72b05f3c2032f97380e59409adff8711de9e8ae6) resolves to **tushar2208**, not Pranjhi. Its work is not relabelled or claimed.
- Checked remote branch names for all ten public repositories. Non-default branches found belong to recent profile/application work; the six older application-only repositories expose just main. No additional unmerged historical branch was identified for safe recovery. No default branch was changed or feature branch merged merely for contribution credit.
- Private contributions are **already enabled** in GitHub contribution settings. No privacy setting was changed. The repository workflow uses its existing built-in token; it does not gain access to private project source or request a personal access token. Artwork uses only counts visible to its API viewer, so it cannot promise additional private/work-account history.

The original 2023–2024 projects are already on GitHub with their history. Reimporting duplicates would add no genuine history, so no duplicate repository was created. If additional original personal Git repositories are supplied later, import their existing commit objects with original author/committer dates intact after checking ownership, licensing and secrets. Archives without Git metadata cannot establish a day-by-day commit history. Work under another account or enterprise system requires its supported account-owned contribution-sharing mechanism; it is not reconstructed from résumé dates.

GitHub's [missing contributions guide](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/troubleshooting-missing-contributions) explains author-email association, qualifying branches, forks and processing delays. Its [private contribution settings guide](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/manage-visibility-settings-for-private-contributions-and-achievements) explains anonymized visibility.

## New display and selection policy

Fetch the recent calendar plus each annual calendar from the earliest contribution year through the current year, including zero years. Reject API errors, calendar gaps, duplicate dates, invalid counts and disagreement between recent/history snapshots.

Select the contiguous window of **at most 26 weeks with the most active days**. Ties use contribution count, then the latest window. Trim empty weeks only from the edges, retaining a minimum eight weeks and every interior zero day. Never combine disconnected active dates into consecutive days. The initial result is **14 May–4 November 2023: 23 contributions on 10 active days**, over 175 actual consecutive dates. It is explicitly labelled historical; the recent annual calendar remains available in the README disclosure.

Light/dark and mobile/desktop SVGs share exactly the same selected dates/counts. Mobile splits chronological week columns into labelled stacked panels; it does not remove inactive dates. Emerald gradients encode actual count bands: 0, 1–3, 4–6, 7–9 and 10+. A small cursor interpolates between real active dates, without changing any cell or count. Reduced motion hides the cursor and leaves the complete static graph readable. The external snake action is no longer used.

## Automation and failure safety

The existing daily schedule remains 02:17 UTC / 07:47 India. The built-in GitHub token and existing contents permission are retained. The renderer builds and validates the whole SVG batch before replacing local outputs. The workflow tests first, generates, validates links/XML, then commits the complete successful snapshot once. Fetch/render/validation/push failures do not publish partial or blank artwork; the last successful committed snapshot remains visible. No force-push or daily fake-activity commit is introduced. Bot refresh commits retain bot attribution.

The PR check also exercises a live read-only history fetch and isolated render, using the same existing token permission. It does not publish those verification outputs.

## Follow-up audit — 9 December 2026

The current native profile shows **49 contributions in the last year**. The latest exact-count snapshot records 2023: 23 contributions on 12 active days; 2024: 3 on two; 2025: zero; 2026 through the snapshot: 49 on four. These updated figures supersede the older snapshot above. The longest completed inactive period is 10 July 2024–2 December 2026; it remains visible in the full history data rather than being filled or compressed.

Audited all **11 public repositories**, complete default-branch commit lists, branch names and PR collections. All use `main`, none is archived, and Freewrite is the only fork. There are 88 default-branch commits across them, including 18 upstream-authored commits in Freewrite's fork. The other 70 map to Pranjhi (48), GitHub Actions (15), another developer (six) and an unlinked original Mobile Vista author address (one). These are Git commit counts, not eligible contribution totals. The camera fix is now merged; retained recent codex branches are not evidence of lost old history.

The account owner confirmed ownership of the unlinked Mobile Vista address and approved adding it to their personal account. It was added through GitHub's account verification flow, and GitHub's commit API now resolves the original commit author to **Pranjhi**: historical author attribution is recovered, with both original timestamps unchanged. The email itself is still marked **Unverified** and needs its mailbox verification completed. Calendar reprocessing can take up to 24 hours; no increased calendar total is assumed from the author mapping alone. No address is reproduced in this public document, no primary email was changed, and no shared history or commit dates were rewritten. Private contribution display was already enabled.

The decorative snake now has a short staggered trail on the same accurate emerald focus calendar. It never removes cells, changes intensity or merges separate dates; linear 18-second motion is disabled for reduced-motion viewers. One or zero active dates do not animate. Light/dark/mobile variants use identical data. The recent-year graph and language-byte statistics remain available without duplicated streak/repository badges.

Two public-source projects, Mobile Vista and Tandem, are featured. Other project descriptions, screenshots, demo/source links and the merged Freewrite contribution remain in the additional-projects disclosure. The Mobile Vista hosted demo is explicitly a sample catalog, not claimed as a hosted MongoDB backend.

### Maintaining featured projects

`projects/featured.json` is the curated source of truth. Update its descriptions, stack, actual screenshots and verified public demo/source URLs, then run:

```sh
python3 scripts/build_featured_projects.py
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/build_featured_projects.py --check
python3 scripts/validate_profile.py
```

CI rejects stale cards. The existing daily workflow also synchronizes them before validating and committing a complete successful snapshot. No new credentials, external animation service, dependency, token scope or repository setting is required. Automated updates retain the bot identity and make no commit when the generated content is unchanged. Failures leave the last successful **committed** README and artwork visible. Project product claims are curated rather than automatically invented from repository activity.

31 local tests pass, covering exact counts, zero-day retention, reduced motion, failure preservation, unsafe/missing manifest fields, README synchronization boundaries and valid links/XML. Native rendering and upstream CI results are recorded with the submitted PR, rather than inferred from local checks.

## Validation

- 26 Python tests currently pass, including exact SVG cell counts across all variants, real-date range selection, interior-zero retention, invalid-calendar rejection and preservation of old files on API/late-render failure.
- SVG XML and local link validation run before publication.
- Browser preview, GitHub-native rendering and real workflow results are recorded in the contribution tracking report when complete; they are not implied by this source audit alone.
