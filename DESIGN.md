---
name: Pranjhi Singh — GitHub profile
description: Midnight Violet artwork and native GitHub text, grounded in real projects and contribution evidence.
colors:
  midnight-start: "#111015"
  midnight-end: "#2c2039"
  intro-border: "#4c3b60"
  lavender: "#f1ebff"
  violet: "#c1a6ff"
  primary-ink: "#21132f"
  secondary-fill: "#292131"
  secondary-ink: "#e4d8f6"
  secondary-border: "#604b76"
  activity-dark-surface: "#101d18"
  activity-light-surface: "#f5faf7"
  activity-dark-ink: "#e5f7ed"
  activity-light-ink: "#173b2b"
  activity-dark-empty: "#20352b"
  activity-light-empty: "#e3eee7"
  activity-dark-low: "#155e46"
  activity-dark-medium: "#16835d"
  activity-dark-high: "#32b982"
  activity-dark-peak: "#93e9b9"
  activity-light-low: "#b2ddc2"
  activity-light-medium: "#67bc8b"
  activity-light-high: "#25965c"
  activity-light-peak: "#09673c"
typography:
  intro-primary:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "51px"
    fontWeight: 600
  intro-secondary:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "37px"
    fontWeight: 400
  intro-primary-mobile:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "39px"
    fontWeight: 600
  intro-secondary-mobile:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "29px"
    fontWeight: 400
  action-label:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "13px"
    fontWeight: 600
rounded:
  intro: "14px"
  action: "7px"
components:
  intro:
    textColor: "{colors.lavender}"
    rounded: "{rounded.intro}"
    width: "980px"
    height: "205px"
  intro-mobile:
    textColor: "{colors.lavender}"
    rounded: "{rounded.intro}"
    width: "600px"
    height: "195px"
  action-primary:
    backgroundColor: "{colors.violet}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.action-label}"
    rounded: "{rounded.action}"
    height: "44px"
  action-secondary:
    backgroundColor: "{colors.secondary-fill}"
    textColor: "{colors.secondary-ink}"
    typography: "{typography.action-label}"
    rounded: "{rounded.action}"
    height: "44px"
  project-image:
    width: "390px"
---

## Overview

**Creative North Star: "A personal engineering notebook"**

Pranjhi's name and role lead as left-aligned native text. Four custom image links provide the header navigation. Midnight Violet artwork frames her original motto, “Building useful things. Learning what comes next.” A six-cell project table pairs real screenshots with selectable descriptions and evidence links.

This is the GitHub README surface. The live portfolio website is outside this refinement. The reference profile is historical inspiration; its wording, assets and personal facts are not a layout contract.

**Key characteristics:** native identity text, restrained static artwork, real screenshots, clearly labelled ownership and linked evidence.

## Colors

The introduction uses a midnight gradient, muted violet border, pale lavender first line and violet second line. Primary image links use violet with dark ink; secondary links use a darker violet field, pale ink and a visible border. These colors live inside SVG artwork. The contribution focus has its own restrained emerald surface and five exact count bands: empty, 1–3, 4–6, 7–9 and 10+. Its light/dark palettes come from `scripts/activity_focus.py`; active cells use a vertical gradient ending at 77% opacity. The recent calendar and language disclosure retain the older violet/cyan palette in `scripts/update_activity.py`.

**The Native Host Rule.** GitHub owns page colors, typography, table rendering and link interaction states.

## Typography

Artwork uses Arial/Helvetica/sans-serif. The frontmatter sizes are intrinsic SVG user units, not guaranteed rendered CSS sizes. Identity, project titles, descriptions, technology lines, experience and credentials remain selectable native text. Heading levels and text styling inherit GitHub's renderer. Each image link has a descriptive, destination-specific alt label.

## Layout

The reading path is identity/contact, motto/introduction, Engineering at work, Projects & open source, tools, credentials, recognition, activity and education/perspective. The native H1 and role remain unchanged; four colored SVG navigation links retain the original destinations.

The introduction canvases are 980 × 205 and 600 × 195, with left insets of 44 and 32 units and 56 units between text baselines. `<picture>` selects the mobile artwork at a viewport maximum of 600px; this changes artwork only.

Projects occupy a native HTML table with two 50% columns and three rows: five personal applications and one explicitly external Freewrite contribution. Each screenshot requests width 390 and retains its natural aspect ratio. GitHub determines row heights; there is no fixed card height or equal button-baseline guarantee. The table remains two columns on mobile, with text wrapping and host-managed image constraints. No custom CSS or responsive project breakpoint is shipped.

The user explicitly requested this grid after the earlier individual-entry iteration. That latest request supersedes the earlier instruction against restoring a grid. The introduction and action artwork supply visual continuity; GitHub supplies the table's theme and borders. Tools remain a native table, credentials/recognition remain lists and supplementary learning/calendar remain disclosures. The contribution focus uses every selected week column on desktop and at most 13 columns per labelled, chronological stacked panel on mobile. `<picture>` chooses its mobile variant at 600px and its dark variant through the color-scheme media query. The recent annual calendar remains an overview inside a disclosure at phone widths.

## Elevation & Depth

The introduction uses a diagonal tonal gradient and a one-unit border, without shadow or animation. Action images use flat fills and borders. There is no custom page background, host-page elevation or hover system.

## Shapes

The introduction has a 14-unit corner radius. Action images have a 7-unit radius and 44-unit height. Screenshots retain their existing content and aspect ratios; the host controls their surrounding table geometry.

## Components

