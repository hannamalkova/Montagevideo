"""'план на 2027' reel: cut her clips (and caption-cleaned product shots from the reference) to the
reference's cut grid -> remotion/public/me/edit.mp4 (caption and sound are added in Remotion)."""
import subprocess, os
CUTS = [0, 0.1, 0.2, 0.3, 0.866667, 1.03333, 1.2, 1.36667, 1.53333, 1.7, 1.86667, 2.03333, 2.16667, 2.3, 2.46667,
        2.63333, 2.76667, 2.93333, 3.1, 3.26667, 3.43333, 3.6, 3.73333, 3.86667, 4.06667, 4.2, 4.4, 4.53333, 4.7,
        4.83333, 5.03333, 5.2, 5.33333, 5.5, 5.63333, 5.83333, 6, 6.13333, 6.4, 6.53333, 6.7, 7.03]
P, R = 'source/me/p/', 'work/ref10/prod/'
SHOTS = [  # (file, start s) — one per cut; ref product shots start at 0
    (P + 'x_first.mp4', 4), (P + 'f7_008.mp4', 2), (R + 's02.mp4', 0), (P + 'f7_035.mp4', 7),
    (P + 'f5_036.mp4', 3.5), (P + 'f4_002.mp4', 0.5), (P + 'f2_039.mp4', 1), (R + 's07.mp4', 0),
    (P + 'f7_015.mp4', 6), (R + 's09.mp4', 0), (P + 'f5_041.mp4', 4), (P + 'f2_033.mp4', 3),
    (P + 'f7_011.mp4', 1), (R + 's13.mp4', 0), (P + 'f2_014.jpg', 0), (P + 'f3_012.mp4', 3),
    (P + 'f7_019.mp4', 2), (P + 'f5_018.jpg', 0), (P + 'f3_010.mp4', 3), (R + 's19.mp4', 0),
    (P + 'f7_010.mp4', 5), (P + 'f2_010.jpg', 0), (P + 'f5_039.mp4', 6), (P + 'f7_025.mp4', 2),
    (R + 's24.mp4', 0), (P + 'f2_029.mp4', 4), (P + 'f2_009.jpg', 0), (P + 'f3_019.mp4', 3),
    (R + 's29.mp4', 0), (P + 'f7_017.mp4', 1), (P + 'f5_032.mp4', 5), (P + 'f7_014.mp4', 3),
    (P + 'f2_044.mp4', 2), (P + 'f5_031.mp4', 1), (R + 's34.mp4', 0), (P + 'f3_038.mp4', 0.5),
    (P + 'f2_041.mp4', 0.3), (P + 'f7_020.mp4', 30), (R + 's38.mp4', 0), (P + 'f4_003.mp4', 3),
    (P + 'f7_035.mp4', 14.5),
]
assert len(SHOTS) == len(CUTS) - 1
GRADE = 'eq=contrast=1.04:saturation=0.96:gamma=1.02,unsharp=5:5:0.4'
os.makedirs('work/me/seg', exist_ok=True)
lst = []
for i, ((src, t), a, b) in enumerate(zip(SHOTS, CUTS, CUTS[1:])):
    n = round(b * 30) - round(a * 30)
    o = f'work/me/seg/{i:02d}.mp4'; lst.append(f"file '{os.path.abspath(o)}'")
    if src.endswith('.jpg'):   # photo: slow push-in
        inp = ['-loop', '1', '-i', src]
        vf = f"scale=1188:2112,zoompan=z='1+0.004*on':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30,{GRADE}"
    else:
        inp = ['-ss', str(t), '-i', src]
        vf = 'null' if src.startswith(R) else GRADE
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-an', '-vf', vf + ',fps=30,format=yuv420p',
                    '-frames:v', str(n), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', o], check=True)
open('work/me/seg/list.txt', 'w').write('\n'.join(lst) + '\n')
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/me/seg/list.txt',
                '-c', 'copy', 'remotion/public/me/edit.mp4'], check=True)
print('frames', subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=nb_read_frames',
      '-of', 'csv=p=0', 'remotion/public/me/edit.mp4'], capture_output=True, text=True).stdout)
