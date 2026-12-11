import './fonts';
import {AbsoluteFill, OffthreadVideo, Audio, staticFile, useCurrentFrame, useVideoConfig, random} from 'remotion';

export const SNOW_FPS = 30;
// Her first-snow clip with the reference's sound, a natural snowfall overlay and the caption in
// the reference's layout (dark translucent band near the top), set in her Proxima Nova.
export const snowDefault = {
  text: 'скільки б мені не було років, перший сніг робить мене дитиною',
  duration: 13.7,
};
export const snowDuration = (p) => Math.round(p.duration * SNOW_FPS);

// Three depth layers: far (tiny, dim, slow), mid, near (big, soft, fast, few). Each flake drifts
// sideways on a slow sine, tumbles a little, and wraps around vertically so the fall never ends.
const LAYERS = [
  {n: 90, size: [3, 6], speed: [70, 110], blur: 0.4, op: [0.35, 0.65], sway: 18},
  {n: 30, size: [6, 11], speed: [130, 190], blur: 1.2, op: [0.55, 0.85], sway: 30},
  {n: 4, size: [18, 30], speed: [260, 360], blur: 4.5, op: [0.35, 0.6], sway: 50},
];
const Snow = () => {
  const fr = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const t = fr / fps;
  const flakes = [];
  LAYERS.forEach((L, li) => {
    for (let i = 0; i < L.n; i++) {
      const r = (k) => random(`s${li}-${i}-${k}`);
      const size = L.size[0] + r('s') * (L.size[1] - L.size[0]);
      const v = L.speed[0] + r('v') * (L.speed[1] - L.speed[0]);
      const span = height + 120;
      const y = ((r('y') * span + v * t) % span) - 60;
      const wind = 12 * t * (0.6 + r('w'));               // gentle steady wind to the right
      const x = ((r('x') * (width + 200) + wind + Math.sin(t * (0.6 + r('f')) + r('p') * 6.28) * L.sway) % (width + 200)) - 100;
      const op = L.op[0] + r('o') * (L.op[1] - L.op[0]);
      flakes.push(
        <div key={`${li}-${i}`} style={{position: 'absolute', left: x, top: y, width: size, height: size * (0.85 + r('e') * 0.3),
          borderRadius: '50%', opacity: op, filter: `blur(${L.blur}px)`,
          background: 'radial-gradient(circle, rgba(255,255,255,1) 0%, rgba(255,255,255,0.85) 45%, rgba(255,255,255,0) 72%)'}} />
      );
    }
  });
  return <AbsoluteFill style={{pointerEvents: 'none'}}>{flakes}</AbsoluteFill>;
};

export const SnowReel = ({text}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <OffthreadVideo src={staticFile('snow/base.mp4')} muted />
    <Snow />
    {/* v2: her usual caption — centred mid-frame, no band, soft shadow; snowfall reduced to a light flurry */}
    <div style={{position: 'absolute', top: 1000, left: 110, right: 110, textAlign: 'center', color: 'white',
      fontFamily: 'Proxima Nova', fontWeight: 400, fontSize: 52, lineHeight: '62px',
      textShadow: '0 2px 6px rgba(0,0,0,0.55), 0 0 18px rgba(0,0,0,0.35)'}}>
      {text}
    </div>
    <Audio src={staticFile('snow/music.wav')} />
  </AbsoluteFill>
);
