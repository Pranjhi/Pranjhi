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

## Validation

- 26 Python tests currently pass, including exact SVG cell counts across all variants, real-date range selection, interior-zero retention, invalid-calendar rejection and preservation of old files on API/late-render failure.
- SVG XML and local link validation run before publication.
- Browser preview, GitHub-native rendering and real workflow results are recorded in the contribution tracking report when complete; they are not implied by this source audit alone.
