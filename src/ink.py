"""Flat Blender artwork. Each drawing is a native mesh in the XY plane."""
import re
from math import cos, sin, tau
import bpy

INK = '241933'
WHITE = 'fff9e9'
STEP = .002
materials = {}


def color(hexcode):
    def channel(i):
        s = int(hexcode[i:i+2], 16)/255
        return s/12.92 if s <= .04045 else ((s+.055)/1.055)**2.4
    return tuple(channel(i) for i in (0, 2, 4)) + (1,)


def paint(code):
    if code in materials:
        return materials[code]
    m = bpy.data.materials.new('#'+code)
    m.diffuse_color = color(code)
    m.use_nodes = True
    nodes = m.node_tree.nodes
    nodes.clear()
    emission = nodes.new('ShaderNodeEmission')
    emission.inputs[0].default_value = color(code)
    m.node_tree.links.new(emission.outputs[0], nodes.new('ShaderNodeOutputMaterial').inputs[0])
    materials[code] = m
    return m


def group(name, depth, parent=None, x=0, y=0):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    o.empty_display_size = 5
    o.parent = parent
    o.location = (x, -y, depth)
    return o


def oval(x, y, a, b=None):
    return [(x+a*cos(i*tau/64), y+(b or a)*sin(i*tau/64)) for i in range(64)]


def path(p):
    """Absolute points, L lines, Q quadratic and C cubic Bezier segments."""
    if not isinstance(p, str):
        return p
    tokens = iter(re.findall(r'[LQC]|-?[0-9.]+', p))
    def point():
        return float(next(tokens)), float(next(tokens))
    points = [point()]
    for op in tokens:
        a, b = points[-1], point()
        if op == 'L':
            points.append(b)
            continue
        c = point()
        if op == 'C':
            d = point()
        for j in range(1, 17):
            t = j/16
            u = 1-t
            if op == 'Q':
                points.append(tuple(u*u*a[k]+2*u*t*b[k]+t*t*c[k] for k in (0, 1)))
            elif op == 'C':
                points.append(tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k]
                                    for k in (0, 1)))
            else:
                raise ValueError(op)
    if points[-1] == points[0]:
        points.pop()
    return points


def geometry(points, width=0, loop=True):
    p = path(points)
    if not width:
        return [(x, -y, 0) for x, y in p], [tuple(range(len(p)))]
    vertices, faces = [], []
    # Stroke a path as overlapping quads with round disks at each joint.
    def add(coords):
        i = len(vertices)
        vertices.extend((x, -y, 0) for x, y in coords)
        faces.append(tuple(range(i, len(vertices))))
    r = width/2
    for i, (x, y) in enumerate(p):
        add([(x+r*cos(tau*j/10), y+r*sin(tau*j/10)) for j in range(10)])
        if i or loop:
            a, b = p[i-1]
            delta = complex(x-a, y-b)
            n = delta*1j*r / max(abs(delta), 1e-8)
            u, v = n.real, n.imag
            add([(a+u, b+v), (x+u, y+v), (x-u, y-v), (a-u, b-v)])
    return vertices, faces


class Pen:
    def __init__(self, parent):
        self.parent = parent
        self.z = 0

    def mesh(self, name, points, code, width=0, loop=True):
        verts, faces = geometry(points, width, loop)
        m = bpy.data.meshes.new(name)
        m.from_pydata(verts, [], faces)
        m.update()
        m.materials.append(paint(code))
        o = bpy.data.objects.new(name, m)
        bpy.context.scene.collection.objects.link(o)
        o.parent = self.parent
        self.z += STEP
        o.location.z = self.z
        return o

    def draw(self, p, col, w=4, edge=INK, name='Fill'):
        obj = self.mesh(name, p, col)
        if w:
            self.mesh(name+' ink', p, edge, w)
        return obj

    def dot(self, x, y, a, b, col, w=0, edge=INK):
        return self.draw(oval(x, y, a, b), col, w, edge)

    def line(self, p, w=3, col=INK):
        return self.mesh('Stroke', p, col, w, False)

    def rect(self, x, y, w, h, col):
        self.draw([(x,y), (x+w,y), (x+w,y+h), (x,y+h)], col, 0)


def deform(obj, shapes, width=0, loop=True):
    """Absolute mesh keys. One matching topology per different drawing."""
    last = None
    index = -1
    for frame, shape in enumerate(shapes, 1):
        if last != shape:
            k = obj.shape_key_add(name='Pose %02d' % frame, from_mix=False)
            data = obj.data.shape_keys
            data.use_relative = False
            k.interpolation = 'KEY_LINEAR'
            coords, _ = geometry(shape, width, loop)
            assert len(coords) == len(k.data)
            k.data.foreach_set('co', [v for p in coords for v in p])
            index += 1
            last = shape
        data.eval_time = 10*index
        data.keyframe_insert('eval_time', frame=frame)
