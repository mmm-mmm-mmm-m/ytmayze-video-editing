# Motion language

A living style guide. After every motion job, add what worked, what the creator rejected, and any new reference, with dates. Current direction from the creator wins over anything here.

## Where it comes from

Measured frame by frame from a modern kinetic-typography lyric video the creator picked as the target look ("elegant, clean, crisp, modern Apple, fast and fun"), with three older collage-style explainers as secondary references. Timings are at 30 fps: double them at 60 fps, multiply by 0.8 at 24 fps. Sizes are a percentage of frame height.

## Grammar

1. **One word per beat, centred, lots of air.** Usually one word at about 7% of frame height on an empty ground. The emptiness is what makes it feel premium.
2. **Paper and ink; colour comes from real things.** A near-white ground (about `#F6F4F7`) and near-black type (`#111111`). Colour only arrives with objects: folders, emoji, props, photos. Never colour the type.
3. **Objects replace letters or words.** A can for "can", a magnifying glass for the o in "focus", a gear for the o in "work", an object between braces `{ }`. The object is real, never a drawn icon. This is the signature move.
4. **Familiar UI as props.** Folders, text-selection highlights with handles, notification count badges, a typing caret, keycaps. They read instantly.
5. **Pop, don't fade.** Things appear at full opacity and scale up fast, with a small overshoot and a little rotation wobble on props.
6. **Type builds itself.** One letter per frame, each landing with a small gap that closes. A caret may lead it.
7. **Contrast the scale.** Whisper words (3%) next to hero words that overflow the frame (90%). Hero words slam in and may push in slowly, but only while something else happens in the hold.
8. **Transitions with a cause.** Mostly hard cuts on the beat; then collapse to a point, zoom through, glitch smear, whip, and 3-frame inverted flashes for punctuation.
9. **Accumulate, then wipe.** Items stack until the frame is full, then everything clears at once on the cut.
10. **Nothing is dead.** Something moves in every frame of a hold: a count, a turning object, a building stack.

## Timings (frames at 30 fps)

| Move | Frames | Ease |
|---|---|---|
| Beat | about 15 to 20 | |
| Type-on | 1 per letter; gap closes in 2 | `power2.out` |
| Pop | 0 to 105% in 3, settle to 100% in 4 | `power2.out`, then `power2.inOut` |
| Prop wobble | ±12 to 30° settling over 8 to 10 | `elastic.out(1, 0.45)` |
| Zoom through | scale 1 to 9 in 7 to 8, cut on the fastest frame | `expo.in` |
| Collapse to a point | 5; the next thing grows from that point 1 frame later | `power3.in` |
| Slam | from 150% to 100% in 3 | `expo.out` |
| Hold push | about 0.3% per frame, only with another event | linear |
| Stagger | 2 between items | |
| Whip | rotate about 28° and scale 1.25 in 3 to 4, hard cut | `power3.in` |
| Inverted flash | 3 per word | |
| Glitch | 2 in, 3 to 6 hold, 2 out | |

**Never:** crossfades, fade-and-slide-up entrances, drop shadows, outlines or gradients on type, more than one sentence on screen.

## Recipes (HyperFrames / GSAP)

Use `const f = n => n / 30;` to write times in frames.

**Setup that matters.** Load GSAP from a local copy if the render machine cannot reach a CDN, or every tween fails silently. Declare system fonts with `@font-face` and `local()` (including Apple Color Emoji for emoji spans) so the renderer does not substitute them. Do not put CSS transforms on elements GSAP animates: centre with `gsap.set(el, { xPercent: -50, yPercent: -50 })` and start pop-ins at `gsap.set(el, { scale: 0 })`.

**Type-on.** One span per letter at `opacity: 0`.

```js
letters.forEach((el, k) => {
  tl.set(el, { opacity: 1 }, f(start + k));
  tl.fromTo(el, { x: 14 }, { x: 0, duration: f(2), ease: "power2.out" }, f(start + k));
});
```

**Pop.**

```js
tl.fromTo(el, { scale: 0 }, { scale: 1.05, duration: f(3), ease: "power2.out" }, f(t));
tl.to(el, { scale: 1, duration: f(4), ease: "power2.inOut" }, f(t + 3));
tl.fromTo(el, { rotation: -18 }, { rotation: 0, duration: f(10), ease: "elastic.out(1,0.45)" }, f(t));
```

