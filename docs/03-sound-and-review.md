[Home](../README.md) · [← Blender](02-blender.md) · Lesson 3 of 4 · [Next → Rebuild](04-rebuild.md)

# Hear the missing ding

Watch the [movie](../film/Bell-Hop.mp4) once without sound. Name the instant when you expect a bell. Play the shot with sound. The first tap gives a little contact noise and a dry mechanical click. The long, bright tone is reserved for the landing.

## Build the soundtrack

The [score](../src/foley.py) uses the Python standard library. It sums short sine sweeps with decaying volume, adds a little seeded noise for hard surfaces, then uses a soft limiter. Both channels carry the same mix. The exported [WAV](../film/bell.wav) is packed inside the Blender project too.

| Frame | Source | Direction |
|---|---|---|
| 1, 8 | Two short pitched notes | Announce the confident movement |
| 16, 21, 25 | Air, tap and click | Make the press tactile without giving away the payoff |
| 37 | Small rising squeak | Let the hand leave |
| 44–50 | Quiet | Give the absent response time to register |
| 51–56 | Low spring impulse, rising whistle and air | Separate takeoff from flight |
| 72 | Low thump plus four higher partials | Combine head impact with a bright metallic ring |
| 85 | Small upward chirp | Point to the final eye movement |

The sample offset for a one-based frame is `round((frame - 1) * sample_rate / fps)`. At 24 fps and 48 kHz there are 2,000 samples per frame. Frame 72 starts at sample 142,000, about 2.958 seconds. You can lead a motion by one frame to suggest its cause, as the spring does here.

**Experiment.** Move the four high notes at LAND to frame 25, leaving the low impact at 72. Listen to both versions. Does the second joke still work? Use a temporary copy of the project. A separate music-analysis package is unnecessary for this shot. If you use music on another project, mark phrase changes, choose which action deserves the accent, then check sync by ear.

## Check mechanics and meaning separately

| Symptom | First inspection | Fix to try |
|---|---|---|
| The hand slides | Compare the glove contact vertex with the button | Recalculate the wrist from the target for the whole contact range |
| Two lines form a black ring | Solo thumb, knuckles, cuff and rear palm | Remove duplicate boundary strokes and check additive shape weights |
| A triangle of sleeve shows through | Inspect the wrist between key poses | Extend the palm root beneath the cuff |
| The elbow looks like rubber | Hide interior details and watch the contour | Establish two masses, an elbow guide and a short inside fold |
| The arm covers an expression | Check depth and space in the camera | Move the sleeve behind the head or alter the silhouette |
| Impact sounds late | Step through the leading edge, not just the object center | Correct the arc or shift the sound to visible contact |
| A reaction feels mechanical | Compare eye, shoulder and hand timing | Lead with intent and let the larger gesture settle after it |
| The ending feels rushed | Watch once on a small screen | Keep the final change still long enough to understand |

Two actual revisions informed this exercise. Early poses let a shoulder cover the clerk’s cheek. Moving the sleeve behind the head freed the expression. The rotating bell also reached the hair early. Checking the rim rather than the center led to a higher approach. These fixes are visual judgments.

## Spend render time where it matters

1. Show five stills at the same scale. Ask what the person is trying to do. Avoid labels that give the answer away.
2. Render short windows around contact and impact. Watch once at normal speed and step the same frames at half speed. Slow review should use the existing frames.
3. See the action on a phone. Check negative space, line weight and the final reaction. Keep an old version for a same-frame comparison.
4. Reopen the saved scene and run the mechanical check. Inspect every transition with the camera lock unchanged.
5. Approve a small cast before creating variations. Render the full sequence once, retain the numbered frames and make viewing copies from them.

Use one concrete note per problem. “At 25 the thumb outline crosses the cuff. Keep the cuff behind the palm, then show me 23–27” gives the animator something testable.
