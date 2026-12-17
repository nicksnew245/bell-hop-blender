"""Package PNGs and WAV. Run with the host Python, not the Blender console."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.motion import FPS, LAST


def encode(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS),
                    '-start_number', '1', '-i', 'out/frames/%03d.png', *args],
                   cwd=ROOT, check=True)


if __name__ == '__main__':
    for f in range(1, LAST+1):
        if not (ROOT/f'out/frames/{f:03}.png').exists():
            raise SystemExit(f'Missing frame {f}. Run tools/render.py first.')
    encode('-i', 'film/bell.wav', '-t', str(LAST/FPS), '-c:v', 'libx264',
           '-crf', '13', '-preset', 'medium', '-pix_fmt', 'yuv420p',
           '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', 'film/Bell-Hop.mp4')
    # GIF is a small silent poster. The study sheet keeps every frame.
    encode('-filter_complex', 'fps=12,scale=600:-1:flags=lanczos,split[a][b];'
           '[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=4',
           '-loop', '0', 'docs/preview.gif')
    encode('-vf', 'scale=480:270:flags=lanczos,tile=8x12', '-frames:v', '1',
           '-q:v', '2', 'docs/study.jpg')
    encode('-vf', 'select=eq(n\\,24)+eq(n\\,50)+eq(n\\,66)+eq(n\\,89),'
           'scale=512:288:flags=lanczos,tile=2x2', '-frames:v', '1', 'docs/beats.png')
