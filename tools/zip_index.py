"""Index media inside a big zip without unpacking it all: one video at a time ->
3 thumbnails + duration, photos -> 1 thumbnail. Writes work/dbx/index.json."""
import zipfile, subprocess, json, sys, os
Z, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT + '/th', exist_ok=True)
z = zipfile.ZipFile(Z)
idx = []
tmp = OUT + '/tmp_media'
for k, info in enumerate(i for i in z.infolist() if not i.is_dir()):
    n = info.filename
    ext = n.rsplit('.', 1)[-1].lower()
    with z.open(info) as src, open(tmp, 'wb') as dst:
        while b := src.read(1 << 22):
            dst.write(b)
    rec = {'id': k, 'name': n, 'ext': ext, 'bytes': info.file_size}
    if ext in ('mp4', 'mov'):
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', tmp],
                                 capture_output=True, text=True).stdout.strip() or 0)
        rec['dur'] = d
        for j, fr in enumerate((0.2, 0.5, 0.8)):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{d*fr:.2f}', '-i', tmp, '-frames:v', '1',
                            '-vf', 'scale=-2:320', f'{OUT}/th/{k:03d}_{j}.jpg'])
    else:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-frames:v', '1',
                        '-vf', 'scale=-2:320', f'{OUT}/th/{k:03d}_0.jpg'])
    idx.append(rec)
    print(k, n, rec.get('dur'), flush=True)
os.remove(tmp)
json.dump(idx, open(OUT + '/index.json', 'w'), ensure_ascii=False, indent=1)
