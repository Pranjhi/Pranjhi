---
name: Pranjhi Singh — GitHub profile
description: Compact native GitHub reading with original graphite, violet and cyan artwork and linked evidence.
colors:
  violet: "#b39aff"
  cyan: "#86e5e9"
  graphite-start: "#1e1b30"
  panel: "#181724"
  graphite-end: "#11121d"
  heading: "#f5f6fa"
  lavender: "#f4f2ff"
  muted: "#b6b3ce"
  chip: "#292638"
  diagram-border: "#665b83"
  badge-label: "#444b55"
  linkedin: "#0969b5"
  portfolio: "#4e478c"
  credly: "#a84400"
  email: "#b82e3b"
  white: "#ffffff"
typography:
  banner-name:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "58px"
    fontWeight: 700
  banner-name-mobile:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "48px"
    fontWeight: 700
  banner-subtitle:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "20px"
  banner-subtitle-mobile:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "21px"
  role:
    fontFamily: "Consolas, monospace"
    fontSize: "22px"
    fontWeight: 600
  role-mobile:
    fontFamily: "Consolas, monospace"
    fontSize: "28px"
    fontWeight: 600
  badge:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "11px"
    fontWeight: 700
    letterSpacing: "1px"
rounded:
  banner: "10px"
  strip: "6px"
  diagram: "4px"
  badge: "3px"
components:
  banner:
    textColor: "{colors.heading}"
    rounded: "{rounded.banner}"
    width: "980px"
    height: "238px"
  banner-mobile:
    textColor: "{colors.heading}"
    rounded: "{rounded.banner}"
    width: "600px"
    height: "260px"
  role-strip:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.violet}"
    typography: "{typography.role}"
    rounded: "{rounded.strip}"
    width: "680px"
    height: "52px"
  role-strip-mobile:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.violet}"
    typography: "{typography.role-mobile}"
    rounded: "{rounded.strip}"
    width: "600px"
    height: "76px"
  contact-badge:
    backgroundColor: "{colors.badge-label}"
    textColor: "{colors.white}"
    typography: "{typography.badge}"
    rounded: "{rounded.badge}"
    width: "210px"
    height: "30px"
---

## Overview

**Creative North Star: "A compact engineering portfolio"**

A small original name banner and rotating role strip establish Pranjhi Singh's graphite, violet and cyan identity. Native text introduces experience, followed by real project images and concise linked evidence. The reference profile [sharma-prawal](https://github.com/sharma-prawal) inspired the professional hierarchy and two-column project arrangement; the user explicitly requested inspiration only.

GitHub supplies body typography, headings, links, tables, disclosures, focus states and page themes. The repository supplies Markdown and self-contained artwork, without a custom host stylesheet.

**Key characteristics:** compact reading, original local SVGs, real screenshots, visible experience and factual evidence.

## Colors

The banner moves from graphite-start through panel to graphite-end. Violet carries the role strip; cyan marks the desktop interface/API/data diagram. Muted lavender supports subtitles, and pale heading text supplies the name. Four contact badges pair a shared grey label with their own action color. These are artwork colors, not prescriptions for GitHub's page.

`scripts/build_profile_header.py` is the current artwork source. Existing activity assets keep the independent palette in `scripts/update_activity.py`.

**The Native Host Rule.** Keep each SVG legible on its own canvas in either GitHub theme. GitHub controls surrounding colors and interaction styling.

## Typography

Banner text uses Arial/Helvetica/sans-serif; roles use Consolas/monospace. Sizes in the frontmatter are SVG user units at intrinsic size and scale with image width. The desktop name is 58 units and mobile name 48; role sizes are 22 and 28. Contact badges use 11-unit uppercase labels. Native README text repeats the factual identity and role information and supplies selectable descriptions and evidence links.

## Layout

The reading path is banner, roles, four contact links, introduction, experience, selected projects, skills, certifications, honours, GitHub activity and education/contact. The header generator writes eight SVGs: a desktop/mobile banner pair, a desktop/mobile role pair and four contact badges.

The banner uses 980 × 238 and 600 × 260 canvases. The role strip uses 680 × 52 and 600 × 76; `<picture>` selects mobile variants at a viewport maximum of 600px. The four 210 × 30 contact links wrap naturally. Banner left insets are 40 units on desktop and 34 on mobile, with 10-unit gaps between qualification chips.

Projects use three rows of two top-aligned 50% table cells: five actual applications and one explicitly external Freewrite contribution. The table remains two columns on mobile; smaller images and wrapped descriptions are a readability tradeoff. No custom mobile stacking is promised. Certificates and honours use native lists, and supplementary learning/calendar content uses native disclosures. Two activity cards are rendered at 400px widths; the language and snake artwork scale to the document width. The year calendar remains an overview on phones.

The local preview is an approximation. Final GitHub Markdown, sanitization, image proxies, caching and SVG animation behavior are controlled by GitHub.

## Elevation & Depth

Artwork stays flat. The banner uses a horizontal three-stop graphite gradient; darker diagram boxes and a thin muted outline establish grouping. There are no authored drop shadows, glass effects or host-page elevation rules.

## Shapes

The banner has a 10-unit corner radius; the role strip and qualification chips use 6, diagram boxes 4, and contact badges 3. The desktop engineering diagram is three linked rectangular labels. Project screenshots retain their original image content within GitHub's native table geometry.

## Components

- **Name banner:** Pranjhi Singh, engineering subtitle and four factual qualification chips. The desktop diagram links INTERFACE, API and DATA; mobile omits it and splits the subtitle.
- **Role strip:** three roles rotate every five seconds in a 15-second step cycle. Reduced-motion styles show the first role statically. The mobile employer role uses two lines. This is a role rotation, not a typing animation.
- **Contact badges:** original split-label SVGs for LinkedIn, portfolio, Credly and email, each wrapped in a native link. No custom hover or focus styles are shipped.
- **Project table:** five application screenshots with honest demo/source/technical-note labels; the sixth tile identifies an external contribution and links its PR/upstream. A local import-fixture screenshot illustrates the seven-line conversation-ID fix; it does not establish ownership of Freewrite or a merged contribution.
- **Credentials and honours:** compact native text links to Credly or existing scans. Anthropic course completions remain distinct from exam credentials. Professional honours and problem-solving evidence remain separate from GitHub-native achievement badges.
- **Activity:** existing statistics, byte-based language shares, contribution snake and calendar are unchanged. Snapshot dates and stale-on-refresh-failure behavior stay visible; bytes are not skill ratings.

**The Evidence Rule.** Keep authentic sources beside claims and distinguish public application source, technical notes, course completion, professional recognition and external contributions.

## Do's and Don'ts

- Do regenerate the eight header SVGs from `scripts/build_profile_header.py` and commit source plus output.
- Do keep experience, project descriptions, credential evidence and contact actions in native text.
- Do retain real screenshots and identify labelled sample catalogs, browser previews and local-only persistence honestly.
- Do preserve the existing activity pipeline and its last successful snapshot on failure.
- Don't copy reference identity assets, personal facts or wording.
- Don't restore the archived full-width PRANJHI.EXE showcase as the current design system.
- Don't invent metrics, credentials, native GitHub awards, merged PRs or responsive behavior that the README cannot implement.
