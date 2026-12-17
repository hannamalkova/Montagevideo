"""Balcony fairy-lights reel (refs: couple decorating the balcony). Hard cuts like the refs,
original colours (no grade), silent. Writes remotion/public/bal/base.mp4."""
import subprocess
SEGS = [  # (clip, start, dur)
    ('IMG_7776', 0.5, 2.5),   # her in the doorway, evening
    ('IMG_7777', 60.0, 2.0),  # him untangling the garland
    ('IMG_7781', 13.0, 2.5),  # the two of them, lights in her hands
    ('IMG_7779', 1.0, 2.0),   # him hanging the lights, close
    ('IMG_7778', 143.5, 2.5), # she laughs while they hang it
    ('IMG_7785', 0.5, 2.0),   # her at the glowing window
    ('IMG_7787', 1.0, 2.5),   # laughing with a strand of lights
    ('IMG_7788', 4.5, 2.0),   # lights in her hands
    ('IMG_7789', 4.0, 2.3),   # turns with a smile
    ('IMG_7783', 10.0, 3.0),  # kiss under the lights
    ('IMG_7784', 20.0, 2.5),  # hug
    ('IMG_7790', 2.5, 3.0),   # her spinning in front of the lit window
    ('IMG_7783', 21.0, 3.0),  # hug, wide
]
parts = []
for i, (n, ss, d) in enumerate(SEGS):
    p = f'work/bal/seg_{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f'source/bal/{n}.mp4',
                    '-an', '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', p], check=True)
    parts.append(p)
open('work/bal/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/bal/list.txt',
                '-c', 'copy', 'remotion/public/bal/base.mp4'], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'remotion/public/bal/base.mp4'],
                     capture_output=True, text=True).stdout.strip())
