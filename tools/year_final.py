"""Match the upscaled year reel to the cut she made herself (copy_D15C...mp4): drop the frames she
removed (found by frame matching: edit frames 859-860 and 979-1002) and use her file's audio, which
already fits her cut. usage: year_final.py HER_CUT.mp4 [out]"""
import subprocess, sys
HER = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else 'output/year_v2.mp4'
DROP = [(859, 860), (979, 1002)]
sel = '+'.join(f'between(n,{a},{b})' for a, b in DROP)
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'work/year/edit_up.mp4', '-i', HER,
                '-filter_complex', f"[0:v]select='not({sel})',setpts=N/30/TB,format=yuv420p[v]",
                '-map', '[v]', '-map', '1:a', '-shortest',
                '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '13M', '-bufsize', '20M',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout)
