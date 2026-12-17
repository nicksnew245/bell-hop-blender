"""Run on the saved blend. Verify the actual mesh and the target in camera space."""
from pathlib import Path
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.motion import CONTACT, FPS, LAST, TIP

s = bpy.context.scene
assert s.frame_end == LAST and s.render.fps == FPS
assert bpy.data.sounds[0].packed_file, 'Missing packed audio'
assert not bpy.data.libraries, 'Unexpected external library'


def pixel(point):
    v = world_to_camera_view(s, s.camera, point)
    return complex(v.x*1920, (1-v.y)*1080)


# Select a real outline vertex of the glove rather than two co-parented helpers.
o = s.objects['Glove']
i = next(v.index for v in o.data.vertices if (v.co.x, -v.co.y) == TIP)
gaps = []
for f in range(CONTACT[0], CONTACT[1]+1):
    s.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    glove = o.evaluated_get(dg)
    hand = pixel(glove.matrix_world @ glove.data.vertices[i].co)
    target = pixel(s.objects['Button'].matrix_world.translation)
    gaps.append(abs(hand-target))

print('Contact samples:', len(gaps), 'max projected gap in pixels:', max(gaps))
assert max(gaps) < 0.1, 'Inspect glove position in camera view'
