import {AbsoluteFill, OffthreadVideo, Img, Sequence, Audio, staticFile, useCurrentFrame, interpolate} from 'remotion';

export const REF9_FPS = 30;
const f = (s) => Math.round(s * REF9_FPS);

// Family pyjama shoot, cut to the reference reel's sound: calm video intro, then photos on
// every beat (reference cut times), doubling to half-beats in the last third. Original colours.
// v2: three videos joined in the intro, then all 35 photos. The track's beat section is played
// twice (music_long.wav = 0..11.067 + 3.667..11.584, 40 ms crossfade), so beats repeat +7.36 s.
const B1 = [3.667, 4.167, 4.7, 5.267, 5.667, 6.2, 6.6, 7.0, 7.4, 7.867, 8.333, 8.867, 9.4, 9.933, 10.467, 11.067];
const OFF = 7.36;
const BEATS = [...B1, ...B1.slice(1).map((b) => +(b + OFF).toFixed(3)), 18.85];
// v3: landscape p24 removed; only the intro videos get the warm orange film look (photos untouched)
const ORDER = ['p03', 'p02', 'p05', 'p10', 'p25', 'p15', 'p33', 'p28', 'p16', 'p34', 'p04', 'p06', 'p12', 'p17', 'p26',
  'p23', 'p30', 'p22', 'p11', 'p13', 'p27', 'p14', 'p01', 'p07', 'p08', 'p09', 'p18', 'p19', 'p20', 'p21',
  'p29', 'p31', 'p32', 'p35'];

const slots = () => {
  const n = BEATS.length - 1;               // beat slots
  const halves = ORDER.length - n;          // split the last few beats so every photo is used
  const out = [];
  for (let i = 0; i < n; i++) {
    const t = BEATS[i], t2 = BEATS[i + 1];
    if (i >= n - halves) out.push({from: t, to: (t + t2) / 2}, {from: (t + t2) / 2, to: t2});
    else out.push({from: t, to: t2});
  }
  out.forEach((s, i) => { s.img = ORDER[i]; });
  return out;
};
export const ref9Default = {slots: slots(), intro: 3.667, duration: 18.85};
export const ref9Duration = (p) => f(p.duration);

const Photo = ({src, len}) => {
  const fr = useCurrentFrame();
  const z = interpolate(fr, [0, Math.max(len, 1)], [1.0, 1.05]);
  return <Img src={staticFile(`ref9/p/${src}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />;
};

export const Ref9 = ({slots, intro}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <Sequence durationInFrames={f(intro)}>
      <OffthreadVideo src={staticFile('ref9/intro.mp4')} muted />
    </Sequence>
    {slots.map((s, i) => (
      <Sequence key={i} from={f(s.from)} durationInFrames={f(s.to) - f(s.from)}>
        <Photo src={s.img} len={f(s.to) - f(s.from)} />
      </Sequence>
    ))}
    <Audio src={staticFile('ref9/music_long.wav')} />
  </AbsoluteFill>
);
