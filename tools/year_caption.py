"""Render the 'але я / встигла у... / (місяць)' caption as a 720x1280 RGBA PNG matching the
burned-in captions of her year-recap reel (Proxima Nova Bold 51 / Regular 37 with tight tracking, centred)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = 'remotion/public/fonts/'
B = ImageFont.truetype(F + 'ProximaNova-Bold.ttf', 51)
R = ImageFont.truetype(F + 'ProximaNova-Regular.ttf', 37)
CX = 360
LINES = [('але я', B, 831, -2.5), ('встигла у...', B, 870, -2.1), (None, R, 918, -1.8)]  # (text, font, baseline y, tracking px)

def render(month, out, shadow=0.0):
    im = Image.new('RGBA', (720, 1280), (0, 0, 0, 0))
    txt = Image.new('L', (720, 1280), 0)
    d = ImageDraw.Draw(txt)
    for t, f, base, tr in LINES:
        t = t or f'({month})'
        adv = [d.textlength(ch, font=f) + tr for ch in t]
        x = CX - (sum(adv) - tr) / 2
        for ch, a in zip(t, adv):
            d.text((x, base), ch, font=f, fill=255, anchor='ls')
            x += a
    if shadow:
        sh = txt.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * shadow))
        im.paste((0, 0, 0, 255), (0, 2), sh)
    im.paste((255, 255, 255, 255), (0, 0), txt)
    im.save(out)

if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.0)
