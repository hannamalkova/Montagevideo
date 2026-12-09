import {AbsoluteFill, OffthreadVideo, Img, Sequence, Audio, staticFile, useCurrentFrame, interpolate} from 'remotion';

export const REF9_FPS = 30;
const f = (s) => Math.round(s * REF9_FPS);

// Family pyjama shoot, cut to the reference reel's sound: calm video intro, then photos on
// every beat (reference cut times), doubling to half-beats in the last third. Original colours.
const BEATS = [3.667, 4.167, 4.7, 5.267, 5.667, 6.2, 6.6, 7.0, 7.4, 7.867, 8.333, 8.867, 9.4, 9.933, 10.467, 11.067, 11.58];
const SINGLE = ['p03', 'p02', 'p05', 'p10', 'p25', 'p15', 'p33', 'p28', 'p16', 'p34'];
const HALF = ['p04', 'p06', 'p12', 'p17', 'p26', 'p23', 'p30', 'p22', 'p11', 'p13', 'p27', 'p14', 'p35'];

const slots = () => {
  const out = [];
  BEATS.slice(0, -1).forEach((t, i) => {
    const t2 = BEATS[i + 1];
    if (i < SINGLE.length) out.push({from: t, to: t2, img: SINGLE[i]});
    else {
      const m = (t + t2) / 2;
      out.push({from: t, to: m}, {from: m, to: t2});
    }
  });
  let h = 0;
  out.forEach((s) => { if (!s.img) s.img = HALF[h++ % HALF.length]; });
  return out;
};
export const ref9Default = {slots: slots(), intro: 3.667, duration: 11.58};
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
    <Audio src={staticFile('ref9/music.wav')} />
  </AbsoluteFill>
);
