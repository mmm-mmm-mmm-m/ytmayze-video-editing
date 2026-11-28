---
name: "ytmayze-thumbnails"
description: "Develop YouTube thumbnails and titles together for music-production videos: rough layout sketches, pose and expression options, title-thumbnail pairs, polished comps with depth, the creator's likeness from real footage, feedback rounds, a final set and post-launch A/B tests. Keeps a living thumbnail style guide."
---

# Thumbnails and Titles

Design the title and thumbnail as one pair. The thumbnail shows what the title doesn't say, and both carry one idea. Read [thumbnail language](references/thumbnail-language.md) before sketching; it holds the current rules and what earlier jobs taught. Update it at the end of every thumbnail job.

## 0. Brief

Collect the video's hook (its first line or meme), the hard close after it, the story beats, any working titles, and what must never appear on screen, such as sales figures or private messages with names. Note the creator's signature look and the audience. Write the brief in five lines before sketching.

## 1. Rough layouts

Sketch three or four genuinely different concepts as quick wireframes: a placeholder figure, simple shapes, and handwritten notes for intent. Each concept is one idea, one object a viewer recognises instantly, and a face. Render each at 1280x720 and on a dark feed sheet at 320px wide. Drop any concept that can't be read at feed size. Recommend one and say why.

## 2. Pose and expression

Keep the chosen layout and vary only the character: three or four expressions and poses, each described as an emotion sentence ("oh no, we've all done this"). Prefer emotions that put the creator on the viewer's side over ones that mock them. Develop the figure enough to judge emotion; a stick figure hides it.

## 3. Context

Add the setting that tells the audience what the video is about at a glance, such as a softened DAW piano roll for producers. Compare clean, context, and context plus one extra object. Avoid third-party logos unless the logo is the joke.

## 4. Title and thumbnail pairs

Build three pairs where each title makes a different promise: a verdict, a how-to, and a story or experiment. Never repeat the same words or numbers in title and image. Judge every pair in a feed mockup with the title, channel line, and neighbouring thumbnails, not as a thumbnail alone.

## 5. Polished comps

Build comps as layered HTML/CSS rendered to PNG with a headless browser, so every element stays editable. Give the frame depth: a softened background, a sharp midground object with a real shadow, and the face as the hero. Do a detail pass: no button or element overlaps text, a cursor sits on its target, text is readable at 320px, and nothing touches the frame edge by accident.

## 6. The creator's likeness

Pull 20 to 30 sharp frames of the creator from their own camera footage, cropped to the camera view with any recorder overlays removed. Keep the best six for reference. Generate each planned expression with an image model the creator has approved and is signed into, using two or three reference frames and an instruction to keep the same face and signature look. Ask for a photographic chest-up portrait on a plain dark background, with a warm key light, a soft rim from the side the graphics sit on, and no text, glow, or outlines. Generate two variants per expression.

Check every result for drift: a broader or older face, missing identifying features, or the wrong emotion. Re-run drifted ones in the same chat. Expressions the footage never shows (a grimace, a raised brow) are the likeliest to drift. Cut the subject out with an on-device segmentation tool, ease the matte edge, and check fingers, glasses and hair for halos. Colour-match the cutout to the scene before compositing.

## 7. Review rounds

Let the creator give feedback in whatever form is easiest; a narrated screen recording is common, and many recorders already save a transcript, so look for it before transcribing. Turn the feedback into a numbered list: timestamp, thumbnail, what was said, and the change made. Render each round to its own folder and never overwrite an earlier round. Make small calls yourself and state them; ask only about real choices.

## 8. Final set and launch

Collect the chosen set in one final folder with a feed preview. After launch, test the pairs with the platform's thumbnail testing. Record the results in the style guide and fold what won into the rules.

## Keep the machine light

Image generation, segmentation and browser renders are heavy on a laptop that may also be rendering an edit. Run one job at a time at low priority, limit encoder threads, work from reduced-size frames for review, close the headless browser after each render, and wait while an edit is exporting.
