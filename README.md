# camera-longform

**Turn a raw piece-to-camera take into a 15-minute YouTube deep dive with the explanation drawn over the footage.**

A [Claude Code](https://claude.com/claude-code) skill (plus the scripts and Remotion engine it drives). It fixes the whole long-form pipeline into 12 steps that run in the same order every time, each with a check before the next:

- **A tight cut without jump-cut fatigue.** Retakes go, pauses are squeezed to ~0.1 s from the audio level, joins are frame-snapped, then the *cut* is re-transcribed to catch doubled or lost words at the seams.
- **Never more than 3 seconds of plain talking head.** The build refuses to pass until every stretch has a visual helper: a side panel, a handwritten aside on the footage, or a full-frame graphic with the speaker in a circle inset.
- **A2UI-style evidence.** Real web pages fill the frame, open zoomed on the quoted line, get a highlighter sweep, then slowly pull out to the whole page.
- **Architecture that moves.** Diagrams whose connectors draw on, with labelled packets travelling between nodes. Also dark-mode code that types itself in, trace waterfalls, drift charts, ledgers with a red-pen circle on the bad row, and an alert printed as a stamped ticket.
- **A look that doesn't read as AI-made.** "Marked-up field notes": printed matter on notebook paper, gone over by hand with a red pen, a highlighter and a marker. No rounded cards with coloured borders, no pills, no emoji.
- **Every graphic lands on the word.** Beats are anchored to word timestamps, not guesses.
- **Sound that stays out of the way.**
  - Bass-warm voice; no music in the body.
  - Subtle synthesized SFX: whooshes, a server-room bed under diagrams, data chirps, a chime on key points, a boing on jokes.
- **A cold open that hooks.** The strongest promise lines from the end of the video, over a synthesized (royalty-free) trap beat, then a "15 minutes earlier…" rewind card.
- **Renders that survive.**
  - Chunked rendering with a stall watchdog.
  - A frame-exact join: the mp4 concat demuxer silently drops a frame per join, so this one doesn't use it.
  - Loudness, sync and frame-0 checks.
- **Ready to publish.** Subtitles that include the hook, chapters, and YouTube copy with sources.

![Contact sheet of the agent drift long-form](assets/examples/agent-drift/contact-sheet.jpg)

*The reference build: a 27-minute raw take on AI agent drift → a 16:04 long-form (15:45 main edit + 19 s cold open). It has 38 graphic scenes, 11 side panels and 20 handwritten asides, and no stretch of plain face longer than 3 s. The full timeline is in [`assets/examples/agent-drift/build.py`](assets/examples/agent-drift/build.py).*

## How it works

```
raw.MP4 ─1 prep─> words.json ─2 takes─> segs.json ─3 cut─> edl.json + voice_cut.wav ─> vw.json (the clock)
        ─4 plate─> camera_plate.mp4         5 sources ─> shots/ logos/
        6 storyboard build.py ─> lf3.json + sfx.json ─7 stills review─> 8 mix ─> mix.wav
        9 hook ─> hook.json + hook_mix.wav ─10 render chunks─> 11 assemble + verify ─> 12 srt, copy, deliver
```

[`SKILL.md`](SKILL.md) is the runbook Claude follows. [`references/`](references/) holds the scene types, the design system and the sound levels, with every gotcha from real builds.

## Install

```bash
git clone https://github.com/liwoo/camera-longform ~/.claude/skills/camera-longform
~/.claude/skills/camera-longform/scripts/setup_whisper.sh     # builds whisper.cpp + downloads medium.en (~1.5 GB)
npx skills add remotion-dev/skills                             # the official Remotion agent skills (once per machine)
```

Requirements: macOS or Linux, `ffmpeg`, Python 3 with `numpy` and `Pillow`, Node 20+, Google Chrome (Playwright drives it for screenshots), and `git` + `cmake` for whisper.cpp. The Remotion engine's dependencies are installed once into `~/.cache/camera-longform-engine` and shared by every project.

Optional: put your own defaults in `~/.claude/skills/camera-longform/local.md` (git-ignored): where your footage lives, your LUT (`CL_LUT`), your music folder and your lower-third name. Claude reads it before starting.

## Use

In Claude Code, with your raw take somewhere on disk:

> Make the long-form from ~/footage/agent-drift/DJI_0068.MP4. It's about agent drift; sources are the Futurism and TNW articles on the sandbox escape.

Claude scaffolds a project and works through the 12 steps. It stops to show you contact sheets before any long render.

Revisions are cheap:
- "the music's annoying" is a remix with no re-render
- "new hook" re-renders 19 seconds
- "fix that diagram" re-renders only the chunk it's in

## Notes

- **Remotion is not MIT.** It's free for individuals and companies with up to 3 employees; larger companies need a [Remotion company licence](https://www.remotion.dev/license).
- No music is included. The cold-open beat and all SFX are synthesized by the scripts; bring your own licensed track if you want an opening bed.
- Screenshots of third-party pages are evidence for commentary; credit the source on screen and in the description (the pipeline does both).

MIT licensed (the skill, scripts and engine code). Made by [Jeremiah Chienda](https://chienda.com).
