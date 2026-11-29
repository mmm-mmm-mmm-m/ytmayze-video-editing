# Building a useful preset library

Look for a treatment the creator actually wants to reuse. This package does not include a ready-made asset library.

| Treatment | Useful reusable unit | Transfer check |
| --- | --- | --- |
| Short impact | Editable attack/recovery, separate motion and flash controls | Align perceived peak; inspect return to untreated picture |
| Sustained bass motion | Attack, hold and release shaped around the sound | Replace old event timings and adapt the envelope |
| Directional slide | Controlled retreat/warp with suitable edge coverage | Match direction/duration and retain readable notes |
| Camera layout | Format-specific camera and DAW regions | Adapt to source geometry and active controls |
| Shortcut showcase | Device/screen, key highlights, explanation and sound | Verify current shortcut, action and synchronized cues |

Name assets by behavior and format. Label complete song phrases as timing-specific. Record dependencies and validation limits in a compact card before sharing.

## Lessons from building vertical layouts and pumps

- **Camera-on-top Shorts from a wide capture.** When one recording holds the screen on one half and the webcam on the other, frame both from the same clip: give every layer the same anchor (the source centre), crop each half with a named mask, and derive position from the point you want centred (`position = target − (point − anchor) × scale`). Turn audio off on the camera copy so the recording is heard once. Re-running should replace the named mask, and layers with keyframed transforms should be skipped and reported, not flattened.
- **Scale by UI size, not by pixel ratio.** When adapting a reference layout to a new capture resolution, measure the DAW UI (for example pixels per piano-roll octave) in both captures and set the screen scale so the UI appears the same size on the phone. A straight resolution ratio was about 11% off.
- **Two pump families.** A *clean impact*: a desaturated baseline that jumps to a colour, brightness and glow flash with a small scale punch on the hit, then decays over about 11 frames at 30 fps. A *simple pump*: a plain scale pump peaking around 104% on frame 2 and back by frame 11, with a small skew wobble and a steady glow. Peak one frame after the layer starts, so place it one frame before the kick.
- **Vertical variants and order.** Move every effect centre to the middle of the screen region (not the comp centre) and put the pump adjustment layer between the camera and screen layers, so the face stays still while the screen pumps.
- **One-click buttons.** A script that adds a correctly sized adjustment layer above the selected clip at the playhead and applies the preset in one undo step makes pumps usable by hand and by an agent. Finding the kicks is still a separate step; use pumps where the full beat plays, not under talking.
