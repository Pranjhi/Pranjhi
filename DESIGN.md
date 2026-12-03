---
name: PRANJHI.EXE
description: Building Beyond Code — an authored SVG identity within a native GitHub profile.
colors:
  violet: "#b39aff"
  cyan: "#86e5e9"
  graphite: "#101019"
  panel: "#181724"
  border: "#363348"
  lavender: "#f4f2ff"
  muted: "#b6b3ce"
typography:
  artwork-body:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "20px"
    fontWeight: 400
  artwork-code:
    fontFamily: "ui-monospace, Consolas, monospace"
    fontSize: "13px"
    fontWeight: 400
rounded:
  artwork: "18px"
  inset: "12px"
components:
  artwork-panel:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.lavender}"
    rounded: "{rounded.artwork}"
---

## Overview

**Creative North Star: "PRANJHI.EXE — Building Beyond Code"**

Midnight graphite artwork, electric violet, soft cyan and lavender establish an engineering workspace. Custom geometric lettering and a terminal illustration introduce the identity; real application screenshots and credential evidence supply the substance.

GitHub owns the surrounding page. Markdown headings, links, disclosures, code spans and body typography retain GitHub's native styling in either theme. This repository supplies images, not a custom page stylesheet or JavaScript application.

**Key Characteristics:**
- Authored vector wordmark and terminal illustration.
- Responsive desktop and mobile artwork.
- Real screenshots, linked evidence and restrained motion.
- Native Markdown navigation and readable factual copy.

## Colors

Violet carries the wordmark suffix, secondary emphasis and activity values. Cyan highlights engineering details and alternate document glyphs. Lavender and muted text sit on graphite panels. `scripts/build_brand.py` is the source for branded artwork; `scripts/update_activity.py` provides the matching dark activity palette and a separate light variant.

**The Native Host Rule.** Artwork may carry its own dark canvas; it must not imply control over GitHub's background, link colors or typography.

## Typography

The hero wordmark is stroked vector geometry, not a downloaded font. SVG text uses system Arial/Helvetica and monospace fallbacks. Desktop credential titles use 36 SVG units, mobile titles use 32; those units scale with the image rather than matching CSS pixels on every screen. Native Markdown supplies accessible text and verification links alongside artwork.

## Layout

The README is one vertical reading path: introduction, background, five projects, stack, credentials, achievements, activity and contact. Projects are full-width real screenshots with native headings, descriptions and links beneath.

Artwork uses a 980-unit desktop canvas and a 600-unit mobile canvas, selected by `<picture>` at a 600px viewport breakpoint. The stack changes from two columns to one. Credentials move their icon and metadata for portrait reading. GitHub statistics use 440-unit cards; the calendar remains a year overview and becomes small on phones. The preview's 1012px wrapper and CSS are local approximations, not shipped README styling.

## Elevation & Depth

Self-contained SVGs use a restrained diagonal surface gradient, a one-unit gradient perimeter and darker terminal insets. They suggest glass through tone and borders, without actual backdrop blur, external filters or a host-page shadow system.

## Shapes

Outer artwork has gently curved corners; terminal windows and stack tiles use the inset radius. Document glyphs share simple outlined geometry. Credential cards have no decorative category labels above their titles; verification status belongs in evidence links and descriptive text.

## Components

- **Hero:** geometric PRANJHI.EXE lettering, tagline, experience statement and illustrative code window. Separate portrait composition on mobile.
- **Role strip:** a local SVG typing cycle with three roles over 15 seconds. Reduced-motion styles retain a static first role. The native role subtitle remains visible independently.
- **Stack:** six categories with a shared authored icon family; a native disclosure repeats the full list.
- **Credentials and achievements:** document glyph, title and factual metadata. Linked cards lead to scans or Credly; recognition graphics are portfolio artwork, not GitHub-native badges.
- **Activity:** real public repository statistics, byte-based language shares and authenticated contribution data. A disclosure contains the animated contribution snake.
- **Footer:** two lines of brand copy with a small wordmark, using the same artwork surface.

**The Evidence Rule.** Presentation graphics must link to authentic evidence where available; no seal or card represents a credential beyond the underlying source.

## Do's and Don'ts

- Do preserve real project screenshots and the distinction between public source and technical notes.
- Do regenerate artwork from its Python source and retain mobile variants.
- Do keep links, section headings and factual descriptions in native Markdown.
- Do retain the latest successful activity snapshot when refresh fails.
- Don't add custom README CSS, JavaScript or external font dependencies.
- Don't turn language byte shares into proficiency or invent activity, metrics or credentials.
- Don't add decorative labels above credential titles or portray professional recognition as GitHub-awarded badges.
