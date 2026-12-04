# Personal GitHub engineering notebook

Mode: Read, with selectable identity, real screenshots and linked evidence. Surface: GitHub profile README only; the live portfolio website is untouched.

## Direction contract

- World: original engineering notebook with Midnight Violet introduction/action artwork, native GitHub text and a separate emerald contribution-focus component.
- First viewport: unchanged left-aligned H1, engineering role and four contact links, then the original two-line motto and factual introduction.
- Visitor path: identity/contact → motto/introduction → Engineering at work → Projects & open source → tools → credentials → recognition → activity → education/perspective.
- Composition: a native HTML table has two 50% columns and three rows, containing five personal applications and one explicitly external Freewrite contribution. Each real image requests width 390 and keeps its natural aspect ratio. Descriptions and technology remain selectable text.
- Artwork: 980 × 205 and 600 × 195 introduction variants, selected at maximum viewport width 600px; diagonal midnight gradient, violet border and 14-unit corners. Five 44-unit-high SVG action labels live inside native anchors and have descriptive destination-specific alt text.
- Host constraints: GitHub controls typography, table borders, row sizing, links, focus and hover. The table remains two columns on mobile and text wraps. No fixed card height, equal action-baseline alignment, custom page background or responsive project breakpoint is promised.
- Evidence: Portfolio and Spider Buddy explicitly disclose unpublished application source and link public technical notes. Freewrite links its verified merged PR; it is not presented as an owned application.

## Request history

The reference [sharma-prawal](https://github.com/sharma-prawal) was inspected on 4 December 2026. The user first said “Use it as inspiration only”, then “can we change a little more looks full copy” and “TRY AGAIN”. That led to the earlier individual-entry layout. The latest explicit grid request supersedes that iteration's “don't restore the grid” guidance. Wording, assets and facts must remain Pranjhi's own.

The earlier grid refinement authorized reversible profile edits and updates to its existing PR. The user subsequently authorized merging profile PR #7. The separate activity work does not imply a live portfolio deployment.

## Implementation and evidence

`scripts/build_profile_header.py` writes two introduction SVGs and five action SVGs. Previous banner/role/contact artwork remains historical and unused. Five existing demo screenshots and the existing Freewrite contribution image are reused unchanged. The Freewrite merge was verified on 4 December 2026. Employment, credential and recognition facts remain unchanged. Activity now uses exact multi-year calendar history; see the activity subsection below.

The earlier `.impeccable/review/own-voice/` desktop/mobile light/dark captures and six-finding “ship” verdict apply to the preceding individual-entry layout, not this new grid. The earlier context launcher/detector failed with `Permission denied`; neither is claimed as passing.

For the earlier grid refinement, 18 tests, the local profile validator and diff check passed. The local preview at `http://127.0.0.1:8768/` (dark) and `/light` is an approximation; final GitHub-native preview remains pending. Authored vectors were generated locally without raster editing or a new approved mockup. No live portfolio deployment occurred; profile PR #7 was later merged with user authorization.

## Activity refinement

This refinement changes only GitHub activity. The Midnight Violet introduction, project grid and their artwork remain the current design. The previous profile PR #7 was merged with user authorization before this activity work; the activity branch is a separate publishing record.

The primary activity component is a dated emerald historical focus, selected from the continuous multi-year GitHub calendar. Choose the most active days in a window of at most 26 weeks, breaking ties by contribution count and then recency; trim only empty edge weeks, retaining at least eight weeks and all interior zeros. The initial 4 December 2026 UTC snapshot displays 14 May–4 November 2023, 23 contributions, 10 active days and 175 consecutive dates. These are GitHub calendar counts, not a reconstruction of professional work or every Git commit.

Four light/dark desktop/mobile SVGs retain identical data. Desktop uses all week columns; mobile uses up to 13 week columns per labelled chronological panel. The current canvases are 792 × 412 and 560 × 781. Emerald bands encode 0, 1–3, 4–6, 7–9 and 10+; cells remain static. A cursor interpolates between real active dates over 18 seconds and disappears for reduced motion. Historical/date/update labels, accessible SVG descriptions and static cells provide the fallback when animation is unavailable. GitHub and image proxies determine actual animation behavior.

README `<picture>` selects mobile at 600px and the appropriate color scheme. The full recent-year calendar and repository-language breakdown stay in a disclosure; repeated visible metrics and the snake are removed. Legacy stats/streak/snake assets remain unused; the external snake action has been removed from the current workflow.

GitHub GraphQL supplies recent data, contribution years and each annual calendar through the current year, including zero years. Public REST repository/language metadata supplies byte shares. `assets/activity-data.json` contains dates/counts and public metadata, without tokens, email addresses or private repository details. `ACTIVITY_AUDIT.md` records the full public-history and attribution investigation; no company or Data Refinery access is included.

The schedule remains 02:17 UTC / 07:47 India with the existing built-in token and contents permission. Tests precede fetch/render, the whole SVG batch is validated before staged replacement, and workflow validation precedes a single successful snapshot commit. Fetch, render, validation or push failure preserves the last published committed artwork. PR checks also run a live read-only history fetch and isolated render without publishing their outputs. The activity implementation has 26 passing local tests, local SVG/link validation and a clean diff check; browser, GitHub-native rendering and real CI results remain pending. The earlier Impeccable launcher/detector permission failure remains unresolved and is not a pass.
