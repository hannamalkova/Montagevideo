"""Crisper contrast + orange-warm a clip (LAB b/a shift, stronger in shadows+highlights) while leaving skin as is.
Skin = soft YCrCb mask. Usage: warm_keep_skin.py in.mp4 out.mp4 [B=9] [A=2] | --frame in.mp4 t out.jpg"""
import sys, subprocess, numpy as np, cv2

def crisp(img, C=0.22, S=0.7):
    """S-curve contrast on L + unsharp mask (applied everywhere, colour untouched)."""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = lab[..., 0] / 255.0
    L = L + C * (L - 0.5) * (1 - np.abs(2 * L - 1)) * 2
    Lb = cv2.GaussianBlur(L, (0, 0), 1.6)
    L = L + S * (L - Lb)
    lab[..., 0] = np.clip(L, 0, 1) * 255
    return cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2BGR)

def warm(img, B=8.0, A=5.0):
    img = crisp(img)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = lab[..., 0] / 255.0
    w = 0.7 + 0.3 * (np.abs(L - 0.5) * 2)          # a bit more in shadows/highlights
    lab[..., 2] += B * w
    lab[..., 1] += A * w
    out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    m = cv2.inRange(ycc, (40, 136, 80), (245, 175, 125)).astype(np.float32) / 255.0
    m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]
    return (out * (1 - m) + img * m).astype(np.uint8)

if sys.argv[1] == '--frame':
    _, _, src, t, dst = sys.argv
    cap = cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_MSEC, float(t) * 1000)
    ok, fr = cap.read(); cv2.imwrite(dst, np.hstack([fr, warm(fr)])); sys.exit()
src, dst = sys.argv[1], sys.argv[2]
B = float(sys.argv[3]) if len(sys.argv) > 3 else 8.0
A = float(sys.argv[4]) if len(sys.argv) > 4 else 5.0
cap = cv2.VideoCapture(src)
w, h = int(cap.get(3)), int(cap.get(4)); fps = cap.get(5)
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps),
                      '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)
while True:
    ok, fr = cap.read()
    if not ok: break
    p.stdin.write(warm(fr, B, A).tobytes())
p.stdin.close(); p.wait()
