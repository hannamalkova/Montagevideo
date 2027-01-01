"""Look through a huge Dropbox folder zip straight from the download stream, without storing it.
usage: curl -sL URL | zip_stream_scan.py OUTDIR PREFIX [KEEP.txt]
Every video gets a 6-frame keyframe strip OUTDIR/PREFIX_k.jpg (+ index.tsv: k, name, duration);
photos get a small thumbnail. Entries named in KEEP.txt are also converted to 1080x1920 30 fps
working copies (OUTDIR/PREFIX_k.mp4 / .jpg). Dropbox zips store files uncompressed with data
descriptors, so each entry ends at the descriptor whose size equals the bytes seen."""
import sys, os, struct, subprocess, io
from PIL import Image, ImageOps
out, pre = sys.argv[1], sys.argv[2]
keep = set(open(sys.argv[3]).read().split('\n')) if len(sys.argv) > 3 else set()
os.makedirs(out, exist_ok=True)
src = sys.stdin.buffer
VF = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,format=yuv420p"
idx = open(f'{out}/index.tsv', 'a')


def read(n):
    b = b''
    while len(b) < n:
        c = src.read(n - len(b))
        if not c: raise EOFError
        b += c
    return b


def body(dst):
    """copy one stored entry's data to dst until its data descriptor; return size"""
    n, buf = 0, b''
    while True:
        c = src.read(1 << 22)
        if not c: raise EOFError
        buf += c; p = 0
        while (i := buf.find(b'PK\x07\x08', p)) >= 0 and i + 28 <= len(buf):
            for dl, fmt in ((24, '<Q'), (16, '<I')):
                cs = struct.unpack(fmt, buf[i + 8:i + 8 + struct.calcsize(fmt)])[0]
                if cs == n + i and buf[i + dl:i + dl + 2] == b'PK':
                    dst.write(buf[:i]); rest = buf[i + dl:]
                    return n + i, rest
            p = i + 1
        cut = max(0, len(buf) - 32)
        dst.write(buf[:cut]); n += cut; buf = buf[cut:]


pending = b''
k = 0
while True:
    try:
        h = pending + read(30 - len(pending)) if len(pending) < 30 else pending[:30]
        pending = pending[30:] if len(pending) >= 30 else b''
        sig, _, flag, meth, _, _, _, cs, us, nl, el = struct.unpack('<IHHHHHIIIHH', h)
        if sig != 0x04034b50: break                      # central directory: done
        def take(m):
            global pending
            b = pending[:m]; pending = pending[m:]
            return b + read(m - len(b))
        name = take(nl).decode('utf8', 'replace'); take(el)
        ext = name.rsplit('.', 1)[-1].lower()
        tmp = f'{out}/_s.' + ('dir' if name.endswith('/') else ext)
        # entry data may start inside bytes already read: feed those first
        lead, pending = pending, b''
        class W:
            def __init__(s): s.l = lead
            def read(s, n):
                if s.l: b, s.l = s.l, b''; return b
                return sys.stdin.buffer.read(n)
        src = W()
        if flag & 8:
            with open(tmp, 'wb') as f: size, pending = body(f)
        else:                                            # sizes known up front (e.g. the '/' entry)
            with open(tmp, 'wb') as f:
                while cs:
                    c = src.read(min(cs, 1 << 22))
                    if not c: raise EOFError
                    f.write(c); cs -= len(c)
        src = sys.stdin.buffer
        k += 1
        if name.endswith('/'): continue
        base = f'{out}/{pre}_{k:03d}'
        if os.path.exists(base + '.jpg') and name not in keep:   # seen on an earlier, cut-off pass
            os.remove(tmp); continue
        if ext in ('mov', 'mp4'):
            d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', tmp],
                               capture_output=True, text=True).stdout.strip() or '0'
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-skip_frame', 'nokey', '-i', tmp, '-vf',
                            f"fps=6/{max(float(d),1)},scale=120:-2,tile=6x1", '-fps_mode', 'vfr', '-frames:v', '1', base + '.jpg'])
            if name in keep:
                subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', tmp, '-vf', VF, '-c:v', 'libx264', '-crf', '16',
                                '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '128k', base + '.mp4'])
        elif ext in ('jpg', 'jpeg', 'png', 'heic'):
            try:
                im = ImageOps.exif_transpose(Image.open(tmp)).convert('RGB')
                ImageOps.fit(im, (1080, 1920), Image.LANCZOS).save(base + '_full.jpg', quality=92) if name in keep else None
                im.thumbnail((240, 240)); im.save(base + '.jpg')
            except Exception as e: d = 'FAIL'
            d = 'photo'
        else: d = 'other'
        os.remove(tmp)
        idx.write(f'{k}\t{name}\t{d}\n'); idx.flush()
    except EOFError:
        break
print('END', k, 'complete' if sig == 0x02014b50 else 'cut', flush=True)
