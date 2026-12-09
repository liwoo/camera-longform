# Sound: the approved levels, and gotchas from real builds

## The brief that set these levels
- "The music is annoying… get rid of it completely… just a bit in the opening sequence, but even then it shouldn't overshadow my voice… my voice might need that bass boost."
- Focus on **subtle** SFX:
  - a swoosh on scene transitions
  - an IT/networking background under architecture diagrams with data moving
  - a sound for a joke
  - a sound for an important piece of knowledge
- The cold open gets upbeat music, specifically a **trap beat** (v3.3).

## Main mix (`scripts/mix.py`)
| Element | Setting | Why |
|---|---|---|
| Voice | `highpass 60` → EQ 110 Hz q0.9 **+4.5 dB** (bass warmth), 250 Hz q1.2 +1.5, 3.2 kHz q1.5 +1.5 (presence) → compressor thr −22 dB, ratio 3, attack 6, release 90, makeup 2 | his "bass boost" |
| Opening bed | optional, `base_lufs −43` before ducking, fades out from 9.5 s to ~12.5 s | −38 was still only 7 dB under the voice; −43 sits ~12 dB under |
| Body music | **none** | music under a 15-minute talk was "annoying" in review |
| Master | −14 LUFS integrated, `alimiter 0.89` | YouTube target |

## SFX gains (peak scale into the mix; tuned over 3 passes)
| Cue | Gain | Placed on |
|---|---|---|
| soft whoosh (band-passed 250–6k) | 0.35 | every scene start and side panel in/out (deduped within 0.5 s) |
| big whoosh with sub | 0.25 | act cards |
| click | 0.22 | each diagram node landing |
| tick | 0.25 | each code line typing in |
| highlighter | 0.35 | evidence highlight sweeps |
| net bed (server-room air, fan hum, relay ticks), ~14 dB under the voice | 0.5 | the length of every diagram or trace scene |
| data chirps | 0.3 | moving packets, trace rows, counters |
| chime (two-note glass bell) | 0.16 | key points (about 20 per video, chosen by hand) and the alert ticket |
| ching | 0.2 | **only** money or transaction success ticks |
| reject | 0.12 | cross moments |
| pop | 0.5 | handwritten pops |
| boing | 0.28 | jokes (about 5) |
| alarm | 0.2 | "DRIFT DETECTED"-type pops |
| bwomp (sad trombone) | 0.22 | a failure punchline |
| rimshot | 0.4 | one deliberate joke |
| sparkle | 0.4 | "dropping gems" |

The first pass had chimes and the trombone at voice level. The SFX bus measured −26 LUFS against −27.5 for the voice, which is too hot: SFX belong 6–10 dB under the voice. If he says "too loud" or "too quiet", move by 2–3 dB, not by halves.

## Hook mix (`scripts/hook_build.py` + `trap.py`)
- **Beat:** synthesized, so it's royalty-free and never repeats a library track. 140 BPM in F minor (Fm–Db–Ab–Eb), saturated 808s with glides, a layered clap, hat rolls and triplet ratchets, an FM bell motif and a low pad. Drums drop out for the last beat before the card.
- **Level:** matched on the band above 150 Hz (the 808 sub would fool a plain RMS) to **~7 dB under the voice**, then ducked a further 30% while he talks. Bell and hats need to stay audible or it doesn't read as trap.
- **Effects:** whooshes between clips at 0.45. A riser goes into the card at `cardAt − 0.9`, gain 0.4. At −1.2 / 0.8 it masked his last word "pack": whisper heard "ahead of them". Then reversed rewind chirps on the card.
- **Tape stop:** 0.7 s into the card. Master −14 LUFS.
- **Check:** whisper the hook mix; every word must read.

## Gotchas (each one happened)
- **Footage path:** confirm the real path before searching for it (it once lived one folder deeper than described).
- **Disk:** it fell to 2.6 GB free mid-project. Check before the plate and before every render.
- **zsh:** `for r in "22 27"` doesn't word-split; pass windows as `a:b`.
- **Whisper:** mishears names (span→spam, Claude→Claw, ChatGPT→"chat JPT", log→locks, cache→cash, agentic→Agenic). Fix this with the vocab prompt at transcription and the FIX map in `srt.py`. His voice in the audio is fine.
- **Seams:** doubled words, lost words and clipped tails show up only in the re-transcribed cut, so always read `vw_lines.txt` after a cut.
- **`a('logs', 716.5)` not found:** the word wasn't said there. Re-anchor to a word that is; don't loosen `win`.
- **Remotion `public/`:** symlinks 404, so use real files or `cp -c` clones. Audio files the hook uses must be in `remotion/public/audio/` before rendering.
- **mp4 concat demuxer:** drops a frame per join. Use `assemble.sh` (TS + concat protocol); it checks the frame sum and the numeric chunk order. A lexical sort put c15200 before c7600 once and the frame count still matched.
- **Monolithic render:** stalled at frame 15,507 with "Could not extract frame from compositor: Request closed". Chunks plus the watchdog fixed it, so never render the main edit in one piece.
- **Camera after a card:** grew back from black until card mode became `fullc` and visuals got a 0.5 s tail under the camera.
- **`sheet.py`:** only globs `t*.jpg`; convert png frames first.
- **Pages that refuse the screenshot** (e.g. OpenAI's): drop them and say so. Don't fake them.
