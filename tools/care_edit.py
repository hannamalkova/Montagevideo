"""'запускаю енергію турботи про себе в 2027 рік' reel: fast self-care cuts on the reference grid
-> remotion/public/care/edit.mp4 (caption and sound added in Remotion)."""
import subprocess, os
CUTS = [0, 0.333333, 0.633333, 1, 1.3, 1.63333, 1.93333, 2.26667, 2.56667, 2.86667, 3.2, 3.5, 3.8, 4.13333,
        4.43333, 4.73333, 5.03333, 5.33333, 5.63333, 6.03]
P, F = 'source/me/p/', 'work/f1scan/'
TOPZOOM = 'scale=1620:2880,crop=1080:1920:300:0,'   # push a centred face below the caption
SHOTS = [
    (P + 'f2_039.mp4', 1, ''), (P + 'f8_059.jpg', 0, ''), (P + 'f3_012.mp4', 3, ''), (P + 'f5_036.mp4', 4, ''),
    (F + 'f1_171.mp4', 2, TOPZOOM), (P + 'f8_244.jpg', 0, ''), (P + 'x_u2.mp4', 1.2, 'scale=1296:2304,crop=1080:1920:108:384,'), (P + 'f2_029.mp4', 4, ''),
    (P + 'f8_274.jpg', 0, ''), (P + 'f3_021.mp4', 4, ''), (P + 'f8_136.jpg', 0, ''), (P + 'f8_261.jpg', 0, ''),
    (P + 'f2_032.mp4', 2, ''), (P + 'f5_039.mp4', 6, ''), (F + 'f1_153.mp4', 2, ''), (P + 'f8_048.jpg', 0, ''),
    (P + 'f3_019.mp4', 3, ''), (F + 'f1_162.mp4', 4, ''), (P + 'f5_037.mp4', 2, ''),
]
assert len(SHOTS) == len(CUTS) - 1
GRADE = 'eq=contrast=1.04:saturation=0.97,unsharp=5:5:0.4'
os.makedirs('work/care', exist_ok=True)
lst = []
for i, ((src, t, pre), a, b) in enumerate(zip(SHOTS, CUTS, CUTS[1:])):
    n = round(b * 30) - round(a * 30); o = os.path.abspath(f'work/care/{i:02d}.mp4'); lst.append(f"file '{o}'")
    if src.endswith('.jpg'):
        inp = ['-loop', '1', '-i', src]
        vf = f"scale=1188:2112,zoompan=z='1+0.006*on':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30,"
    else:
        inp = ['-ss', str(t), '-i', src]; vf = pre
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-an', '-vf', vf + GRADE + ',fps=30,format=yuv420p',
                    '-frames:v', str(n), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', o], check=True)
open('work/care/list.txt', 'w').write('\n'.join(lst) + '\n')
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/care/list.txt',
                '-c', 'copy', 'remotion/public/care/edit.mp4'], check=True)
