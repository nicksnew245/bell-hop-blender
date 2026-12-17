"""Render selected frames to a reproducible PNG sequence."""
from pathlib import Path
import sys
import bpy

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from src.motion import PROOFS
proof = '--proof' in sys.argv
s = bpy.context.scene
folder = root/'out'/('proof' if proof else 'frames')
folder.mkdir(exist_ok=True,parents=True)
s.render.use_sequencer = False
s.render.use_persistent_data = True
s.render.image_settings.compression = 10
if proof:
    s.render.resolution_percentage = 33
    s.cycles.samples = 2
for frame in PROOFS if proof else range(1,s.frame_end+1):
    target = folder/f'{frame:03d}.png'
    s.frame_set(frame)
    s.render.filepath = str(target)
    bpy.ops.render.render(write_still=True)