**Object stands in for a letter.** Put the object inside the line at about 0.86 em and pop it on the frame its letter would have typed; type the rest after it. It may idle slowly once landed (a gear turning), never pulse.

**Selection highlight.** A highlighter-yellow box behind the word (`rgba(255,214,0,.62)`; the creator chose yellow over blue so it stands out) scales X from 0 to 1, left origin, over 6 frames (`power3.out`). Handles pop at each end, the right one 5 frames later. Put `isolation: isolate` on the word wrapper so the box sits behind the text.

**Zoom through.**

```js
tl.fromTo(el, { scale: 1 }, { scale: 9, duration: f(8), ease: "expo.in" }, f(t));
```

**Slam and push.** The hero word lands from 150% in 3 frames, slightly tilted, then the stage pushes in linearly until the cut. Pair the push with an event: for example a number counting up one per frame (stacked spans, each shown for one frame), then a whisper label popping in under it.

**Collapse to a point.** Scale the outgoing group to 0 in 5 frames; pop the next element from the same point 1 frame later. The cleanest scene change for ending a stack.

## Keyframe editors

The same values as keyframes, untested in a specific editor until a preset is saved:

- Pop: scale 0 / 105 / 100% at frames 0 / 3 / 7, ease-out from the first key; rotation −18 / +6 / −2 / 0 at 0 / 4 / 7 / 10.
- Type-on: per letter, opacity holds at 0 until its frame; position X +14 px to 0 over 2 frames, ease-out.
- Zoom through: scale 100 to 900% over 8 frames with a steep ease-in; cut at the last key.

## Layout rules (every graphic)

- **Headers are big:** about 12% of frame height (130 px at 1080p), top-centred. Rows are about 7%, labels about 4%. The creator's note on the first tests was that titles were far too small.
- **Emoji and logos inside a header or row are 1 em**, the same size as the text, including emoji that act out the line. Size them in `em`, not px.
- **Labels are centred on their object by construction.** Give each node a fixed box, centre the media inside it, and give the label the same left and width with centred text. Never place a label by eye.
- **Rotate backgrounds** (sky timelapse, grids, contour lines, footage plates, paper) to keep things interesting, and darken a plate behind white type.

## Explain mode

When the voiceover explains something, the one-word crisp beat is not enough. Explain mode keeps the same motion but holds state so the viewer can follow:

| The voiceover… | Device |
|---|---|
| lists questions, features or rules | **List that builds:** rows type on as each is spoken; the active row is ink with a highlight sweep on its key word, earlier rows step back to 50% |
| walks through a process | **Chain or loop:** real objects (app logo, a real screenshot, a real recording) pop on their words, arrows draw between them, a red X lands on "failed" and a loop arrow draws back on "again" |
| describes something footage can show | **Footage plus checklist:** the real clip changes on each spoken feature while a checklist fills in beside it; a big check lands on the verdict |
| gives a real number or comparison | **Unit bars:** bars built from real units (one tile per event) with a counter, no axes or gridlines; only numbers that are in the narration or a log |

- Earlier items stay on screen, and every item holds long enough to read.
- Draw arrows as SVG paths animated by dash offset, and show the arrowhead as a separate shape when the draw finishes (a marker would appear before the line).
- Verdicts are check and X marks, never words.
- Time every item to the narration's word timings (a local speech-to-text pass with word timestamps works), and review with the narration muxed in.

## Beat template (one narration phrase, about 2 s)

| Frames | What |
|---|---|
| 0 to 8 | type-on of the first words, or an object pop |
| 8 to 20 | the key word lands, with an object stand-in or a selection sweep |
| 20 to 45 | the hold: something still moves |
| 45 to 60 | an exit with a cause, or a hard cut on the next narration word |

## Open questions per project

These devices often collide with a project's existing rules. Ask the creator before using them:

- a flat paper ground instead of the project's approved background;
- an accent typeface (serif italic, pixel letters) alongside the base sans;
- name chips or labels, which can read as invented decoration (use only for real names);
- a slow push during a hold (only with another event).

## Feedback log

(Empty. Add the creator's reactions to tests and finished graphics here, with dates.)
