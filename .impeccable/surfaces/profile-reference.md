# Personal GitHub engineering notebook

Mode: Read, with selectable identity, real screenshots and linked evidence. Surface: GitHub profile README only; the live portfolio website is untouched.

## Direction contract

- World: original engineering notebook with Midnight Violet introduction/action artwork, native GitHub text and unchanged activity graphics.
- First viewport: unchanged left-aligned H1, engineering role and four contact links, then the original two-line motto and factual introduction.
- Visitor path: identity/contact → motto/introduction → Engineering at work → Projects & open source → tools → credentials → recognition → activity → education/perspective.
- Composition: a native HTML table has two 50% columns and three rows, containing five personal applications and one explicitly external Freewrite contribution. Each real image requests width 390 and keeps its natural aspect ratio. Descriptions and technology remain selectable text.
- Artwork: 980 × 205 and 600 × 195 introduction variants, selected at maximum viewport width 600px; diagonal midnight gradient, violet border and 14-unit corners. Five 44-unit-high SVG action labels live inside native anchors and have descriptive destination-specific alt text.
- Host constraints: GitHub controls typography, table borders, row sizing, links, focus and hover. The table remains two columns on mobile and text wraps. No fixed card height, equal action-baseline alignment, custom page background or responsive project breakpoint is promised.
- Evidence: Portfolio and Spider Buddy explicitly disclose unpublished application source and link public technical notes. Freewrite links its verified merged PR; it is not presented as an owned application.

## Request history

The reference [sharma-prawal](https://github.com/sharma-prawal) was inspected on 4 December 2026. The user first said “Use it as inspiration only”, then “can we change a little more looks full copy” and “TRY AGAIN”. That led to the earlier individual-entry layout. The latest explicit grid request supersedes that iteration's “don't restore the grid” guidance. Wording, assets and facts must remain Pranjhi's own.

Routine reversible profile edits and updating the existing PR are authorized. No merge or deployment is authorized by this refinement.

## Implementation and evidence

`scripts/build_profile_header.py` writes two introduction SVGs and five action SVGs. Previous banner/role/contact artwork remains historical and unused. Five existing demo screenshots and the existing Freewrite contribution image are reused unchanged. The Freewrite merge was verified on 4 December 2026. Employment, credential, recognition and activity facts remain unchanged.

The earlier `.impeccable/review/own-voice/` desktop/mobile light/dark captures and six-finding “ship” verdict apply to the preceding individual-entry layout, not this new grid. The earlier context launcher/detector failed with `Permission denied`; neither is claimed as passing.

For this refinement, 18 tests, the local profile validator and diff check passed. The local preview at `http://127.0.0.1:8768/` (dark) and `/light` is an approximation; final GitHub-native preview remains pending. Authored vectors were generated locally without raster editing or a new approved mockup. No live website deployment or PR merge has occurred in this refinement.
