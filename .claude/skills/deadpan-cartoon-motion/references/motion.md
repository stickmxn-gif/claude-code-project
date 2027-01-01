# Motion

All functions are in `motion.js`. `t` is seconds inside the cut, `D` its length, `G` seconds from the start of the film, `AM` voice level 0–1.

## Timing

| Action | Duration |
| --- | --- |
| Wind-up | 0.10–0.20 s |
| Fast move | 0.12–0.20 s |
| Overshoot and settle | 0.15–0.25 s |
| Glance | 0.12–0.16 s |
| Blink | 0.17 s |
| Held face after a punchline | 0.6–1.2 s |

Eyes move first, then head, then body. Ears, hair and sleeves arrive last.

## Pose keys

```js
const P = kf(t, [
  [0,   {lean:2}],
  [.3,  {lean:-8, sq:1.04}, .2, 's'],   // wind-up
  [.46, {lean:14, sq:.96}, .14],        // strike, overshoots by default
  [.7,  {lean:0, sq:1}, .2]
]);
const E = ke(t, [[0,'sleepy'], [.4,'shock',{nb:1}]]);
CH('lead', x, y, scale, P, E);
```

Each key is `[time reached, pose, duration, ease]`. Poses add up, so list only what changes. Ease: `b` overshoot (default), `s` smooth, `e` springy.

Pose fields: `lean tilt turn(-1..1) nod dx dy sq(squash) hL hR` (wrist targets) `HL HR` (`open point fist thumb relax`) `fL fR` (feet) `back noleg hold top`.
Face fields: `lu` lids, `ps` pupil size, `px py` gaze, `bi bo` brows, `m` mouth, `mo` mouth opening, `nb` no blinking.

## Joints
- Move wrists and feet, and let the two-bone solver place elbows and knees.
- Elbows point down and out. If one flips in the middle of a move, fix its side with `eL` or `eR` (1 or -1).
- A planted foot does not slide. Use `walk(phase)` toward or away from camera and `side(phase)` across it, then fade the strength to 0 to stop.
- Breathing, blinking and hair sway run by themselves. `still:1` calms them for a deadpan hold.

## Camera
`scene({K:{x,y,z,r}, bg, c, over, front, blur, cm, gr})`

- `bg` and `c` are the set and the figures standing in it. `over` is close-up layer, `front` is blurred foreground.
- With `blur`, the set moves at half the camera's rate and the foreground at 1.5, which gives depth.
- Combine with `addK(...)`: slow push `z:lp(1,1.12,t/D)`, punch `z:lp(1,1.18,bk(t,a,.25))`, impact `shk(t,a,20)`, whip pan `whip(t)`.
- Keep `z` at 1 or above, so edges stay hidden.
- For real travel through the street, set `CZ` at the top of the cut: positive goes forward, negative back. Place others with `at(kind, X, Z, size, pose, face)`.

## Scenery
Give every set two or three living things at different speeds: curtains, plants, clouds, steam, flags, a clock, a flickering lamp, passers-by, floating dust. Keep them small and slow, and below the character in contrast.

## Effects
`mk` pop-up mark, `star` impact lines, `puff` dust, `SPD` speed lines, `flash`, `rise` colour being drained upward, `conf` confetti. One or two per cut. An effect lands on the hit frame, never before.

To drain a colour from the world, pass `STREET({g: z => value})`, so near and far trees change at different times.

## Voice
Measure voice level once per frame (RMS, scaled 0–1, quiet parts set to 0), save it as `amp.json` beside the scenes file, and use `{m: AM>.1 ? 'talk' : 'flat', mo: AM}` for the speaker.

## When it looks wrong

| Problem | Fix |
| --- | --- |
| Stiff | add a wind-up, and offset eyes, head and hands by 2–3 frames |
| Floaty | shorten the fast move, and add squash on landing |
| Busy | freeze the lead, and let only one thing react |
| Jerky limb | fix the elbow side, or move the wrist target along a wider arc |
| Flat | blur the set, add a front layer, or dolly with `CZ` |
| Joke missed | hold the face longer, and cut the music |
