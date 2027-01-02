# claude-code-project

Short-form comedy cartoon "ลาออกพรุ่งนี้", starring พี่นิ่ง.

- `videos/` finished episodes (`phi-ning-ep07-2d.mp4` is the animated 2D EP.7) and the EP.7 2D animatic
- `boards/` storyboards
- `covers/` episode covers
- `profile/` channel profile pictures
- `concept/` channel concept, EP.8 story and next ideas
- `prompts/` story-writing prompt
- `skills/` the motion and style skill as a zip (unpacked in `.claude/skills/`)
- `source/` scripts, drawings, voice takes and sound mixing, one folder per episode

## Source notes

- EP.1–3 are 2D SVG, EP.4–7 are three.js, and `source/ep07-2d` redraws EP.7 in 2D.
- Rendering uses Node with Playwright, ffmpeg, and Python with numpy and Pillow. Fonts are in `source/fnt`.
- The scripts were written in a working folder where episodes sit side by side as `e3`, `e4`, … `e8`, and some paths still point there.
- Mixed audio (`.wav`) and `voice.npy` are not stored. The voice takes (`.mp3`) are.
- Voice generation calls ElevenLabs. No key is stored here.

EP.7 2D, from its folder: `python3 patch.py` builds the drawing kit, `node ren.cjs 0 2314 out.mp4` renders the picture, `source/ep07/mix2.py` makes the sound.
