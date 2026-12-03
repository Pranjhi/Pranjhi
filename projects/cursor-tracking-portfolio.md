# Cursor-Tracking Portfolio

A personal portfolio that pairs my engineering work and credentials with a cursor-responsive portrait.

## Interaction

The portrait follows pointer movement by selecting from 64 preloaded directional frames. A separate neutral portrait handles the resting pose. Canvas 2D rendering, frame decoding with `createImageBitmap`, angle interpolation, and elapsed-time smoothing support the interaction.

The implementation listens for pointer movement, handles the cursor crossing the neutral face area, observes visibility and size changes, and releases decoded images and listeners on cleanup. Reduced-motion preferences, coarse-pointer devices, manual motion pause, or loading failures use the static portrait fallback.

## Portfolio experience

The surrounding interface presents project work, professional experience, credentials, and recognition. React and TypeScript structure the components; GSAP supports the animated interface. The project includes motion-pause and reduced-motion utilities.

**Stack:** React · TypeScript · Canvas 2D · Pointer Events · GSAP · Vite/vinext

## Availability

This overview reflects my local project source. A public source repository and deployed demo URL have not yet been confirmed.

[Request a walkthrough](mailto:pranjhisingh2208@gmail.com?subject=Cursor-tracking%20portfolio%20walkthrough) · [Back to profile](../README.md)
