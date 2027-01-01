"""Turn a folder zip of iPhone footage into small working copies, one file at a time (disk is tight):
videos -> 1080x1920 30 fps H.264 (portrait crop, sound kept), photos -> 1080x1920 JPEG (crop to fill).
usage: zip_proxies.py ZIP OUTDIR PREFIX   (deletes nothing; caller removes the zip afterwards)"""
import sys, zipfile, subprocess, os
from PIL import Image, ImageOps
zp, out, pre = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
z = zipfile.ZipFile(zp)
VF = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,format=yuv420p"
for k, info in enumerate(z.infolist()):
    name = info.filename
    if name.endswith('/'): continue
    ext = name.rsplit('.', 1)[-1].lower()
    base = f'{out}/{pre}_{k:03d}'
    if ext in ('mov', 'mp4'):
        if os.path.exists(base + '.mp4'): continue
        tmp = f'{out}/_tmp.{ext}'
        with z.open(info) as src, open(tmp, 'wb') as dst:
            while (b := src.read(1 << 24)): dst.write(b)
        r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', tmp, '-vf', VF, '-c:v', 'libx264', '-crf', '18',
                            '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '128k', base + '.mp4'])
        os.remove(tmp)
        print(name, '->', base + '.mp4', 'ok' if r.returncode == 0 else 'FAIL', flush=True)
    elif ext in ('jpg', 'jpeg', 'png', 'heic'):
        try:
            im = ImageOps.exif_transpose(Image.open(z.open(info))).convert('RGB')
            ImageOps.fit(im, (1080, 1920), Image.LANCZOS).save(base + '.jpg', quality=92)
            print(name, '->', base + '.jpg', flush=True)
        except Exception as e:
            print(name, 'FAIL', e, flush=True)
