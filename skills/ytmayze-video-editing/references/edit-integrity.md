# EffectCraft edit integrity

Read this when changing an EffectCraft project, not for a prose-only review.

## Current state is the source

Resolve the user-designated current version and whether newer user edits exist in the open app. Do not replace them with a stale disk snapshot. If an unsaved state cannot be captured safely, resolve that before creating a revision from disk. Do not open/close another project in a way that discards unsaved work.

Create a named editable revision, leaving source media and the original project intact. Preserve dimensions, frame rate, color/audio settings and selected composition unless the task changes them. Discover the installed editor interface/CLI and current schema instead of assuming a historical binary path or project structure.

## Verify the allowed change

Before a programmatic change, capture the source project hash and relevant properties: composition/duration, layer identities, in/out points, source references/offsets, speed/time maps, transforms, effect keys, audio levels and links. Use a deep copy. Define the permitted property changes narrowly enough for this pass. Reparse the output and compare outside those properties; a typography task should not alter effect keys or timing, and a click-level task should not alter note audio or drag gestures.

Preserve the distinction between source time, composition time, layer-local keyframe time and asset pre-roll. Use the project's timebase and actual fps. Do not mix decimal seconds and HH:MM:SS:FF. State whether frame ranges include or exclude their end, and verify their durations. Quantize deliberately, not by repeatedly rounding intermediate values.

For an authorized ripple, identify everything that travels with the content: camera, screen, source audio, editorial sounds, captions, pumps, overlays, adjustment layers and their keys/parents. Long shared layers crossing the edit need specific handling, not a blind bulk shift. Re-map downstream events after the move. For a one-frame gap repair under locked timing, use suitable adjacent media/handles without moving the rest of the timeline; do not conceal a gap by an arbitrary timing change.

Keep effects near the layers/sections they affect, ordinary edit layers accessible, and composites grouped where useful. Do not lock layers or discard muted/hidden media merely as tidying. A hidden caption or older source may still be intentionally retained. Cleanup needs its own authorized scope and a way to recover.

## Keep the timeline ready to cut

Keep each cue's picture, camera and screen takes, dialogue, captions, local effects, and sound effects near one another. Place sound lead-ins and tails beside the cue they serve and preserve their timing. Put the subject or action early in layer names, keep take identifiers, and use consistent colors for layer roles. Mark inactive alternatives near their cue.

Give shared music beds, dialogue overlaps, and effects that span several shots a recognizable name. Keep them whole during an organization pass. Before reordering or renaming layers, check how adjustment layers, track mattes, parenting, blend modes, and expressions depend on the stack. Check whether preview or quality checks identify layers by name. Preserve the order of overlapping picture and audio layers, including picture order across motion-blur seams.

Run the read-only [timeline stack check](../scripts/check_timeline_stack.py) on schema 2 EffectCraft projects. It reports the vertical span of playing layers and identifies rows to inspect. Use `--at SECONDS` to list layers playing at a specific composition time. For an organization-only pass, `--before ORIGINAL.ecproj` checks timing, layer IDs, project data, and protected overlap order in ordinary flat compositions. Review dependencies flagged by the checker in the editor. A wide stack can be intentional when shared material spans several shots.

Reopen the handoff in the editor and inspect the opening, a dense cue, and a cut with shared audio or an adjustment layer. For a ripple edit, select clips by time and inspect everything crossing the cut. Include inactive alternatives if they need to move with the shot. Test any split or ripple on a disposable copy during an organization-only pass.

## Review proportional to the change

Confirm required media are reachable before diagnosing a black render as a creative gap; Saint Alien once lost hundreds of media references when the external drive disconnected. Do not rewrite paths to invented substitutes or relink an unrelated file. Keep unaffected work possible and identify the unavailable source.

Render a short native preview when authorized and useful, covering the changed range plus its seams. Check for missing pictures/audio, exposed edges, timing drift and clipped cue tails. A structural diff or full decode supports an integrity claim, not subjective acceptance. For audio-sensitive edits, compare protected material and listen to the full local context; report listening as pending when it did not happen.
