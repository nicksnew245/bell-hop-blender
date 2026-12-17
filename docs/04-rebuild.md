[Home](../README.md) · [← Sound](03-sound-and-review.md) · Lesson 4 of 4

# Rebuild and remix

## Choose a route

The movie and offline study are ready to play after extraction. For direct edits, open `film/Bell-Hop.blend` and save a copy. For procedural edits, duplicate the whole repository. The commands below write into **film**, **docs** and **out**. Always run the builder in its own Blender process. It starts an empty scene and replaces the generated master. Direct edits to that master will be lost on a rebuild.

This example was built in Blender 4.3.2 with Cycles on CPU. Use that version for the closest API match. The external scripts were tested with Python 3.12. Encoding needs FFmpeg with libx264 and AAC. The GUI and the interactive lesson need no external Python packages. If the executables are outside PATH, replace the command names with their full paths. Windows users can substitute `py` for `python`.

## From the repository root

Check the packaged examples first. The tests cover frame timing, contact, flight, audio length and presence of teaching assets.

```sh
python -m unittest discover -s tests -v
```

Build the scene, reopen it, check contact and render the smaller proof images.

```sh
blender -b -t 8 --factory-startup --python-exit-code 1 -P build.py
blender -b film/Bell-Hop.blend -t 8 --python-exit-code 1 -P tools/verify.py
blender -b film/Bell-Hop.blend -t 8 --python-exit-code 1 -P tools/render.py -- --proof
```

Inspect `out/proof/`. The 33% proofs use two samples. The verification compares one evaluated mesh point to the button origin at frames 21–35, assuming the original camera, object names and fingertip topology. It does not measure hand anatomy, the thickness of the ink or the bell hitting the hair.

After approval, render all 96 full-resolution frames, encode and rerun the tests.

```sh
blender -b film/Bell-Hop.blend -t 8 --python-exit-code 1 -P tools/render.py
python tools/encode.py
python -m unittest discover -s tests -v
```

The encoder reads `out/frames/001.png` through `096.png` and `film/bell.wav`. It replaces the MP4, README GIF, four-panel image and 8 × 12 JPEG sheet used by the browser. It uses the external WAV rather than the Blender sequencer mix. Export any replacement mix to that path before encoding. If you move the WAV after building, the saved scene can still play the packed copy.

## Guided remix

**Easy.** Change the vest palette in `src/art.py`. Preserve the difference in brightness between RED and DARK. Rebuild and compare frames 1, 25 and 72. Does the red still stand out against the window?

**Intermediate.** Change the recovery in `head()` in `src/motion.py`. Start by changing the Y value at frame 76 from 169 to 175. A larger Y moves the head downward. The bell follows automatically after landing. Watch the change in apparent weight.

**Advanced.** In `bell()`, try changing the coefficient of `t*(1-t)` from 327 to 300. A smaller value lowers the arc. Check the frame where the rim first meets the hair and restore clearance if necessary. Revisit the foley timing and the eyes.

**Independent.** Replace the bell with a spring-loaded gift box lid. Keep the control origin at the bottom of the lid and remeasure the target. If you change shot length, update timing constants, beat markers, expression switches, WAV duration, proof frames, encoder tile dimensions, browser frame limits and tests together. This workshop intentionally fixes the example at 96 frames.

## Troubleshooting

- **Missing bpy** — run the builder and renderer through Blender. Only tests and the encoder use regular Python.
- **A blank or gray viewport** — enable camera view, try F12 and inspect the result. The shader uses flat emission.
- **The old motion is still in the viewer** — regenerate the PNG frames and run the encoder. Reload the local HTML file with its neighboring JPEG.
- **Timing looks slow in Blender** — check the MP4 to separate a slow viewport from a timing error.
- **Need to run slowly on a laptop** — lower the thread count after `-t` and start with the proof. Keep the full-quality export for the approved cut.
