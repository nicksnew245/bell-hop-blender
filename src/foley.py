"""Small original sound effects. Requires only Python's standard library."""
import math
import random
import struct
import wave

from .motion import FPS, LAST, LAND

RATE = 48000


def score(path):
    rng = random.Random(72)
    mix = [0.0] * round(RATE * LAST / FPS)

    def note(frame, hz, seconds, gain, end=None, decay=6, noise=0):
        offset = round((frame - 1) * RATE / FPS)
        for j in range(min(int(seconds * RATE), len(mix)-offset)):
            t = j / RATE
            u = t / seconds
            phase = math.tau * t * (hz + .5 * ((end or hz)-hz)*u)
            sound = math.sin(phase) + noise*rng.uniform(-1, 1)
            env = min(1, j/68, (1-u)*40) * math.exp(-decay*u)
            mix[offset+j] += gain * env * sound

    # Two wooden pickup notes, then a false, mechanical click.
    note(1, 392, .23, .16, 386)
    note(8, 523, .21, .13)
    note(16, 800, .18, .046, 210, 1.4, .6)
    note(21, 205, .07, .19, 102, noise=.35)
    note(25, 1220, .048, .2, 390, noise=.8)
    note(25, 140, .14, .4, 64)
    note(37, 235, .17, .09, 610, 3)
    # Leave room for the audience to notice the silence.
    note(51, 132, .15, .35, 55, noise=.28)
    note(52, 238, .39, .15, 950, 2.7)
    note(56, 588, .55, .075, 345, 2, .18)
    note(LAND, 122, .20, .33, 45, noise=.15)
    for hz, vol in [(1046, .23), (1052, .12), (2458, .10), (3179, .05)]:
        note(LAND, hz, .99, vol, decay=4.8)
    note(85, 464, .085, .1, 812)
    with wave.open(str(path), 'wb') as w:
        w.setparams((2, 2, RATE, 0, 'NONE', ''))
        w.writeframes(b''.join(struct.pack('<hh', *([int(28000*math.tanh(s))]*2))
                               for s in mix))
