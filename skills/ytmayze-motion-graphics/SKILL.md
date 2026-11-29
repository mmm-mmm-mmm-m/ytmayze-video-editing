---
name: "ytmayze-motion-graphics"
description: "Plan and build fast, clean, Apple-like motion graphics and visual aids for videos: one word per beat, emoji and real objects standing in for words, pop-ins, one-letter-per-frame type-ons, selection highlights, zoom-throughs and collapse-to-point transitions. Gives frame-level timings and recipes for HyperFrames (GSAP) and keyframe editors. Keeps a living motion style guide."
---

# Motion Graphics ("crisp" style)

Make short graphic beats that land one idea each, fast and clean. Read [motion language](references/motion-language.md) before planning; it holds the grammar, the timings in frames, the build recipes and what earlier jobs taught. Update it at the end of every motion job.

## 0. Check what outranks this

The project's own rules win: its type spec, approved backgrounds, and any ledger of rejected looks. Where this style conflicts with them (a flat background, a second typeface, decorative labels, a slow push), list the conflict and ask the creator before using it.

## 1. Pick the beats

For each narration phrase, pick the one word that carries it, then one device:

- an object or emoji that stands in for the word or a letter (best);
- a selection highlight sweeping over the word;
- a full-bleed hero word (at most one per section);
- a stack that builds up, then clears.

Write a short cue list: time, word, device, object, exit.

## 2. Use real things

Objects are real: Apple emoji, real UI, 3D renders, real logos or screenshots. No drawn icons and no invented badges or labels. A label is only used when it carries a real name or number from the story.

## 3. Taste test, then build

If a device or look is new to the project, show two to four stills or a five-second test first. Build in HyperFrames from small frame-based helpers (`typeon`, `pop`), or in a keyframe editor from the tables in the recipes. Every pop, type-on and slam gets a sound (pop, key click, thud, whoosh).

## 4. Check

Run the project's checks, then look at a frame at every beat. Watch at 1x: every hold must have something moving, and every exit must have a cause. Hard cuts on the beat are the default transition.

## 5. Feedback

Log the creator's reactions with dates in the style guide. Fold a repeated preference into the grammar or the timings, and say why it changed.

## Adding a reference

Measure a new reference rather than describing it from memory: contact sheets for the whole piece, 30 fps strips around each move, scene detection for the cut list, and per-frame bounding boxes for scale and timing. Classify each device as a property to borrow, a conflict to raise, or a negative. Change the timings only where the new evidence disagrees. Keep reference media private and out of any public repository.

## Keep the machine light

Renders and frame extraction are heavy on a laptop that may also be exporting an edit. Run one job at a time at low priority, limit encoder threads and render workers, review from small frames, and wait while an edit is exporting.
