"""Pure Python checks. These run without Blender or a graphics card."""
import math
import tempfile
import unittest
import wave
from pathlib import Path

from src import motion as m, foley

ROOT = Path(__file__).resolve().parents[1]


class StageTests(unittest.TestCase):
    def test_grip_with_real_offsets(self):
        for f in range(m.CONTACT[0], m.CONTACT[1]+1):
            *_, wrist, angle, spread = m.arm(f)
            dx, dy = m.rotate(m.TIP, angle)
            self.assertEqual(spread, 0)
            self.assertLess(math.dist((wrist[0]+dx, wrist[1]+dy), m.plunger(f)), 1e-6)

    def test_stuck_button(self):
        self.assertEqual(m.travel(21), 0)
        self.assertEqual(m.travel(25), 13)
        self.assertEqual(m.travel(49), 13)
        self.assertEqual(m.travel(52), 0)

    def test_flight_has_gravity(self):
        ys = [m.bell(f)[1] for f in range(51, m.LAND)]
        self.assertLess(ys[1], ys[0])
        self.assertGreater(ys[-1], ys[-2])
        for a,b,c in zip(ys, ys[1:], ys[2:]):
            self.assertGreater(a-2*b+c, 0)

    def test_button_on_screen(self):
        for f in range(1,m.LAST+1):
            x,y = m.plunger(f)
            self.assertTrue(0 < x < m.WIDTH and 0 < y < m.HEIGHT, f)

    def test_sleeve_direction_defined(self):
        for f in range(1,m.LAST+1):
            a,b,c,_,_ = m.arm(f)
            self.assertGreater(min(math.dist(a,b), math.dist(b,c)), 1)

    def test_audio_and_export_lengths(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/'cue.wav'
            foley.score(p)
            for wav in [p, ROOT/'film'/'bell.wav']:
                with wave.open(str(wav),'rb') as w:
                    self.assertEqual(w.getframerate(), 48000)
                    self.assertEqual(w.getnchannels(), 2)
                    self.assertEqual(w.getnframes(), m.LAST*48000//m.FPS)

    def test_lesson_files(self):
        for name in ('film/Bell-Hop.blend', 'film/Bell-Hop.mp4','docs/index.html',
                     'docs/study.jpg','docs/preview.gif','docs/beats.png'):
            self.assertGreater((ROOT/name).stat().st_size, 1000)


if __name__ == '__main__':
    unittest.main()