- **Native identity and contacts:** H1, engineering role and four SVG navigation links.
- **Static introduction:** two original motto SVGs, with descriptive titles and README alt text.
- **Project table:** five owned applications and the clearly labelled external Freewrite contribution. Screenshots link to the demo or merged PR; text carries technology and limitations.
- **Primary action images:** Live Demo (116 × 44) and Read PR (104 × 44).
- **Secondary action images:** GitHub (98 × 44), Tech notes (116 × 44) and Upstream (112 × 44). These are images inside native anchors, not custom interactive controls.
- **Evidence distinctions:** Portfolio and Spider Buddy link to public technical notes and disclose that application source is not published. Freewrite links the verified merged upstream PR, without claiming application ownership or upstream deployment.
- **Credentials and activity:** credential evidence semantics remain unchanged. Course completions differ from exam credentials; professional recognition differs from GitHub achievements; repository language bytes are not proficiency ratings.

### Contribution focus

Four generated emerald SVGs (`assets/activity-focus*.svg`) share identical dates and counts. Select the continuous window of at most 26 weeks with the most active days; ties use contribution total, then recency. Trim empty edge weeks to a minimum eight weeks, retaining every interior zero day. The initial committed snapshot, updated 4 December 2026 UTC, shows 14 May–4 November 2023: 23 contributions on 10 active days across 175 consecutive dates. Its historical label, exact range, update date and count legend remain visible.

The initial desktop canvas is 792 × 412; mobile is 560 × 781, with two balanced, labelled panels. These dimensions derive from the selected week count, rather than a fixed layout contract. Desktop cells are 21 units on a 28-unit step; mobile cells are 28 on a 36-unit step. Both use four-unit cell corners and a 12-unit outer radius. Desktop uses a 23-unit title, 14-unit supporting text and 12-unit footer. Mobile increases the title to 32 units, historical range to 19, totals to 22, panel/day/footer labels to 16 and legend text to 14. Both use Arial/Helvetica/sans-serif.

Only an aria-hidden cursor moves, interpolating among real active-date positions over 18 seconds with `cubic-bezier(.45,0,.2,1)`. It never recolors, removes or changes calendar cells. `prefers-reduced-motion: reduce` hides the cursor; the complete static graph and accessible title/description remain. GitHub image proxy support and caching can affect animation. Recent-year activity and public repository language bytes remain in a native disclosure; repeated visible stats, streak and snake panels are removed. Their legacy assets remain available but unused by the README.

**The Exact Calendar Rule.** Preserve real dates, zero days, count bands and explicit historical labels; animation must never simulate contributions or imply a streak.

**The Evidence Rule.** Preserve authentic sources and distinguish owned applications, external contributions, public source, technical notes, credentials and recognition.

## Do's and Don'ts

- Do regenerate the introduction pair and five action images with `scripts/build_profile_header.py` and commit source plus outputs.
- Do keep identity and factual project content in native selectable text.
- Do preserve real screenshots, honest demo limitations and exact activity snapshot data.
- Do verify the final result with GitHub's native renderer.
- Do generate and validate the complete activity batch before publication, preserving the last successful committed snapshot on failure.
- Don't copy the reference profile's wording, assets or personal facts.
- Don't promise custom hover states, responsive table stacking, fixed card heights or aligned action baselines.
- Don't invent metrics, credentials, GitHub awards, upstream acceptance or control over GitHub rendering.


### Header navigation

`scripts/build_header_navigation.py` generates four self-contained SVGs: Portfolio (168×56), LinkedIn (128×56), Credly (122×56), Contact (132×56). Each canvas includes a 48-unit visible button and four-unit top/bottom gutters, preserving an eight-unit gap when native inline links wrap on mobile. Visible corners are 11.5 units; an inset white stroke at 19% opacity adds a restrained highlight. Arial/Helvetica labels use 600 weight, 15 units for Portfolio and 14 for the others. Icons are 20 units. Portfolio is the widest primary action and alone carries an external arrow.

Portfolio gradients run #8b3cf0→#5b21b6; LinkedIn #0a66c2→#084f97 with the white [in] silhouette; Credly #ff9b36→#f27616 with #2f1705 ink and an original certification emblem; Contact #047857→#065f46 with a white envelope. White text and icons serve the violet, blue and emerald variants. These opaque surfaces work in either host theme without separate variants. The globe, certification and email icons are authored vectors. LinkedIn branding reference: https://brand.linkedin.com/in-logo .

Native anchors preserve the same Portfolio, LinkedIn, Credly and email destinations and provide keyboard focus/click behavior. Descriptive image alt text supplies each link's accessible name. The row wraps at ordinary whitespace without a fixed-width table, script, remote font, custom hover state or unsupported page CSS. All README content below the header is unchanged by this navigation refinement.


### Typewriter introduction

A transparent 420×44 SVG below the native name cycles through AI-assisted Development, Full-stack Developer, MERN Stack Developer and Software Engineer over 24 seconds (six seconds each). Native role/employer text remains below it. Courier New/Courier monospace is 24 units at 700 weight; coral #bd3450 in light mode and #ff91a4 in dark mode follow the supplied typewriter reference. CSS clip-path steps reveal/delete glyphs and transform steps move the blinking cursor; no text geometry or page layout changes during playback. Each phrase types over 1.5 seconds, holds for three seconds, deletes over 1.02 seconds and pauses before the next phrase. A three-unit caret blinks once per second. CSS lives inside the SVG image, without JS, remote fonts or third-party typing services. A picture color-scheme source selects the variant. At reduced motion the animated groups hide and static AI-assisted Development appears. Accessible title/description and README alt text expose all four phrases without a live region. Only the name-to-role gap changes; all prior README content is preserved.
