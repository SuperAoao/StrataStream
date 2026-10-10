"""Non-generative presentation edit; keeps detector output, including misses.

Usage: python3 edit_face_demo.py /path/to/ffmpeg /path/to/source.mp4
Outputs are local portfolio drafts; no files are published by this script.
"""
from pathlib import Path
import subprocess
import sys

ffmpeg, source = sys.argv[1:3]
out = Path(__file__).resolve().parent
regular = '/System/Library/Fonts/Supplemental/Arial.ttf'
bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'

def label(text, x, y, size, color='white', heavy=False):
    font = bold if heavy else regular
    return f"drawtext=fontfile='{font}':text='{text}':x={x}:y={y}:fontsize={size}:fontcolor={color}"

def render(name, filters, repeat=False):
    args = [ffmpeg, '-hide_banner', '-n']
    if repeat:
        args += ['-stream_loop', '2']
    args += ['-i', source, '-map', '0:v:0', '-an', '-vf', ','.join(filters),
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
             '-pix_fmt', 'yuv420p', '-r', '30', '-fps_mode', 'cfr', '-map_metadata', '-1',
             '-movflags', '+faststart', str(out / name)]
    subprocess.run(args, check=True)

# Original 1418x1874 picture remains unscaled, with captions outside it.
render('kv260-face-detection-clean-v3.mp4', [
    'setpts=PTS-STARTPTS', 'setsar=1',
    'pad=1418:2114:0:120:color=0x101820',
    label('KV260  /  FACE DETECTION', 48, 38, 44, heavy=True),
    label('KV260 inference demo | Hardware validation', 48, 2026, 30),
])

# Three repetitions, explicitly labelled, make the short clip easier to inspect.
render('kv260-face-detection-showcase-v3.mp4', [
    'setpts=PTS-STARTPTS', 'scale=-2:960', 'setsar=1',
    'pad=1920:1080:48:60:color=0x101820',
    'drawbox=x=836:y=150:w=72:h=5:color=0x53d6c7:t=fill',
    label('STRATASTREAM / HARDWARE VALIDATION', 836, 100, 24, '0x53d6c7', True),
    label('Face detection.', 836, 203, 66, heavy=True),
    label('On the KV260.', 836, 288, 66, heavy=True),
    label('Edge inference + network playback', 840, 416, 34),
    label('A working hardware milestone.', 840, 468, 30, '0xb7c5d3'),
    label('Building toward reliable video systems.', 840, 520, 30, '0xb7c5d3'),
    'drawbox=x=840:y=608:w=930:h=1:color=0x344554:t=fill',
    label('INPUT', 840, 663, 20, '0x53d6c7', True),
    label('H.264 video', 840, 702, 28),
    label('PROCESSING', 1190, 663, 20, '0x53d6c7', True),
    label('KV260 inference', 1190, 702, 28),
    label('VIEWING', 1570, 663, 20, '0x53d6c7', True),
    label('RTSP player', 1570, 702, 28),
    label('Short capture repeated 3 times at original speed.', 840, 859, 25, '0xb7c5d3'),
    label('StrataStream / Building in public', 840, 1005, 23, '0xb7c5d3'),
], repeat=True)
