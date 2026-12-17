"""One-based frames. Stage coordinates run right and DOWN, in drawing units."""
from math import cos, sin, radians

FPS, LAST = 24, 96
WIDTH, HEIGHT = 640, 360
CONTACT = (21, 35)
LAND = 72
PROOFS = (1, 12, 21, 25, 35, 40, 51, 53, 54, 55, 56, 58, 61, 64, 67, 70, 72, 76, 87, 96)
MARKS = {
    1: "Ready", 12: "Aim", 21: "Touch", 25: "Click", 36: "Peel",
    43: "Wait", 52: "Spring", 61: "Flight", LAND: "Ding", 85: "Look up"
}


def tween(f, *keys):
    """Convenience easing for small accents. Use explicit keys at impacts."""
    if f <= keys[0][0]:
        return keys[0][1]
    for (a, u), (b, v) in zip(keys, keys[1:]):
        if f <= b:
            t = (f - a) / (b - a)
            return u + (v - u) * t * t * (3 - 2 * t)
    return keys[-1][1]


def rotate(point, angle):
    x, y = point
    a = radians(angle)
    return x*cos(a) - y*sin(a), y*cos(a) + x*sin(a)


def head(f):
    x = tween(f, (1, 220), (10, 212), (22, 232), (26, 235), (33, 232),
              (43, 217), (51, 217), (56, 197), (61, 204), (71, 221), (77, 221))
    y = tween(f, (1, 158), (10, 148), (21, 163), (26, 172), (31, 165),
              (43, 159), (51, 159), (55, 175), (61, 175), (69, 193),
              (71, 196), (72, 210), (76, 169), (80, 180), (84, 177))
    tilt = tween(f, (1, -6), (12, -10), (24, 7), (32, 4), (43, 12),
                 (51, 12), (56, -12), (64, -4), (70, 0))
    return x, y, tilt


def bell(f):
    """The local origin is the bottom of the brass skirt."""
    if f <= 51:
        return 456, 265, 0
    if f < LAND:
        t = (f - 51) / (LAND - 51)
        # Linear horizontal velocity, constant downward acceleration.
        return 456 - 235*t, 265 - 149*t - 327*t*(1-t), -17*sin(2*3.14159265*t)
    x, y, _ = head(f)
    return x, y-75-tween(f, (72, 0), (75, 4), (78, 0)), tween(
        f, (72, 0), (74, -7), (78, 4), (82, 0))


def travel(f):
    """Stuck plunger. Its spring comes free long after the hand leaves."""
    return tween(f, (21, 0), (25, 13), (50, 13), (52, 0), (60, 5), (65, 6), (72, 0))


def plunger(f):
    x, y, angle = bell(f)
    dx, dy = rotate((0, -80 + travel(f)), angle)
    return x+dx, y+dy


# The three hand silhouettes share the same wrist origin.
TIP = (78, 34)


def arm(f):
    """Return shoulder, elbow, wrist, clockwise hand angle and finger spread."""
    hx, hy, _ = head(f)
    shoulder = (270 + .55*(hx-220), 238 + .50*(hy-158))
    elbow = (
        tween(f, (1, 313), (11, 307), (21, 333), (26, 337), (35, 333),
              (43, 316), (51, 316), (56, 302), (63, 313), (73, 316), (81, 308)),
        tween(f, (1, 228), (12, 212), (21, 222), (26, 234), (35, 228),
              (43, 224), (51, 224), (55, 253), (63, 246), (72, 260), (80, 245)))
    if CONTACT[0] <= f <= CONTACT[1]:
        px, py = plunger(f)
        wrist = (px-TIP[0], py-TIP[1])
    else:
        wrist = (
            tween(f, (1, 337), (10, 330), (17, 368), (21, 378), (35, 378),
                  (43, 347), (51, 347), (55, 315), (59, 323), (64, 339), (72, 344), (82, 334)),
            tween(f, (1, 160), (11, 137), (17, 132), (21, 151), (25, 164),
                  (35, 164), (40, 137), (44, 146), (51, 146), (55, 230), (58, 236),
                  (65, 194), (72, 221), (78, 190), (84, 201)))
    angle = tween(f, (1, -54), (10, -76), (15, -41), (19, -5), (21, 0),
                  (35, 0), (41, -35), (44, -29), (51, -29), (56, -68),
                  (65, -52), (72, -18), (78, -42), (84, -35))
    spread = tween(f, (52, 0), (53, 1), (65, 1), (73, 1), (79, 1))
    return shoulder, elbow, wrist, angle, spread
