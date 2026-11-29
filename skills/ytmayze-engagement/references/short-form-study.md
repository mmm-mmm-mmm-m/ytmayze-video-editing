# Short-form study: what makes a music-production Short work

A study of five public YouTube Shorts the creator picked as great short-form editing (three FL Studio builds, one FL novelty, one gameplay short included for edit craft). Each was analysed with ffmpeg: scene cuts, contact sheets, close frame strips of the open and payoff, a speech transcript, per-second loudness and onset peaks. Hit types (boom, click/tick, voice/tonal) were read from frequency bands and decay, not by ear. Cut counts are lower bounds when a static camera band dilutes the scene score. Tempo estimates can be half or double.

Use it for the joke, the edit, the sound and the reason people keep watching. Framing belongs to `ytmayze-frame-daw`.

## The five references, in short

| Short | Humor | How it lands | Why people keep watching |
| --- | --- | --- | --- |
| A viewer's meme request turned into a beat (prodbycircus, ~60 s) | Absurd literalism plus meme-reaction commentary | Frame 1 is the meme with the request as a caption, three bass booms under the voice. A paper "score" with a scribbled red circle and arrow. Sped-up build with torn-paper section labels and a reaction meme every 2–4 s. Hard cut to the full beat at about −3 dB, the loudest moment. Comment CTA with dancing aliens. | Clear promise in second 1, a visible checklist of parts, something new every few seconds, a payoff you wait for and hear |
| "FL ranked" speedrun (prodbycircus, ~49 s) | Deadpan persona treating beatmaking as esports | A speedrun timer on the seam between cam and screen. Seven seconds of near silence (keyboard only) to sell focus. The 808 run starts on the frame the timer stops. An absurd AI face-squish closer and a threat-joke CTA. | A clock to beat, a screenshot-able persona, a WTF ending people rewatch |
| A ChatGPT ASCII beat recreated literally (shonci, ~53 s) | Malicious compliance with AI | The AI's text pinned as a card over the piano roll, so source and result sit side by side. Honest spoken reactions, comic pauses before them, one whip transition. The beat builds in layers and ends at full level. | Relatable premise, every step is checkable, real reactions do the commentary |
| Paint hide-and-seek (shonci, ~34 s, gameplay) | Escalating "this shouldn't work" camouflage and a near miss | A new shot about every 3.4 s, punch-ins on the face, red circle and arrow, fast-forward icons for time skips, a persistent 2–3 word caption. Low booms on cuts and reactions. Ends on getting caught. | Stakes in 2 s, escalation, a "where is he?" game the viewer plays |
| An engine sound inside FL (shonci, ~15 s) | "Wait, what" novelty | The first spoken line is the whole pitch. One white flash into the plugin, then a single shot of gauges moving with the revs. | One idea, ends before it gets old, loops |

## Patterns across all five

1. **Frame 1 is the premise:** a meme, a challenge caption or a one-line pitch. Never a logo or an empty DAW.
2. **A persistent progress device:** section labels, a timer, a pinned source card, a short game caption. The viewer always knows where they are and what "done" looks like.
3. **Something new every 2–4 s:** a meme pop, a red circle or arrow, a punch-in on the face, a label change. Every pop has a sound.
4. **Audition parts during the build, then let the whole beat land.** The build plays single parts with quiet gaps (around −25 to −35 dB, sometimes a loud preview). The payoff is the first time the whole beat plays continuously, at −1 to −5 dB, often on a visible trigger such as the timer stopping or a hard cut to the channel rack.
5. **Reaction memes stand in for commentary:** 0.5–1.5 s, small to medium, a quick pop. They are judgements ("let him cook", a thumbs-up, an "L"), not decoration.
6. **Hand-drawn red circles and arrows** that scribble on, for "look at this".
7. **An absurd closer or a comment CTA phrased as a joke.**
8. **Cuts are hard and get a boom.** Across all five there is one whip and one white flash. Energy comes from content changes, not transition effects.
9. **A consistent persona.** The camera stays on for the reaction; a punch-in on the face is the main camera move.
10. **Length fits the idea:** about 15 s for one novelty, 30–35 s for a game, 50–60 s for a build with a payoff.

## Applying it to a "bad by hand, perfect with the plugin" demo

| Beat | Device |
| --- | --- |
| 0–1.5 s: the target image full frame, comment-style caption, a boom on frame 1 | Pattern 1 |
| Time-lapse of the hand attempt (minutes squeezed to seconds, with a fast-typing bed and a ▶▶ label) | Patterns 2 and 4 |
| The "cooked" reveal: red circle and arrow pop on, a reaction caption, a sad sting | Patterns 5 and 6 |
| The clean plugin demo: jump-cut clicks, escalating punch-ins on each click target, click foley, and the result landing on the final click | `ytmayze-vertical-plugin-demos` |
| Payoff: the target image over the plugin's result, an impact pump (black and white with a colour flash) and a boom, full beat | Pattern 4 and a short-impact preset |
| End on the beat at full level: a hard stop that loops. The creator cut the planned 🥀 sticker. | Patterns 7 and 10 |
