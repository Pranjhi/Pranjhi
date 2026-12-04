---
name: Pranjhi Singh — GitHub profile
description: A personal engineering notebook with native text, real project evidence and a static original motto.
colors:
  panel: "#181724"
  lavender: "#f4f2ff"
  violet: "#b39aff"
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
rounded:
  intro: "8px"
components:
  intro:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.lavender}"
    rounded: "{rounded.intro}"
    width: "980px"
    height: "205px"
  intro-mobile:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.lavender}"
    rounded: "{rounded.intro}"
    width: "600px"
    height: "195px"
  project-image:
    width: "420px"
---

## Overview

**Creative North Star: "A personal engineering notebook"**

Pranjhi's name, role and contact links lead as left-aligned native text. A static two-line motto, “Building useful things. Learning what comes next.”, brings her earlier original footer voice into the introduction. Individual project entries give each application room for its own image, explanation and links.

The user requested a further attempt with more originality after finding the earlier reference-inspired arrangement too close to [sharma-prawal](https://github.com/sharma-prawal). This is a bounded refinement within the established palette, with a more personal reading structure. The reference is historical context, not the current layout contract.

**Key characteristics:** selectable identity text, restrained static artwork, individual project stories, linked evidence and visible experience. GitHub owns the page typography, links, focus states and themes; the repository supplies Markdown and self-contained images.

## Colors

The introduction uses the existing graphite panel, pale lavender first line and violet second line. The broader identity retains violet/cyan activity artwork, but cyan is not used in this introduction pair. Frontmatter tokens describe the current intro generator; the existing activity palette remains separately defined in `scripts/update_activity.py`.

**The Native Host Rule.** Artwork has its own readable canvas in either GitHub theme. Host text and interaction colors remain GitHub's responsibility.

## Typography

The SVG motto uses Arial/Helvetica/sans-serif. Desktop first/second lines are 51/37 units; mobile uses 39/29. These are intrinsic SVG user units, scaling with the image rather than guaranteed rendered CSS sizes. Identity, employment, project descriptions and links remain native text. Heading levels and typography inherit GitHub's renderer.

## Layout

The path is name and role, contact links, motto, factual introduction, Engineering at work, Things I’ve made, external contribution, tools, credentials, recognition, activity and education/perspective. There are no emoji headings, name banner, rotating role, colored contact badges, summary metrics table or project grid in the current README.

`scripts/build_profile_header.py` writes only `intro.svg` and `intro-mobile.svg`. Their canvases are 980 × 205 and 600 × 195, with left insets of 44 and 32 units. Both lines have a 56-unit baseline separation. `<picture>` selects the mobile image at a viewport maximum of 600px; the image is rendered at 100% document width and scales with its host.

Each of the five projects is an individual H3 section with a linked image requesting width 420, followed by a full-width native description, action links and technology line. GitHub's image constraints cap the image to available space on narrower displays. This vertical flow gives text more room and costs more scrolling than the previous grid. Freewrite is separate native text under “Contributing beyond my own projects”, explicitly submitted for upstream review.

The tool inventory remains a native table. Credentials and recognition remain lists; supplementary learning and the calendar use disclosures. Two existing activity cards request 400px widths, while language/snake/calendar graphics scale to the document. The year calendar remains an overview on phones. Local preview measurements are approximations; GitHub controls final sanitization, image sizing, caching and rendering.

## Elevation & Depth

The introduction is a flat graphite field with no gradient, shadow, border or animated depth. Existing activity graphics retain their established treatment. There is no custom host-page elevation system.

## Shapes

The intro pair has an 8-unit corner radius and plain text geometry. Real screenshots retain their existing content and native image presentation. Current layout has no custom badge, chip or project-card silhouette.

## Components

- **Native identity and contacts:** left-aligned H1, engineering role and four text links. Interaction states are GitHub's native link behavior.
- **Static introduction:** the original two-line motto on graphite, in desktop/mobile SVG variants. It has a descriptive SVG title and README alt text; it does not animate.
- **Project entries:** five independent H3 sections, each with a 420px requested image width and full-width text. Source, live preview, labelled sample catalog and technical notes retain their accurate distinctions.
- **External contribution:** a separate Freewrite paragraph links the open PR and upstream project, describing the conversation-ID fix as submitted for review. It does not imply application ownership, merge or upstream deployment.
- **Credentials and recognition:** native links preserve the distinction between exam credentials, course completions and professional honours. These are separate from GitHub-native achievements.
- **Activity:** existing data generator and graphics are untouched. Snapshot dates and stale-on-refresh-failure behavior remain visible. Repository language bytes are not proficiency ratings.

**The Evidence Rule.** Preserve authentic sources and distinguish owned applications, external contributions, public source, technical notes, credentials and recognition.

## Do's and Don'ts

- Do regenerate the two introduction SVGs with `scripts/build_profile_header.py` and commit source plus outputs.
- Do keep identity, contacts and factual descriptions in native selectable text.
- Do preserve the five real screenshots, honest demo limitations and unchanged activity pipeline.
- Do treat the previous eight banner/role/badge SVGs as retained historical assets, unused by the README.
- Don't copy the reference profile's arrangement, wording, assets or personal facts.
- Don't restore the previous grid, rotating role or colored contact badges as current components.
- Don't invent metrics, credentials, GitHub awards, upstream acceptance or control over the GitHub renderer.
