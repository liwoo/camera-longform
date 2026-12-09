---
name: camera-longform
description: A fixed, step-by-step pipeline for long-form YouTube videos made from piece-to-camera footage (e.g. a DJI Osmo take at a desk) with motion graphics laid over the footage. It covers transcription, removing retakes, squeezing pauses to ~0.1 s, a graded frame-exact camera plate, A2UI-style graphics (full-width evidence pages with highlighter and slow pull-out, camera circle inset, side panels, architecture diagrams, dark code, charts, ledgers, alert tickets) in the "marked-up field notes" look, never more than 3 s of plain talking head, subtle synthesized SFX with no music in the body, a cold-open hook mashup over a trap beat with a "15 minutes earlier…" rewind card, crash-proof chunked rendering, a frame-exact join, subtitles, chapters and YouTube copy. Use this EVERY time the user wants a long-form or deep-dive video from camera footage: "here's the raw footage for the long-form", "make the long-form for <topic>", "overlay motion graphics / architecture / code on my footage", "do it like the agent drift video", "new deep dive", "long-form v2 / re-cut / remix the audio / new hook". Also for any revision of a video built this way (restyle, re-mix, re-hook, re-render a section). Not for audio-only verticals (evidence-explainer) or stage talks / conversation cuts / Shorts (talk-video-pipeline).
---

# Camera long-form (the agent-drift v3.3 recipe)

One raw piece-to-camera take becomes a ~15 min 1080p long-form. Graphics carry the explanation and the face carries the trust. The same steps run in the same order every time, because each step's output is the input the next step checks against. The reference build is agent drift v3.3 (Dec 2026, a 16-minute deep dive on AI agent drift). Its timeline is `assets/examples/agent-drift/build.py`, and its YouTube copy sits next to it.

```
raw.MP4 ─1 prep─> words.json ─2 takes─> segs.json ─3 cut─> edl.json + voice_cut.wav ─> vw.json (THE clock)
        ─4 plate─> camera_plate.mp4         5 sources ─> shots/ logos/
        6 storyboard build.py ─> lf3.json + sfx.json ─7 stills review─> 8 mix ─> mix.wav
        9 hook ─> hook.json + hook_mix.wav ─10 render chunks─> 11 assemble + verify ─> 12 srt, copy, deliver
```

**Local defaults first:** if `local.md` exists next to this file, read it before step 0. It holds this machine's footage folder, colour grade (LUT), music library, branding and any standing preferences, and it overrides the generic defaults here. It's git-ignored.

Scripts are in `~/.claude/skills/camera-longform/scripts/` (call them by absolute path, written `$CL/` below). Run them from the project dir (`.context/<slug>/`). Long steps (whisper, renders) go in the **background**.

## 0. Setup

