# Spider Buddy

A desktop reminder companion that turns a scheduled reminder into a character-driven interaction.

## Reminder experience

A rigged character enters the screen, raises its wrist, and launches a projectile. Its impact starts a procedural web effect before a separate reminder card appears. The card supports Join, Snooze, and Dismiss. Snooze offers 5, 10, or 15 minutes; the join action validates an HTTPS destination before opening it.

The dashboard supports reminder creation, editing, and deletion. Reminders queue rather than overlapping. System-tray controls, pause and Do Not Disturb, and a global dismissal shortcut support the desktop workflow.

## Rendering and architecture

Electron hosts separate dashboard, character, web, and card windows. Three.js renders the rigged character, while procedural WebGL geometry builds the web effect. Native overlay positioning follows the selected display. Quality, density, sound, and reduced-motion settings allow the experience to be adjusted.

**Stack:** Electron · React · TypeScript · Three.js · WebGL · Vite

## Availability

This overview reflects my local project source. The application requires a graphical desktop; a browser preview cannot reproduce the native overlays or reminder scheduler. [Open the deployed web preview](https://spider-buddy.vercel.app). A public source repository and downloadable desktop release have not yet been confirmed. Character-asset redistribution rights should be reviewed before publishing those assets.

[Request a walkthrough](mailto:pranjhisingh2208@gmail.com?subject=Spider%20Buddy%20walkthrough) · [Back to profile](../README.md)
