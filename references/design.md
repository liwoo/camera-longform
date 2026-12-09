# Look: "marked-up field notes" + A2UI camera

Approved Dec 2026 (v3.3). The previous look was rejected as "AI generated". The example was a white rounded card with a coloured left border, a "⚠ DRIFT" pill badge and a mono metadata line: the stock dashboard-card pattern every generator produces. The fix was a point of view rather than a new palette.

## The idea
The frame is printed matter (tickets, ruled tables, mono labels on notebook paper) that a person has gone over by hand with a red pen, a yellow highlighter and a marker. The printed layer stays quiet and the hand layer carries the tone and the emphasis. Each component should look like a specific real object: a receipt, a terminal, a ledger page, a stamped ticket. None should look like a generic "card".

## Tokens (`assets/engine/src/ui.tsx`)
- **Paper** `#F6F3EC` with a static grain tile (`public/grain.png`, multiply 0.55) and a faint grid. **Sheet** `#FCFBF7`. **Ink** `#173E34`. **Text** `#22302A`. **Muted** `#6B736D`. **Rule** `#D8D1C3`.
- **Accent** `#B9D58E` (green on ink cards), **accent ink** `#3E6B2E` (ticks, ok).
- **Pen red** `#C23A2E` for circles, crosses, stamps and handwritten warnings. **Highlighter** `#F9DA6B`.
- **Fonts:** Bricolage Grotesque 800 (display, tight tracking −2 to −3.4 at 62–92 px); Schibsted Grotesk (body); IBM Plex Mono (labels, metadata, code); Kalam 700 (handwriting).
- **Code** is a dark pane (`#0E1A15`) with muted syntax colours: green keywords, amber strings, coral numbers, blue functions. Code is the only dark surface besides the act cards.

## Hand layer (the signature)
- `Hand`: handwriting that writes itself left to right (clip-path reveal).
- `Stroke` and `roughEllipse`/`roughArrow`/`roughLine`: seeded wobbly pen paths that draw themselves (`pathLength` dash). A circle goes round a bit more than once and slightly off-centre, the way a person draws it.
- Use these hand marks: a red circle on the bad value, a hand arrow to "the gem", a tick or cross with a margin note, a rubber stamp (rotated about −9°, multiply blend) on the alert, a highlighter on the key line, and an underline on the headline's key word.

## Never (the "AI-generated" tells)
- rounded white cards with a coloured left border
- pill or badge chips with icons
- emoji anywhere on screen (`clean()` strips them)
- glassmorphism, gradients or glow
- centred generic icons
- uniform drop shadows on everything (one soft shadow on a ticket is fine)
- the same component repeated for every kind of fact

## A2UI camera (the motion reference is youtube.com/watch?v=qFAbevIeJN0)
- **Modes:** `full` (face), `side` (face left, paper panel right), `circle` (370 px inset bottom-right, ring, under full-frame graphics) and `fullc` (act cards).
- **Transitions:** the camera morphs between modes, interpolating the box. Jump cuts alternate a gentle punch-in while the face is big.
- **Evidence:** a desktop page at full frame width, starting zoomed onto the quoted line. The highlighter sweeps it, then the view slowly pulls out to the whole page in the same frame (his "zoom out of image 2 into image 1").
- **Pull-out:** most scenes open slightly zoomed on their detail and settle over 3–4 s.
- **Diagrams:** curved dotted connectors with a travelling dash, and packets that carry labels ("refund", "$400").
- **3-second rule:** never more than 3 s of plain talking head without a visual helper.

## Review checklist for a stills sheet
- [ ] Nothing important under the circle.
- [ ] No empty panel (lines arrive on their `at`).
- [ ] No handwriting colliding with a heading.
- [ ] Every scene has one clear focal mark (circle, highlight or stamp), not three.
- [ ] Code is dark.
- [ ] The kicker says what the scene is.
- [ ] Illustrations are labelled "illustration".
- [ ] Frame 0 is the cover.
