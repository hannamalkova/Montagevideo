"""'Ельфи' vlog: cut segments (with live sound) from the 4K originals, no colour change,
concat into remotion/public/elf/base.mp4 and write subtitle timings to remotion/src/elf_subs.json.
Subtitle text is the Whisper transcript, hand-corrected."""
import json, subprocess
S = 'source/elf'
# (file, start, end, [(t0, t1, text) relative to segment start])
SEGS = [
    ('IMG_7630', 0.0, 3.75, [(0.0, 1.6, 'Пізно встали?'), (1.75, 3.75, 'Хто винен, що ми пізно встали?')]),
    ('IMG_7630', 5.1, 9.2, [(0.0, 2.4, 'Просто подивіться, що цього року'), (2.4, 4.1, 'приготували для дітей ельфи')]),
    ('IMG_7630', 9.8, 13.25, [(0.0, 2.25, 'Тут у нас лист від Санти'), (2.25, 3.45, 'із завданнями')]),
    ('IMG_7630', 13.25, 17.85, [(0.0, 2.75, 'Красиво упакований у віночку'), (2.75, 4.6, 'Все дуже-дуже гарно')]),
    ('IMG_7630', 17.85, 19.45, [(0.0, 1.6, 'І на балконі')]),
    ('IMG_7630', 24.2, 27.1, [(0.0, 1.0, 'Яка краса!'), (1.0, 2.9, 'Просто неймовірно!')]),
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
parts, subs, at = [], [], 0.0
for i, (n, a, b, ss) in enumerate(SEGS):
    d = round(b - a, 3)
    p = f'work/elf/seg/{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(a), '-t', str(d), '-i', f'{S}/{n}.MOV',
                    '-vf', V, '-af', f'aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={d-0.04}:d=0.04',
                    '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-c:a', 'pcm_s16le', p], check=True)
    real = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)
    subs += [{'from': round(at + t0, 3), 'to': round(at + min(t1, d), 3), 'text': t} for t0, t1, t in ss]
    at += real
    parts.append(p)
open('work/elf/seg/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/elf/seg/list.txt',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', 'remotion/public/elf/base.mp4'], check=True)
json.dump({'duration': round(at, 3), 'subs': subs}, open('remotion/src/elf_subs.json', 'w'), ensure_ascii=False, indent=1)
print('total', round(at, 2), 's,', len(subs), 'subtitles')
