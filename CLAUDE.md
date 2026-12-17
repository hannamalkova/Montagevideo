# Montagevideo: reels editing for @hanna_malkova

## Blog fonts (always use for every reel unless the user asks otherwise)
The user's fonts are the **Proxima Nova** family (she supplied the TTFs; they are licensed,
so they live in `remotion/public/fonts/` and are NOT committed; if they are missing, ask her for them):
`ProximaNovaT-Thin.ttf` (250), `ProximaNova-Regular.ttf` (400), `ProximaNova-Bold.ttf` (700),
`ProximaNovaCond-Thin.ttf` (250), `ProximaNovaCond-Bold.ttf` (700). All cover Ukrainian Cyrillic.
- Load them in Remotion with `import './fonts';` (remotion/src/fonts.js), then
  `fontFamily: 'Proxima Nova'` or `'Proxima Nova Condensed'` with the weights above.
- Captions: white, lowercase as written, soft dark shadow for readability.
- She likes captions placed so they never cover faces; subtitles one word at a time, bold.
- Do not replace with the reference video's font; references define layout/timing only.
- (Older reels used Montserrat; do not use it for new work.)

## Workflow
- Sources come from Google Drive folder **Video** (id `1iUxHWeaCQJ4O0a0C2VgbufIMNa5OzPv7`);
  the user shares it by link, download via `drive.usercontent.google.com/download?id=…&confirm=t`.
  Remind the user to close link access afterwards.
- Footage is iPhone 4K HEVC 60 fps portrait; work in 1080×1920 @ 30 fps.
- Do not stabilise footage unless asked (user disliked the result once).
- Colour: keep skin tones natural; warmth only in shadows/highlights (see `remotion/src/ranok.jsx`).
- Sound effects must have energy in 150 Hz–3 kHz so they are audible on phone speakers.
- Don't guess who is in the frame; the user has four sons (no daughter).
- Remotion compositions live in `remotion/src/*.jsx`; render with
  `--public-dir=$PWD/remotion/public --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`.
- Tools: `tools/upscale.py` (Real-ESRGAN), `tools/matte.py` (person matte, RVM),
  `tools/people_segments.py` + `tools/cut_people.py` (auto-cut where people are in frame),
  `tools/boom.py` (phone-audible boom SFX), `tools/lockshot.py` (tripod stabiliser).
