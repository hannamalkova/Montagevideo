"""Tree-unboxing reel: box -> parts -> assembly -> fluffing -> reveal. Deeper, richer image
(contrast S-curve, a little more saturation and depth in the greens, sharpening, soft vignette);
skin kept natural. Silent (music added in Instagram). Writes output/tree_v1.mp4."""
import subprocess
G = ("eq=contrast=1.1:brightness=0.0:saturation=1.1:gamma=1.0,"
     "colorbalance=rs=0.015:bs=0.02:rm=0.02:bm=-0.02:rh=0.02:bh=-0.02,"
     "curves=all='0/0 0.12/0.09 0.5/0.51 0.88/0.91 1/1',unsharp=5:5:0.9,vignette=PI/7,format=yuv420p")
SEGS = [  # (clip, start, dur, speed)
    ('IMG_8651', 6.0, 1.6, 1), ('IMG_8650', 1.0, 1.4, 1),          # hook: playing with the garland
    ('IMG_8652', 3.5, 1.6, 1), ('IMG_8652', 8.0, 1.3, 1),          # opening the box
    ('IMG_8653', 1.0, 1.4, 1), ('IMG_8653', 33.0, 1.6, 1),         # first branches, the stand
    ('IMG_8654', 10.0, 1.4, 1.5), ('IMG_8655', 2.0, 1.4, 1), ('IMG_8656', 1.5, 1.2, 1),
    ('IMG_8657', 5.0, 1.4, 1.5), ('IMG_8658', 4.0, 1.2, 1.5), ('IMG_8659', 15.0, 1.4, 2),  # assembly
    ('IMG_8660', 6.0, 1.2, 1), ('IMG_8664', 6.0, 1.2, 1), ('IMG_8665', 12.0, 1.6, 1.5),   # fluffing
    ('IMG_8667', 0.5, 1.2, 1), ('IMG_8668', 1.5, 1.2, 1), ('IMG_8669', 0.5, 1.4, 1),      # close-ups
    ('IMG_8671', 2.0, 1.6, 1), ('IMG_8673', 3.0, 1.6, 1), ('IMG_8674', 1.4, 2.6, 1),      # reveal
]
parts = []
for i, (n, ss, d, sp) in enumerate(SEGS):
    p = f'work/tree/seg_{i:02d}.mp4'
    pre = f'setpts=PTS/{sp},' if sp != 1 else ''
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d * sp), '-i', f'source/tree/{n}.mp4',
                    '-an', '-vf', f'{pre}fps=30,{G}', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', p], check=True)
    parts.append(p)
open('work/tree/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/tree/list.txt',
                '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '13M', '-bufsize', '20M', '-an',
                '-movflags', '+faststart', 'output/tree_v1.mp4'], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'output/tree_v1.mp4'],
                     capture_output=True, text=True).stdout.strip())