- **Disk first.** Check with `df -h /`. A long-form needs about 25 GB free (camera plate, render chunks, Remotion temp). If space is low, clear only rebuildable caches you can name (`go clean -cache`, `npm cache clean --force`). Never delete his files.
- **Footage:** find the raw take (`local.md` says where footage lives). Probe it with ffprobe: fps (often 24000/1001), resolution and transfer. HLG or log footage needs a LUT to Rec.709; pass it to `cam_plate.py` or set `CL_LUT`.
- **Scaffold:** `$CL/new_longform.sh .context/<slug>`. This creates the engine in `remotion/`, with node_modules shared from `~/.cache/camera-longform-engine` (installed on first use). It also creates the `build.py` template, `hook_picks.json`, `shoot_jobs.json`, `audio/`, `out/chunks/` and `preview/`.
- **Earlier versions:** if a base long-form or an earlier version exists (another workspace's `.context/`), reuse its transcript, take list, shots and logos rather than redoing them.

## 1. Prep: audio, speech gate, raw transcript

`$CL/prep.sh RAW.MP4 "vocab: product names, acronyms said in the video"` (background, about 10 min for 30 min of footage).

- **Outputs:**
  - `src48.wav`: the cut source.
  - `rms10ms.npy`: dB per 10 ms, used to find speech.
  - `transcript_words.json` and `words.json`: whisper.cpp medium.en with `-ml 1 -sow`, so word timestamps.
  - `raw_readable.txt`: one sentence per line with raw seconds.
- **The vocab prompt matters.** Whisper turns "span" into "spam" and "Claude" into "Claw" without it.

## 2. Takes: what the speaker meant to say, once

Read `raw_readable.txt` end to end. Piece-to-camera takes are full of retakes: a false start, a stop, then the same line again.

- Keep the **last clean take** of each line.
- Drop warm-ups, "let me redo that" and dead air.
- **Keep asides and speculative beats.** Hedge them on screen rather than cutting them (e.g. the "I think I'm drifting" aside got a DRIFT DETECTED pop).
- Look up any window with `python3 $CL/tx.py raw A B`. When unsure whether a phrase is a retake, cut a snippet from `src48.wav` and whisper it.
- Write `segs.json` as `[[a, b], …]` in raw seconds, with edges on word boundaries.
- Ask the user only if a cut changes meaning, e.g. two different versions of a claim.

## 3. Cut: squeeze the pauses, then re-transcribe the cut

```
python3 $CL/cut.py            # takes -> edl.json (pauses >= 0.13 s cut to ~0.1 s, blips < 0.12 s dropped, frame-snapped) + owords.json
python3 $CL/audio_cut.py      # edl -> voice_cut.wav (4 ms fades at every join)
$CL/transcribe_cut.sh "same vocab prompt"   # background -> vw.json + vw_lines.txt  (OUTPUT seconds)
```

`vw.json` is the clock for everything after this point. Graphics, SFX, the hook and the subtitles all anchor to it. **Verify the seams before moving on.** Read `vw_lines.txt` against `raw_readable.txt` and look for:
- a doubled word ("First First")
- a lost word (a take edge clipped "meander")
- a stammer that survived

Fix it in `segs.json`, then re-run step 3 and check again. Use `python3 $CL/tx.py out A:B` to map output time back to raw time. If a word tail is clipped, extend that take's end by 0.2–0.5 s; the speech gate re-trims the silence anyway. The drift build went through 3 passes.

## 4. Camera plate

`python3 $CL/cam_plate.py RAW.MP4 [LUT]` grades and cuts the footage frame-exact (one ffmpeg per take, 3 in parallel) into `remotion/public/camera_plate.mp4`.

- It prints `frame mismatches: []`. The total must equal `edl.json` frames; if it doesn't, nothing downstream will line up.
- Files in `public/` must be real files. **Remotion's bundler does not follow symlinks** (404 on render); use `cp -c` for an APFS clone.

## 5. Sources: evidence, logos, cover

Every factual claim shown on screen needs a real page behind it.

- **Evidence:** list the pages in `shoot_jobs.json`, using `assets/examples/agent-drift/shoot_jobs.json` as the model. Shoot desktop pages at `w 1440, h 810, mobile false`; the engine scales a 2880×1620 shot to full width. Put the exact sentence to highlight in `targets` and set `frac` to 0.42. Use the `js` field to strip sticky headers and cookie banners.
- **Shooting:** `node $CL/shoot.mjs shoot_jobs.json remotion/public/shots` writes `<id>.png` plus target rects to `shots.json`.
- **When the scroll fails** (lazy pages like Futurism, an empty highlight): `node $CL/shoot_clip.mjs shoot_jobs.json <id> [<id>…]`.
- **Paywalled or blocking pages:** drop them and say so. Never invent a page.
- **Something said on camera but with no source** (e.g. "the BBC covered it"): show it neutrally ("+ more outlets"), not as evidence.
- **Logos and the cover image** go in `remotion/public/logos/<id>.png`, with `[w, h]` entered in `remotion/src/logos.json`. The cover image is `cover.img` in that same folder.
- **Illustrative data** (example ledgers, refund rows) is labelled `· illustration` in the kicker.

## 6. Storyboard: `build.py`

Edit `build.py`, starting from the template; copy patterns from `assets/examples/agent-drift/build.py`. Read `references/scenes.md` for every scene type and its fields, and `references/design.md` for the look. Then run `python3 build.py`.

**Structure (Golden Format):**
- **Intro:** evidence for the hook claim within the first seconds, then the topic sting.
- **The plan:** a `contents` card with 3 moves, the gem last and marked "the gem".
- **Why it matters:** diagrams, code and charts.
- **Each act:** a `card` ("Move N of 3"), then its explanation.
- **Ending:** recap, then a CTA ("How are you …?"), then the handwritten sign-off.

**Rules the build enforces or you check:**
- **Anchor every beat to the spoken word:** `a('word', approx_t)` finds the word in `vw.json`. If the anchor isn't found, re-anchor to a nearby word; never hard-code a guess.
- **Never more than 3 s of plain talking head.** `finalize()` prints `PLAIN-FACE GAPS` and `OVERLAPS`, and both must be `[]`. Fill gaps with a `pop` (a handwritten aside on the footage), a `side` panel or a scene. Plain face in the drift build: 51.7 s of 944 s.
- **Camera modes follow from the scenes:**
  - `full` when nothing is on screen
  - `side` (split) for side panels
  - `circle` (370 px, bottom-right) under full-frame graphics
  - `fullc` under act cards
- **Keep everything clear of the camera circle:** nothing important in the bottom-right box (x > 1480, y > 640).
- **Code panes are dark mode;** everything else is paper.
- **Diagrams** use connectors that draw on, packets that travel, `states` badges for when things go wrong, and `counters`. This animated architecture is the core of the format, not decoration.
- **`mom()` ticks and crosses** sit above the circle: a cross plays reject, and a tick plays ching only when money or a transaction succeeds (otherwise `sfx='chime'`).

## 7. Stills review (before any audio or render)

```
cd remotion && npx tsc --noEmit -p . && node stills.mjs ../preview/s1 <t1> <t2> …   # COMP=Hook for the hook
cd .. && python3 $CL/sheet.py preview/s1 preview/sheet_s1.jpg     # then Read the sheet
```

- **When to shoot stills:** at the moment each graphic has finished animating (`from` + 1.5–2 s, or just after its last `at`), at least one per scene type, plus frame 0.
- **What to look for:**
  - text or graphics under the camera circle
  - empty panels; a side panel's lines appear on their `at`, so check after them
  - a note colliding with a heading
  - an emoji that slipped through (`clean()` strips them; the hand layer carries the tone)
  - frame 0 not being the finished cover
- Fix, re-shoot only the changed times, and repeat until a sheet is clean.

## 8. Mix

`python3 $CL/mix.py [<opening bed>.mp3]` produces `remotion/public/audio/mix.wav` at −14 LUFS.

- **Voice:** bass-warm EQ plus a compressor.
- **Music:** **none in the body**, only a faint optional bed under the first ~12 s, about 12 dB under the voice.
- **SFX:** the subtle synthesized set placed by `sfx.json`. Levels and the reasoning behind them are in `references/sound.md`.
- The mix doesn't need the render, and a later audio-only change just re-muxes (see Revisions).

## 9. Cold-open hook

Pick 4–6 lines from the **end** of the video, where the speaker makes the promise and the payoff:
- the boss asking "how did you even design this?"
- "this is what sets you apart"
- "drift will happen"
- the gem's alert line

The first clip should be a strong face line. It shows full-frame with a 3-word headline (`^^word^^` gets the highlighter underline), because recap slides make a weak first frame.

Write the clips into `hook_picks.json` as `[[a, b], …]` in output seconds (rough edges are fine; they snap to silence). Then run `python3 $CL/hook_build.py`. It writes `remotion/src/hook.json`, `audio/trap.wav` and `hook_mix.wav`:
- the synthesized trap beat sits ~7 dB under the voice, ducks, and tape-stops into the card
- whooshes between clips, then a riser and rewind chirps
- the card reads "<N> minutes earlier…" (rounded down)
- the result is −14 LUFS

**Check it by ear-proxy.** Whisper the hook mix: every line must read clean, especially the last word before the riser (the riser once masked "pack"). Then shoot stills of the hook (`COMP=Hook`).

## 10. Render (background)

```
$CL/render_long.sh LF3      # chunks of 7600 frames, crf 20, concurrency 4, offthread cache 1.5 GB, stall watchdog (300 s) + 1 retry each
$CL/render_long.sh Hook     # ~1 min
```

The main render takes about 45–60 min for 16 min of video. Re-running resumes: finished chunks in `out/chunks/` are kept. Renders crash mid-way (a compositor "Request closed" error at frame 15,507 in v3.3). That's why the render runs in chunks with a watchdog; never use one 20-minute monolithic render.

## 11. Assemble and verify

`$CL/assemble.sh out/<slug>-longform-v<N>.mp4`. Never overwrite an earlier version.

It remuxes each piece to MPEG-TS and joins them with the concat **protocol**. The mp4 concat demuxer silently drops a frame per join (3 lost frames in v3.3, about 0.1 s of drift by the end). It also splices the hook audio and the main mix, muxes, and prints frames, durations and loudness.

**Checks before saying it's done** (report them):
- [ ] Joined frames = hook + main frames, with the parts listed in numeric order. Video and audio durations are equal.
- [ ] −14 LUFS ±0.5 and a peak of −0.5 dBFS or lower.
- [ ] Frame 0 is the finished cover, not a black frame or a fade-in.
- [ ] Frames either side of every join (hook→intro, each chunk boundary) are continuous on a contact sheet.
- [ ] The last frame matches the previous version's last frame for the same timeline, so sync holds to the end.
- [ ] A whisper of the first ~26 s reads as one clean run from the hook into the intro.

## 12. Deliver

- **Subtitles:** `python3 $CL/srt.py out/<slug>-longform-v<N>.srt '{"mishearing": "fix"}'`. It captions the hook from its source words, adds the rewind card caption, and shifts the rest by the hook length. It also prints chapter times from the sections.
- **`out/youtube-copy.md`:** 3 title options with a recommendation, a description with **sources shown**, chapters (0:00 Cold open, each ≥10 s, viewer-facing names), and tags. Copy the format of `assets/examples/agent-drift/youtube-copy.md`.
- **Report:** the path, length, what changed, the check results and anything still open, e.g. unconfirmed claims or a source that couldn't be shot. Save a contact sheet next to the output for the user to review.
- **Notes:** if you keep project notes or memory, record the version, path, and what the user approved or asked for.

## Revisions (cheapest path first)

| The user asks for | Do | Re-render? |
|---|---|---|
| sound / music / SFX levels | edit `mix.py` or `sfx.json`, re-run, re-mux with `assemble.sh` | no |
| new or changed hook | `hook_picks.json` → `hook_build.py` → `render_long.sh Hook` → `assemble.sh` | hook only |
| fix a graphic | `build.py` (or engine) → stills → delete the chunk(s) covering that time from `out/chunks/` → `render_long.sh LF3` | those chunks |
| restyle the look | engine (`ui.tsx` / `LF3.tsx`) → stills of **every** scene type → full re-render | all |
| re-cut speech | steps 3 → 4 → 6 (anchors move with the words) → 8 → 9 → 10 | all |

Bump the version (`v3.1`, `v3.2`…) on every delivery, and keep the srt and copy in step with it. If timings didn't change, the previous srt and chapters carry over.

## References

- `references/scenes.md`: every scene type, its fields, and the markup (`**bold**`, `==highlight==`, `^^underline^^`, `++strike++`, `` `code` ``).
- `references/design.md`: the "marked-up field notes" design system and the A2UI camera, and what makes graphics look AI-generated so you avoid it.
- `references/sound.md`: every level and gain with the reasoning, plus the gotchas list from real builds.
- `assets/engine/`: the Remotion engine. `LF3.tsx` is the main composition, `Hook.tsx` the cold open, `ui.tsx` the tokens, fonts and hand-drawn strokes, and `stills.mjs` the still renderer.
- `assets/examples/agent-drift/`: the approved reference build (`build.py`, `hook.json`, `shoot_jobs.json`, `logos.json`, `sfx.json`, `youtube-copy.md`).
