"""Turn a folder zip of iPhone footage into small working copies, one file at a time (disk is tight):
videos -> 1080x1920 30 fps H.264 (portrait crop, sound kept), photos -> 1080x1920 JPEG (crop to fill).
usage: zip_proxies.py ZIP OUTDIR PREFIX   (deletes nothing; caller removes the zip afterwards)
A download cut short (no central directory) is salvaged by walking the local headers: Dropbox zips
store files uncompressed with data descriptors, so each entry ends where the next header begins."""
import sys, zipfile, subprocess, os, io, mmap, struct
from PIL import Image, ImageOps
zp, out, pre = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)


class _Part(io.RawIOBase):
    def __init__(self, mm, a, b): self.mm, self.p, self.b = mm, a, b
    def readable(self): return True
    def readinto(self, buf):
        n = min(len(buf), self.b - self.p); buf[:n] = self.mm[self.p:self.p + n]; self.p += n; return n


class _ZI(zipfile.ZipInfo):
    __slots__ = ('_span',)


class Salvage:
    """Minimal ZipFile stand-in for a truncated stored-only zip."""
    def __init__(self, path):
        self.mm = mmap.mmap(os.open(path, os.O_RDONLY), 0, prot=mmap.PROT_READ)
        heads, i = [], 0
        while (i := self.mm.find(b'PK\x03\x04', i)) >= 0:
            nl, el = struct.unpack('<HH', self.mm[i + 26:i + 30])
            try: name = self.mm[i + 30:i + 30 + nl].decode('utf8')
            except UnicodeDecodeError: i += 4; continue
            if name == '/' or name.startswith(('Відео', 'Фото')): heads.append((i, name, i + 30 + nl + el))
            i += 4
        self.items = []
        for (h, name, a), nxt in zip(heads, heads[1:]):   # last entry is the cut one: dropped
            end = nxt[0]
            for dl in (24, 16):                             # zip64 / plain data descriptor before next header
                if self.mm[end - dl:end - dl + 4] == b'PK\x07\x08': end -= dl; break
            zi = _ZI(name); zi._span = (a, end); self.items.append(zi)
    def infolist(self): return self.items
    def open(self, zi): return io.BufferedReader(_Part(self.mm, *zi._span), 1 << 24)


try: z = zipfile.ZipFile(zp)
except zipfile.BadZipFile: z = Salvage(zp); print('salvaging', len(z.items), 'entries', flush=True)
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
