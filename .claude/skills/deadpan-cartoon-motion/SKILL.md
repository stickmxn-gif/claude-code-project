---
name: deadpan-cartoon-motion
description: Style rules and a working SVG rig for deadpan 2D cartoon shorts, vertical 9:16, with thick brown outlines, big heads, half-lidded faces, painted blurred backgrounds and fast cuts. Use when asked to storyboard, draw, animate or render a comedy cartoon short in this style, to make characters, camera or scenery move, to fix stiff or jerky motion, or to make a matching cover.
---

# Deadpan cartoon motion

The joke is the gap between a mad story and a face that does not care. Everything around the lead overreacts; the lead barely moves, then holds.

## Order of work

1. Script, then wait for approval.
2. Storyboard: one still per cut with time, line, camera, action, face. Wait for approval.
3. Voice first. Cut times come from the real voice, never from a guess. Never speed the voice up; shorten pauses instead.
4. Animate, check a frame sheet, fix, then render in full.
5. Place sound effects on the frame where the action lands.
6. Cover and caption.

Read [references/style.md](references/style.md) before drawing or storyboarding, and [references/motion.md](references/motion.md) before animating.

## The look in short

- Outline: thick dark brown `#45210F`, never black. Only characters and props that act get an outline. Scenery has none.
- Characters: head 40–45% of height, small body, half-closed lids, tiny pupils. Flat colour plus one soft shade band.
- Leads are saturated. Extras are one cream-brown tone.
- Backgrounds are painted, textured and muted, and blurred in close-ups.
- One hero colour carries the story. Everything else stays quiet so its arrival or loss is felt.

## The motion in short

- A cut every 1.5–2.5 s. Alternate wide, close-up, and insert of a hand or object.
- Every cut moves on three layers: camera, character, scenery. None may be frozen.
- Every action has wind-up, fast move, overshoot, settle. Then hold the face.
- Camera moves need a cause. Shake only on impact or shouting.
- Mouths follow the voice level, and only for the character who is speaking.

## The kit

`assets/` holds a rig that draws each frame as SVG from time alone, so any frame can be rendered by itself.

| File | Holds |
| --- | --- |
| `rig.js` | characters, expressions, hands, two-bone arms and legs, blinking, breathing |
| `sets.js` | bedroom, kitchen, desk, party, street with real perspective, and props |
| `motion.js` | pose keys, easing, walk cycles, camera, shake, whip pan, effects |
| `filters.js` | paint texture, grain, colour grade |
| `example-scenes.js` | three working cuts to copy from |

Copy `example-scenes.js` into the project, edit `CUTS`, then:

```
node scripts/render.cjs scenes.js --sheet sheet.png 5
node scripts/render.cjs scenes.js out.mp4 voice-mix.wav
```

Needs Node with Playwright and Chromium, and ffmpeg. Look at the sheet before every full render: a full render takes several minutes per minute of film.

Design new characters by adding an entry to `LK` in `rig.js`. The bundled ones are placeholders; a new series should have its own lead. When the user supplies a reference clip, take its principles (line, framing, rhythm), not its characters or world.

## Before delivering

- Look at 5 frames from every cut, and 10 consecutive frames of the fastest moves. Elbows and knees must not flip between two frames.
- No cut-off torsos, sleeve ends or background edges inside the frame, at any camera position.
- Captions do not cover a face or a sign that matters.
- The film has the same length as the voice, with no frozen or black frames.
- The ending is hinted at in the first five seconds, and the cover does not give it away.
