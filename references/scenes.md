# Scene types (build.py DSL → lf3.json → LF3.tsx)

All times are output seconds, and every `at` should come from `a('word', t)`. Each field below is used somewhere in `assets/examples/agent-drift/build.py`; grep that file for a working instance before writing a new scene.

## Text markup (works in every title, line, note and claim)
| Markup | Renders as | Use for |
|---|---|---|
| `**x**` | bold ink | the noun that matters |
| `==x==` | yellow highlighter behind | the surprising or bad part |
| `^^x^^` | hand-drawn underline | the key word of a headline (one per headline) |
| `++x++` | struck through | the old way |
| `` `x` `` | mono | code identifiers |

Emoji are stripped on render, so don't rely on them; the hand layer carries the tone.

## Common fields
- `kicker`: small mono line above the heading, like a section tag ("Move 2 · in code", "Subtle drift · illustration").
- `title`: the heading.
- `titles=[[t, kicker, title], …]`: the heading changes mid-scene, when the argument turns ("Day 1" → "Months later").
- `pull=pull(fx, fy, z0, d, at=None)`: a slow zoom-out from point (fx, fy) at scale z0 to 1 over d seconds. Use it on most scenes; it's the A2UI "detail → whole page" move.
- `notes=[dict(at, text, y, x=110, tone='warn'|'ok', w)]`: arrow notes at the bottom-left, written as the point is made.

## Full-frame scenes (camera shrinks to the circle)
| kind | what it is | fields |
|---|---|---|
| `evidence` (via `ev(img, f, to, source, hl=[(target_i, t)], claim=None)`) | a real web page filling the width, starting zoomed on the quoted line, a highlighter sweeping it, then a slow pull-out | `z0`/`z1` zoom start/end, `pullAt`, `claim` (bottom-left bar), `claimAt`, `focus` |
| `diagram` | an architecture diagram: nodes land, curved dotted connectors draw, packets travel | `nodes=[dict(id,x,y,w,h,icon,title,sub,at,dark,dashed)]`, `edges=[dict(a,b,at,label,warnAt)]`, `packets=[dict(a,b,s,e,label,tone)]`, `states=[dict(node,at,badge,tone,title)]`, `counters=[dict(at,dur,from,to,x,y,label)]` |
| `code` | **dark** editor panes typing themselves in | `panes=[dict(x,y,w,h,file,tag,fontSize,lines=[dict(text,at)],outputs=[dict(text,at,tone)],hl=[{'from','until','at'}])]`, `side=[dict(at,y,text,tone)]` notes to the right (`sideX`), `caption` |
| `trace` | an OpenTelemetry-style waterfall | `rows=[dict(name,label,depth,start,dur,at,failLabel)]`, `header`, `totalMs`, `search`/`findAt`, `groupAt`, `lockAt`, `tamper=dict(row,at,label,rejected)` |
| `chart` | a line chart with a band of "what the evals tested" and a flag where it leaves the band | `xMin xMax xTicks xFmt yMin yMax yLabel`, `band=dict(lo,hi,at,label)`, `points=[dict(x,y,at)]`, `flag=dict(at,x,text)` |
| `ledger` | a ruled table with check dots; the bad row gets a red-pen circle | `cols`, `n` (dots per row), `rows=[dict(id,amt,checks,at,warn)]` or `dict(gap=…, at)`, `foot` |
| `alert` | a printed ticket (torn edge) feeding down, stamped, with the key line circled | `tag` (stamp), `meta` "agent · to: role", `head`, `cardAt`, `lines=[dict(at,text)]` ("WORD rest" → label + value), `actions`, `actionsAt` |
| `steps` | a numbered list landing line by line | `rows=[dict(at,text)]` |
| `contents` | the plan: 3 columns, the last marked "the gem" with a hand arrow | `items=[dict(at,title,sub)]`, `chain=[from,to]` and `chainAt` (a "works on my laptop → enterprise" strip) |
| `card` | act card: a big numeral and "Move N of 3" on ink green; the camera stays full (`fullc`) | `act`, `kicker`, `title` |
| `sting` | topic title card after the intro hook | `kicker`, `title`, `line` |
| `cta` | the closing question | `big`, `kicker`, `lines=[dict(at,text)]` |

## Over the footage (camera stays full or split)
- `side(f, to, lines, kicker, top)`: the camera slides left and a paper panel appears on the right. Each line is either `{at, text, size, big}` or a handwritten chip `{at, chip, tone}`.
- `pop(at, to, text, x, y, rot, size, dark)`: handwriting straight on the footage while the speaker is full-frame. `dark=True` gives a highlighter loop. This is the cheapest way to break a plain-face stretch.
- `pop(..., lowerThird=True)` with text `"**Name** · channel"` renders the name as a lower third.
- `mom(at, text, ok, sfx)`: a 1.8 s tick or cross note above the camera circle.

## Layout safe zones (1920×1080)
- Camera circle box: x 1480–1860, y 640–1040. No text or nodes in it when the camera is in `circle` mode. Row layouts use `right: 470`.
- Moments sit just above the circle (right 250, bottom 390).
- Claim bars and notes go bottom-left. The section label is top-right.
- Diagram nodes stay in a band from x 110 to about 1800 and y 250 to 900. Keep the bottom-right node clear of the circle (in v3 the circle covered an "ok" node).

## finalize()
`finalize(acts, sections, cover, jokes, chimes)` builds the camera track. A visual stays under the camera for 0.5 s while the camera grows back, so it never grows over black. It then validates the 3-second rule and overlaps, and writes `lf3.json` and `sfx.json`.
- `cover` is the frame-0 cover: `{until: 0.45, kicker, lines: [3 short lines, one ^^word^^], question (handwritten, red), img (logos/<img>.png), caption}`.
- `jokes` is `{boing|alarm|bwomp|rimshot|sparkle: [t…]}`.
- `chimes` are the key-point times.
