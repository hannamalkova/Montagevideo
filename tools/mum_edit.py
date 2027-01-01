"""'та сама мама… / інший день…' reel: six shots on the reference's cut grid -> remotion/public/mum/edit.mp4"""
import subprocess, os
CUTS = [0, 3.06667, 6.3, 9.2, 12.2333, 15.2667, 18.36]
S = 'work/f1scan/'
SHOTS = [  # (clip, start s, extra filter) — tired / happy alternating
    (S + 'f1_116.mp4', 13.8, ''),
    (S + 'f1_147.mp4', 17.5, ''),
    (S + 'f1_181.mp4', 4.0, ''),
    (S + 'f1_131.mp4', 1.5, 'eq=brightness=0.02:gamma=1.2:contrast=1.12:saturation=1.1,'),
    (S + 'f1_110.mp4', 19.5, 'eq=contrast=1.1:brightness=-0.02:gamma=0.97:saturation=1.08,curves=all=0/0 0.25/0.22 0.75/0.76 1/1,vignette=PI/6,'),
    (S + 'f1_105.mp4', 1.8, ''),
]
os.makedirs('work/mum', exist_ok=True)
lst = []
for i, ((src, t, f), a, b) in enumerate(zip(SHOTS, CUTS, CUTS[1:])):
    n = round(b * 30) - round(a * 30); o = os.path.abspath(f'work/mum/{i}.mp4'); lst.append(f"file '{o}'")
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-an', '-vf',
                    f + 'eq=contrast=1.03,unsharp=5:5:0.4,fps=30,format=yuv420p', '-frames:v', str(n),
                    '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', o], check=True)
open('work/mum/list.txt', 'w').write('\n'.join(lst) + '\n')
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/mum/list.txt',
                '-c', 'copy', 'remotion/public/mum/edit.mp4'], check=True)
