"""'Ельфи' vlog: cut segments (with live sound) from the 4K originals, no colour change,
concat into remotion/public/elf/base.mp4 and write subtitle timings to remotion/src/elf_subs.json.
Subtitle text is the Whisper transcript, hand-corrected."""
import json, subprocess
S = 'source/elf'
# (file, start, end, [(t0, t1, text) relative to segment start] [, (zoom, x_anchor 0..1, y_anchor 0..1)])
SEGS = [
    # v1 without its first seconds: opens on her 'Ааа…' (user request)
    ('IMG_7630', 4.85, 9.2, [(0.0, 0.75, 'Ааа…'), (0.75, 2.65, 'Просто подивіться, що цього року'), (2.65, 4.35, 'приготували для дітей ельфи')]),
    ('IMG_7630', 9.8, 13.25, [(0.0, 2.25, 'Тут у нас лист від Санти'), (2.25, 3.45, 'із завданнями')]),
    ('IMG_7630', 13.25, 17.85, [(0.0, 2.75, 'Красиво упакований у віночку'), (2.75, 4.6, 'Все дуже-дуже гарно')]),
    ('IMG_7630', 17.85, 19.45, [(0.0, 1.6, 'І на балконі')]),
    # zoomed 1.8x onto the calendars on the right so she is out of frame (user request)
    ('IMG_7630', 24.2, 27.1, [(0.0, 1.0, 'Яка краса!'), (1.0, 2.9, 'Просто неймовірно!')], (1.8, 1.0, 0.5)),
    ('IMG_7630', 33.2, 35.1, [(0.0, 1.9, 'Подивимося, що скажуть діти')]),
    ('IMG_7631', 0.0, 2.0, [(0.0, 1.6, 'Доброго ранку!')]),
    ('IMG_7632', 0.3, 2.3, []),
    ('IMG_7634', 2.9, 5.6, [(0.2, 2.7, 'Лист!')]),
    ('IMG_7635', 17.9, 20.0, [(0.2, 2.1, '«Любі мої діти…»')]),
    ('IMG_7639', 0.0, 7.0, [(0.0, 2.4, '«…прикрасити ялинку і дім,'), (2.4, 4.6, 'підготувати подарунки близьким'),
                            (4.6, 7.0, 'і наповнити дім різдвяною атмосферою»')]),
    ('IMG_7640', 0.4, 7.1, [(0.1, 2.9, '«Зробити гірлянду власноруч,'), (2.9, 6.7, 'вечірка какао і фільмів…»')]),
    ('IMG_7646', 0.0, 2.2, []),
    ('IMG_7645', 0.0, 3.5, [(0.0, 1.4, 'Клас!'), (1.5, 3.5, 'Я відкриваю')]),
    ('IMG_7645', 7.2, 11.4, [(0.1, 2.8, 'Одиничка'), (2.85, 4.2, 'Ще одна')]),
    ('IMG_7644', 2.4, 4.3, [(0.1, 1.9, 'Мамо, у нього риба!')]),
    ('IMG_7650', 0.1, 3.8, [(0.1, 1.7, 'Ні, це рол'), (1.72, 3.7, 'Але тут є желейки')]),
    ('IMG_7653', 0.0, 2.9, []),
    ('IMG_7652', 0.1, 6.9, [(0.0, 1.6, 'Вам сподобалось таке?'), (1.7, 6.8, 'Так, це найкращий адвент-календар у світі, мені здається')]),
    ('IMG_7655', 2.9, 9.2, [(0.1, 4.6, 'Це до тебе ельфи приходили вночі, принесли'), (4.6, 6.3, 'Бачив таке?')]),
    ('IMG_7656', 71.5, 74.5, [(0.2, 1.0, 'Смачно?'), (1.0, 2.5, 'Клас!')]),
]
V = 'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,format=yuv420p'
TR = json.load(open('work/elf/transcript.json'))

def word_times(n, a, t0, t1, text):
    """One entry per word. Whisper word starts are used when the word count matches the
    (hand-corrected) text; otherwise the interval is split in proportion to word length."""
    ws = text.split()
    wh = [(w[1] - a, w[2] - a) for seg in TR.get(n, []) for w in seg['words'] if t0 - 0.15 <= w[1] - a < t1]
    if len(wh) == len(ws):
        starts = [max(t0, x[0]) for x in wh]
    else:
        L = [len(w) + 2 for w in ws]
        starts = [t0 + (t1 - t0) * sum(L[:i]) / sum(L) for i in range(len(ws))]
    ends = starts[1:] + [t1]
    return [(st, en, w) for st, en, w in zip(starts, ends, ws)]

parts, subs, words, at = [], [], [], 0.0
for i, (n, a, b, ss, *z) in enumerate(SEGS):
    d = round(b - a, 3)
    vf = V
    if z:  # punch-in done on the 4K source so the zoomed shot stays sharp
        k, ax, ay = z[0]
        W, H = round(1080 * k / 2) * 2, round(1920 * k / 2) * 2
        vf = (f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,'
              f'crop=1080:1920:(iw-1080)*{ax}:(ih-1920)*{ay},fps=30,format=yuv420p')
    p = f'work/elf/seg/{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(a), '-t', str(d), '-i', f'{S}/{n}.MOV',
                    '-vf', vf, '-af', f'aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={d-0.04}:d=0.04',
                    '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-c:a', 'pcm_s16le', p], check=True)
    real = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)
    subs += [{'from': round(at + t0, 3), 'to': round(at + min(t1, d), 3), 'text': t} for t0, t1, t in ss]
    for t0, t1, t in ss:
        words += [{'from': round(at + x0, 3), 'to': round(at + min(x1, d), 3), 'text': w} for x0, x1, w in word_times(n, a, t0, min(t1, d), t)]
    at += real
    parts.append(p)
open('work/elf/seg/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/elf/seg/list.txt',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', 'remotion/public/elf/base.mp4'], check=True)
json.dump({'duration': round(at, 3), 'subs': subs, 'words': words}, open('remotion/src/elf_subs.json', 'w'), ensure_ascii=False, indent=1)
print('total', round(at, 2), 's,', len(subs), 'subtitles,', len(words), 'words')
