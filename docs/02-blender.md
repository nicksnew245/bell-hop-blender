[Home](../README.md) · [← Story](01-story.md) · Lesson 2 of 4 · [Next → Sound and review](03-sound-and-review.md)

# A hand that makes contact

## Tour the saved project

Open [Bell-Hop.blend](../film/Bell-Hop.blend) in Blender. Work on a duplicate. Switch to the active camera with Numpad 0 if needed. Overlays start hidden. To see controls use the viewport overlays toggle and select named parents in the Outliner. The camera render is the color reference. The scene plays without executing the Python builder.

| Find in the Outliner | Inspect | Frames |
|---|---|---|
| Head | Parent of the face, hair and five expression groups | 31–33, 52–53, 72–85 |
| Vest, Bracing glove | Weight shift against a planted hand | 10, 26, 55 |
| Elbow and sleeve | Absolute mesh shapes for two segments and an inner fold | 12, 25, 55 |
| Hand → Glove | Point and Spread shape keys, with matching line drawings | 52–53 |
| Cuff | Rotation between forearm direction and hand direction | 12–25 |
| Flying bell → Button | Delayed spring travel relative to the dome | 21–52 |
| Ring | Two pairs of short hand-drawn accent marks | 72–75 |

**First edit without code.** Duplicate the file. Select the Head empty. Open the Graph Editor and isolate Z Euler Rotation. Select a short run of its keys around frames 40–51. Use proportional editing with a smooth falloff to give the head a slightly stronger curious tilt. Keep the surrounding keys intact. Compare frames 35, 43, 51 and 55. Check the hair against the glove and the collar against the cheek. Undo if you see a visible jump.

## How to draw in this scene

In [art.py](../src/art.py) drawings sit in the camera’s XY plane. X goes right, drawing Y goes down. The helper converts Y to negative Blender Y. Increasing Z puts a piece closer to the camera. The face sits in front of the sleeve, and the hand in front of the face. At the impact the bell passes in front of the hair. Changing a single depth can change which contour owns an edge.

Each `Pen` builds real meshes. It accepts absolute point pairs and line, quadratic or cubic segments. Here is a practice badge you can insert near the end of `lobby()` in your copy.

```python
badge = Pen(group('Practice badge', 14))
badge.draw('275 327 Q290 312 305 327 L290 345', GOLD, 2)
badge.dot(290, 329, 3, 3, WHITE)
```

Close filled silhouettes implicitly. Use an open line for a crease. Reserve the heaviest weight for the outer contour, then make expression lines a little thinner. Dark colored ink, one shadow and a single clear highlight are usually enough. Flat emission materials avoid lighting changes between drawings.

## Build the limb from the contact backward

1. Set the point on the button first. During 21–35, the fingertip and button top must coincide. The index in the Point drawing ends at local (78, 34). The hand is unrotated during contact, so the wrist is the target minus that offset.
2. For a rotated hand, subtract the **rotated** tip offset. In [motion.py](../src/motion.py) use `dx, dy = rotate(TIP, angle)`. Then set `wrist = (px-dx, py-dy)`. A different hand drawing needs a new contact vertex.
3. Set the shoulder from the torso. Draw the elbow’s own arc. Two tapered shapes meet there. Their outline layers are behind both fills, so no black seam cuts through the joint. The short fold suggests where the arm bends.
4. Let the glove overlap the wrist under the cuff. The cuff direction blends 54% forearm direction with 46% palm direction. Watch the result through rotation. A detached cuff usually signals the wrong pivot or missing overlap.
5. Release the hand on its own arc. The button stays depressed. Returning along exactly the same path can look like reversed footage.

The drawing is intentionally foreshortened. This is a posed two-segment arm with a sampled elbow, not a constant-length skeleton. For many camera angles build a separate joint chain with a bend guide, use IK to hold a target and FK for a loose swing, match both poses at a switch, and redraw extreme bends when the outline fails.

## A second exercise for a gripping hand

Draw a handle. Split the drawing into rear palm, handle, near fingers and thumb. Overlap the palm beneath the cuff. Let the leading finger touch, the following pair curl one beat later and the thumb close last. Release in the opposite order. Keep just one outline on a shared boundary. Inspect the fist at peak strain with all internal lines hidden. The outline should still read as a grip.

If Closed and Loaded are both full poses relative to Open, setting both sliders to one adds both displacements. For example, a point at 10 in Open, 16 in Closed and 18 in Loaded would land at 24. Blend between the two poses or use a corrective that contains only the extra change from Closed. A marker check can pass while these lines fold over each other.

## When to hold and when to ease

Use a firm hold on the stuck button and an abrupt replacement for the surprised hand. Ease the head into the wait. In flight, horizontal position changes linearly while the vertical changes follow a parabola. The rim turns independently. Follow the arc with the pupils, then leave the final up-glance on screen. Do not smooth every part of the shot equally.

**Editing limit.** Poses are sampled at 24 fps. The sleeve’s absolute keys, cuff and finger shape keys are separate. Moving one object in the saved file does not update the others. To redesign an entire reach, change `arm()` and rebuild from a copy. The interactive study in this repository will continue to show the original version until you re-encode the sprite sheet.
