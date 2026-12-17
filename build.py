"""Run in a fresh process with blender -b --factory-startup -P build.py"""
import math
import sys
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from src import art, foley, motion
from src.ink import group, Pen

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = 'Bell Hop'
scene.render.engine = 'CYCLES'
scene.cycles.samples = 6
scene.cycles.max_bounces = 0
scene.cycles.use_denoising = False
scene.render.fps = motion.FPS
scene.frame_end = motion.LAST
scene.view_settings.view_transform = 'Standard'
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.filepath = '//frames/'
camera = bpy.data.cameras.new('Stage')
camera.type = 'ORTHO'
camera.ortho_scale = motion.WIDTH
camera.clip_end = 2000
cam = bpy.data.objects.new('Shot', camera)
scene.collection.objects.link(cam)
cam.location = (320, -180, 600)
scene.camera = cam
art.lobby()
bell, button = art.brass()
vest, brace, head, faces, eyes = art.clerk()
cuff = art.sleeve()
hand, hand_keys = art.glove()
tip = group('Tip contact', 0, hand, *motion.TIP)
rays = group('Ring', 24)
p = Pen(rays)
for side in (-1,1):
    p.draw([(76*side,-26),(89*side,-46),(96*side,-40)],'fffed2',0)
    p.draw([(79*side,-15),(100*side,-23),(102*side,-17)],'fffed2',0)


def pose(obj, x, y, angle=0):
    obj.location.xy = (x,-y)
    obj.rotation_euler.z = -math.radians(angle)
    obj.keyframe_insert('location', frame=f)
    obj.keyframe_insert('rotation_euler', index=2, frame=f)


def show(obj, yes):
    obj.scale = (1,1,1) if yes else (0,0,1)
    obj.keyframe_insert('scale',frame=f)


for f in range(1, motion.LAST+1):
    hx, hy, tilt = motion.head(f)
    bx, by, angle = motion.bell(f)
    shoulder, elbow, wrist, turn, spread = motion.arm(f)
    pose(head,hx,hy,tilt)
    pose(vest,shoulder[0]-50,shoulder[1]-37,tilt*.42)
    pose(brace,155+.18*(hx-220),282)
    pose(bell,bx,by,angle)
    pose(button,0,-80+motion.travel(f))
    pose(rays,bx,by)
    show(rays, 72 <= f <= 75)
    pose(hand,*wrist,turn)
    d = complex(*wrist)-complex(*elbow)
    direction = d/abs(d)*.54 + complex(*motion.rotate((1,0),turn))*.46
    pose(cuff,*wrist,math.degrees(math.atan2(direction.imag,direction.real)))
    for k in hand_keys:
        k.value = spread
        k.keyframe_insert('value',frame=f)
    # A fast expression switch is intentional. Let the whole body settle later.
    expression = (0 if f<32 else 1 if f<53 else 2 if f<72 else
                  3 if f<76 else 1 if f<82 else 4 if f<85 else 1)
    for i, face in enumerate(faces):
        show(face,i==expression)
    for pupil,x,style in eyes:
        dx, dy = bx-hx, by-hy
        distance = math.hypot(dx,dy)
        px,py = 10*dx/distance,10*dy/distance
        if 76 <= f < 85:
            px,py = 0,4
        pose(pupil,x+px,9+py)

for f,name in motion.MARKS.items():
    scene.timeline_markers.new(name,frame=f)
for obj in scene.objects:
    if obj.animation_data:
        for curve in obj.animation_data.action.fcurves:
            for key in curve.keyframe_points:
                key.interpolation = 'CONSTANT' if curve.data_path=='scale' else 'LINEAR'
scene.frame_set(1)
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        v = area.spaces.active
        v.region_3d.view_perspective = 'CAMERA'
        v.overlay.show_overlays = False
        v.shading.light = 'FLAT'
        v.shading.color_type = 'MATERIAL'
out = ROOT/'film'
out.mkdir(exist_ok=True)
foley.score(out/'bell.wav')
editor = scene.sequence_editor_create()
strips = editor.strips if hasattr(editor,'strips') else editor.sequences
audio = strips.new_sound('Original Foley',str(out/'bell.wav'),1,1)
bpy.ops.file.pack_all()
audio.sound.filepath = '//bell.wav'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Bell-Hop.blend'),compress=True,relative_remap=False)
