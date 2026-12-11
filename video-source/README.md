# Film sources (not part of the website build)

Both site films are code-drawn (HTML canvas), rendered frame by frame, with the music track chosen by Anurag (BlueTreeAudio, "Technology Uplifting Background"). No AI voice, no stock footage. Home film uses 4.6 s to 34.6 s of the track; audit film uses 83.55 s to 123.55 s (quiet breakdown, then the lift lands on the step-3 scene). Both fade in 0.4 s and out 2 s, mixed with ffmpeg and loudnorm, video stream copied.

- `home.html` : homepage film (1080x1080, 30 s; scenes: leak, costs, system, real homepage demo from `site_composite.png`, No hype, free-audit button) -> `public/videos/system-hero.mp4`
- `audit.html` : free audit walkthrough (1280x720, 40 s) -> `public/videos/audit-explainer.mp4`
- `lib.js` : shared motion engine (easing, camera, grain, text reveals)
- `home_audio.py`, `audit_audio.py`, `mus.py` : music and sound effects (numpy/scipy/soundfile)
- `render.mjs` : `node render.mjs home.html 1080 1080 30 out.mp4` (Playwright + ffmpeg)
- `frames.mjs` : `node frames.mjs home.html 1080 1080 2 6 12` writes test PNGs

To rebuild: in a scratch folder, `npm i @fontsource/space-grotesk @fontsource/ibm-plex-mono`, copy these files next to `node_modules`, edit the timings in the HTML, render, then mux with the wav and loudnorm to -16 LUFS (see PROJECT_INSTRUCTIONS.md). Keep the web file near 2 MB.


Sound effects: only soft mouse clicks and scrolls, made by `sfx_clean.py` (times match the cursor clicks and page scrolls in the films). Final mix: music cut (volume 0.8) plus the effects stem at weight 1.7, then loudnorm -16 and alimiter. Keep it this minimal: more effects sounded cheap. `site_composite.png` is a capture of the live homepage proof band and case cards; recapture it if those sections change.
