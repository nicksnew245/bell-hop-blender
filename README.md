# Bell Hop

**Learn 2D character animation in Blender by taking apart a four-second silent comedy.**

A hotel clerk rings the desk bell. Nothing happens. Then the bell rings the clerk.

![A clerk presses a brass bell. It gets stuck, springs off the counter and lands on their head.](docs/preview.gif)

[Film with original sound](film/Bell-Hop.mp4) · [Editable Blender scene](film/Bell-Hop.blend) · [Start the lesson](docs/01-story.md)

## Start in five minutes

1. Download and extract this repository. Open `film/Bell-Hop.mp4` in a player. Watch once muted and once with the sound on. The loop above is a reduced 12 fps preview.
2. Open **docs/index.html** from the extracted folder in a browser. Leave `study.jpg` next to it. Use the arrow keys to step, Space to play and the beat buttons to jump. No server, login or installation is needed. The browser view is silent.
3. In Blender, open **film/Bell-Hop.blend**. Press Space to play. Stop at frame 25 and press F12 to see the finished colors. Use the timeline markers to find the surprise.
4. Try a tiny change. At frame 85, select the **Head** empty in the Outliner, rotate it a few degrees around Z and insert a rotation key. Step through 84–86. One key surrounded by sampled poses causes a pop. Undo the experiment. The [Blender guide](docs/02-blender.md) shows how to change a whole motion.

The movie is 1920 × 1080, 24 fps, 96 frames. The project uses native planar meshes, pose changes, shape keys, a fixed orthographic camera and a packed stereo sound strip. No paid plugins, model downloads or image-generation services. Tested with Blender 4.3.2. Only the optional rebuild needs command-line tools.

## Workshop

| Lesson | What you’ll make |
|---|---|
| [01 · Write and stage the joke](docs/01-story.md) | A one-sentence reversal, beat sheet and three distinct acting poses |
| [02 · Draw and animate in Blender](docs/02-blender.md) | Layered characters, a readable elbow, a planted fingertip and a free return arc |
| [03 · Time sound and inspect a shot](docs/03-sound-and-review.md) | Original effects, a contact check, a visual review and a revision plan |
| [04 · Rebuild and remix](docs/04-rebuild.md) | A local proof, full render and your own variation |
| [Direct an AI collaborator](templates/director.md) | A scoped prompt, proof milestones and a stop rule |
| [Plan a new scene](templates/shot.csv) | A beat sheet you can copy into a spreadsheet |

## How the shot works

![Four key drawings showing button contact, the delayed reaction, the airborne bell and the final look](docs/beats.png)

| Top left · 25 | Top right · 51 | Bottom left · 67 | Bottom right · 90 |
|---|---|---|---|
| A dry click | The pause ends | The rim clears the hair | Only the eyes have moved |

The most useful test in this project is a pair of questions. Does the fingertip stay attached? Does it *look* as if someone pressed the button? A script can answer the first. The second requires watching the drawing, the anticipation and the release.

## For developers

- [Motion](src/motion.py) contains the action, contact constraint and flight path in ordinary Python. Change a beat here first.
- [Drawing](src/art.py) defines the hotel, clerk and prop. [Ink](src/ink.py) builds layered Blender meshes and their shape keys.
- [Sound](src/foley.py) synthesizes the entire track. [Build](build.py) assembles and keys the scene.
- [Verify](tools/verify.py) compares a real glove vertex with the button in camera space. [Tests](tests/test_workshop.py) run with `python -m unittest discover -s tests -v`.
- [Contributing](CONTRIBUTING.md) includes three first projects. [Publishing](PUBLISH.md) covers sharing a copy on GitHub.

This is a teaching rig for one front-facing shot. Sleeve deformations are sampled into the saved scene. Moving the wrist alone will not automatically solve the arm. The supplied Python source makes the relationships editable.

## Credits

This AI-assisted workshop uses a new character, set, action and synthesized score built for this example. No reference footage, franchise models, music samples or credentials are distributed. The visual style uses familiar limited-animation techniques. See [LICENSE](LICENSE) for the terms included with this project.
