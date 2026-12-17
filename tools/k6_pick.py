"""K6 v2: the user's own 22 picks (work/k6/pick/NN.mp4, in her order).
For clips she marked 'приблизити' the crop is fitted to the people found by the person
detector in that window (9:16, with margin), so nobody gets cut; windows for the
'без фотографа' clips were chosen where the photographer is out of frame."""
import subprocess, numpy as np, torch, torchvision, cv2
from torchvision.models.detection import fasterrcnn_mobilenet_v3_large_fpn
SHOTS = [  # (clip, start, dur, zoom?)  zoom: None | 'auto' | 'red' | (k, crop_x, crop_y, crop_w, crop_h)
    # v4: her 8 extra picks added (23-29, 04 re-zoomed) and the order mixed so the looks alternate
    ('12', 0.5, 1.2, None), ('24', 4.0, 1.5, 'auto'), ('17', 8.8, 1.4, (1.6, 202, 500, 675, 1200)),
    ('25', 5.0, 1.3, None), ('08', 5.0, 1.15, 'auto'), ('23', 1.0, 1.0, None), ('27', 4.5, 1.15, 'auto'),
    ('01', 0.5, 1.3, None), ('26', 2.5, 1.2, 'auto'), ('09', 4.0, 1.15, 'auto'), ('20', 2.0, 1.15, 'auto'),
    ('02', 0.5, 1.0, None), ('11', 5.0, 1.15, 'red'), ('03', 5.0, 1.15, 'auto'), ('15', 7.0, 1.15, 'auto'),
    ('07', 2.0, 1.15, 'auto'), ('10', 1.0, 1.15, None), ('29', 6.0, 1.15, 'auto'), ('04', 1.0, 1.15, 'auto'),
    ('13', 4.0, 1.15, None), ('06', 3.0, 1.15, None), ('28', 5.0, 1.15, 'auto'), ('16', 1.0, 1.15, 'auto'),
    ('05', 1.0, 1.15, 'auto'), ('18', 7.0, 1.15, None), ('14', 3.0, 1.15, None), ('19', 5.0, 1.15, None),
    ('21', 5.0, 1.15, None), ('22', 2.5, 1.8, 'auto'),
]
W, H = 1080, 1920
torch.set_grad_enabled(False)
det = fasterrcnn_mobilenet_v3_large_fpn(weights='DEFAULT').eval()

def frame(p, t):
    cap = cv2.VideoCapture(p); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); return f

def people(p, ss, d):
    boxes = []
    for t in np.linspace(ss, ss + d, 4):
        f = frame(p, t)
        x = torch.from_numpy(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).permute(2, 0, 1).float() / 255
        o = det([x])[0]
        for b, l, s in zip(o['boxes'], o['labels'], o['scores']):
            if l == 1 and s > 0.6 and (b[3] - b[1]) > 0.12 * H:
                boxes.append(b.tolist())
    b = np.array(boxes)
    return b[:, 0].min(), b[:, 1].min(), b[:, 2].max(), b[:, 3].max()

def fit(p, ss, d, mode):
    if mode == 'red':  # tight on her so only the red curtain shows around
        x0, y0, x1, y1 = people(p, ss, d); k = 1.9
    else:
        x0, y0, x1, y1 = people(p, ss, d)
        mw, mh = (x1 - x0) * 0.12, (y1 - y0) * 0.08
        x0, x1, y0, y1 = x0 - mw, x1 + mw, y0 - mh, y1 + mh
        k = min(W / (x1 - x0), H / (y1 - y0), 2.0)
        k = max(k, 1.15)
    cw, ch = W / k, H / k
    cx = min(max((x0 + x1) / 2 - cw / 2, 0), W - cw)
    cy = min(max((y0 + y1) / 2 - ch / 2, 0), H - ch)
    return k, cx, cy, cw, ch

parts = []
for i, (c, ss, d, z) in enumerate(SHOTS):
    src = f'work/k6/pick/{c}.mp4'
    vf = 'fps=30'
    if z:
        k, cx, cy, cw, ch = fit(src, ss, d, z) if not isinstance(z, tuple) else z
        vf += f',crop={cw:.0f}:{ch:.0f}:{cx:.0f}:{cy:.0f},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5'
        print(c, f'zoom {k:.2f}', flush=True)
    p = f'work/k6/v2_{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', src, '-an',
                    '-vf', vf + ',format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', p], check=True)
    parts.append(p)
open('work/k6/list2.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/k6/list2.txt',
                '-c', 'copy', 'remotion/public/k6/base.mp4'], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'remotion/public/k6/base.mp4'],
                     capture_output=True, text=True).stdout.strip())
