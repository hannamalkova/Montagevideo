"""'трендовий різдвяний декор': quick ~1 s cuts like the tinsel-decor reference — branches,
laying out and hanging the tinsel, the finished silver trees, her joy. Original colours, silent."""
import subprocess
SEGS = [  # (clip, start, dur)
    ('IMG_8198', 6.5, 1.3), ('IMG_8197', 2.5, 0.9), ('IMG_8196', 1.0, 0.9), ('IMG_8199', 5.5, 1.1),
    ('IMG_8200', 1.5, 1.0), ('IMG_8202', 20.0, 1.0), ('IMG_8210', 20.0, 1.0), ('IMG_8204', 8.0, 1.2),
    ('IMG_8205', 30.0, 1.0), ('IMG_8208', 40.0, 1.2), ('IMG_8206', 60.0, 1.0), ('IMG_8207', 30.0, 1.0),
    ('IMG_8211', 1.0, 1.2), ('IMG_8212', 1.5, 1.0), ('IMG_8371', 1.0, 1.5), ('IMG_8373', 2.5, 1.5),
    ('IMG_8374', 0.3, 1.5), ('IMG_8215', 2.0, 1.3), ('IMG_8376', 4.0, 2.0),
]
parts = []
for i, (n, ss, d) in enumerate(SEGS):
    p = f'work/trend/seg_{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f'source/trend/{n}.mp4',
                    '-an', '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', p], check=True)
    parts.append(p)
open('work/trend/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/trend/list.txt',
                '-c', 'copy', 'remotion/public/trend/base.mp4'], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'remotion/public/trend/base.mp4'],
                     capture_output=True, text=True).stdout.strip())
