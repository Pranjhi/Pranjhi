# Current profile artwork and evidence provenance

`scripts/build_profile_header.py` generates two introduction SVGs and five action SVGs. These original static vectors reuse the earlier Pranjhi footer motto, “Building useful things. Learning what comes next.” The introduction now has a midnight gradient (`#111015` → `#2c2039`), a `#4c3b60` border, 14-unit corners and `#f1ebff`/`#c1a6ff` text. Action artwork uses a violet primary fill or dark violet secondary fill, a system font and an authored arrow. These are local vector outputs, without external fonts, copied reference artwork, a generated portrait or raster editing. Exact implemented tokens and dimensions are recorded in [DESIGN.md](../../DESIGN.md) and its sidecar.

The earlier eight SVGs (`banner.svg`, `banner-mobile.svg`, `roles.svg`, `roles-mobile.svg`, `linkedin.svg`, `portfolio.svg`, `credly.svg`, `email.svg`) remain historical assets. The current README does not use them, and the current generator does not regenerate them.

The reference [sharma-prawal](https://github.com/sharma-prawal) was inspected on 4 December 2026. The user initially requested inspiration only, then requested another attempt with more originality. An earlier iteration used native identity/contact text, a static original motto and individual project entries. The latest explicit grid request supersedes that iteration's instruction against restoring a grid. The current README keeps the native identity and original motto and uses a two-column, three-row native table with five personal applications and an explicitly external Freewrite contribution. The activity palette remains unchanged. The live portfolio website is untouched.

The five `assets/projects/*-real.jpg` application images are retained real browser captures from the repository's previous publication. Their source applications are not edited by this redesign. All five linked demos returned HTTP 200 on 4 December 2026 (India time). Portfolio and Spider Buddy link to technical notes rather than unpublished application-source repositories.

`assets/projects/freewrite-contribution.jpg` is reused unchanged in the external contribution cell of the current README. It is an unedited copy of `../growth/evidence/freewrite-conversation-id.jpg`. It shows a local Freewrite preview after importing an upstream public XML fixture, illustrating a focused seven-line change that displays Dialogue System conversation IDs in the inspector. It is evidence of the local contribution demonstration, not ownership of the upstream application or an upstream deployment. [Freewrite PR #5](https://github.com/Loupystudio-software/Freewrite/pull/5) was initially recorded as open; a later check verified its merge by Loupyboy at 00:12:30 UTC on 4 December 2026, commit `badffb17e6bb79c011b1085f778c42116123dad9`.

## Preserved credential sources

The earlier [evidence record](../universe/PROVENANCE.md) remains intact. Verification on 3 December 2026 recorded:

- [Claude Certified Architect – Foundations](https://www.credly.com/badges/f556d119-cb38-40d8-8946-9607abce8185): Credly Verify confirmed Pranjhi Singh, Anthropic, issued/accepted 15 August 2026; page expiry 15 August 2027.
- [Credly wallet](https://www.credly.com/users/pranjhi-singh): MongoDB and Cloud Technical Series titles read directly, with actual titles retained.
- `assets/claude-code-in-action.jpeg` and `assets/claude-code-101.jpeg`: supplied course-completion scans, not exam certifications.
- `assets/apollo-graphql.jpeg`: supplied Graph Developer – Associate scan, 14 February 2024, no expiry.
- `assets/codekaze-2023.jpeg`: supplied CODEKAZE Round 2 evidence, AIR 4574, June 2023.
- Star Performer Award and 350+ solved problems: preserved user-supplied profile/résumé facts; no new independent verification is claimed.
- `assets/leetcode-100-days.jpeg`: supplied evidence of 100+ active solving days in 2023, not a consecutive-day streak.

These honours and learning records remain separate from GitHub-native achievements. The previous PRANJHI.EXE artwork remains archived in `assets/universe/`, with its original generation instructions in [DESIGN-AND-SOURCES.md](../../DESIGN-AND-SOURCES.md).

GitHub activity still comes from the existing `scripts/update_activity.py` and contribution-snake pipeline. No activity values, data semantics or generators were changed for this layout refinement. Snapshot dates and the last successful refresh remain the evidence for the activity artwork.


## Header navigation — 4 December 2026

The four `nav-*.svg` files come from `scripts/build_header_navigation.py`, independently of the retained project-action generator. They replace only the header's four plain links. Portfolio is violet with a globe and external arrow; LinkedIn uses brand blue and the recognizable white [in] silhouette ([brand reference](https://brand.linkedin.com/in-logo)); Credly is orange with an authored certification icon; Contact is emerald with an authored envelope. Rounded 48-unit button faces sit in 56-unit canvases with built-in wrap gutters. No external fonts, CSS hover, JavaScript, Shields.io service or raster assets are used. Destinations remain unchanged.


## Typewriter introduction

`typing.svg` and `typing-dark.svg` are original code-generated vectors from `scripts/build_typing_header.py`. Their four phrases describe existing profile experience; no manager/senior title is inferred from the user's visual reference. The reference supplies the typewriter behavior only. The user explicitly requested AI-assisted Development as an additional phrase. Self-contained CSS clip-path/transform animations, system monospace text and reduced-motion static fallback require no hosted service or JavaScript.
