import {AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, random} from 'remotion';
import clips from './vechir_clips.json';

export const VECHIR_FPS = 30;
const f = (s) => Math.round(s * VECHIR_FPS);
const XF = 10; // soft cross-dissolve, frames

// 'Вечір': snow-stencil windows, the letter on the advent wreath, advent calendars.
// Clips cut and softly graded by tools/vechir_grade.py; here: long dissolves,
// gentle push-in and slow floating snow/bokeh for a soft, magical feel. No audio.
export const vechirDefault = {clips};
export const vechirDuration = (p) => p.clips.reduce((a, c) => a + f(c.dur), 0) - XF * (p.clips.length - 1);

const Shot = ({src, len, first}) => {
  const fr = useCurrentFrame();
  const z = interpolate(fr, [0, len], [1.0, 1.06]);
  const op = first ? 1 : interpolate(fr, [0, XF], [0, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: op}}>
    <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
  </AbsoluteFill>;
};

const Flakes = ({n = 34}) => {
  const fr = useCurrentFrame();
  return <AbsoluteFill style={{mixBlendMode: 'screen', pointerEvents: 'none'}}>
    {Array.from({length: n}).map((_, i) => {
      const r = (k) => random(`v${i}${k}`);
      const warm = r('c') < 0.45;
      const size = warm ? 40 + r('s') * 80 : 8 + r('s') * 16;
      const speed = warm ? -(0.3 + r('v') * 0.5) : 0.8 + r('v') * 1.4; // bokeh drifts up, snow falls
      const x = r('x') * 1080 + Math.sin(fr / (50 + r('w') * 50) + i) * 30;
      const y = ((r('y') * 2200 + fr * speed) % 2200 + 2200) % 2200 - 140;
      const tw = 0.6 + 0.4 * Math.sin(fr / (14 + r('t') * 20) + i * 1.3);
      const op = (warm ? 0.08 + r('o') * 0.16 : 0.35 + r('o') * 0.4) * tw;
      const bg = warm
        ? 'radial-gradient(circle, rgba(255,214,150,0.95) 0%, rgba(255,190,110,0.45) 45%, rgba(255,180,100,0) 70%)'
        : 'radial-gradient(circle, rgba(255,255,255,1) 0%, rgba(255,255,255,0.6) 40%, rgba(255,255,255,0) 70%)';
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: size, height: size, borderRadius: '50%',
        background: bg, filter: `blur(${warm ? 3 + r('b') * 5 : 1 + r('b') * 2}px)`, opacity: op}} />;
    })}
  </AbsoluteFill>;
};

export const Vechir = ({clips}) => {
  const fr = useCurrentFrame();
  const total = vechirDuration({clips});
  let at = 0;
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {clips.map((c, i) => {
        const a = at, len = f(c.dur);
        at += len - XF;
        return <Sequence key={i} from={a} durationInFrames={len}>
          <Shot src={staticFile(c.src)} len={len} first={i === 0} />
        </Sequence>;
      })}
      <Flakes />
      <AbsoluteFill style={{backgroundColor: 'black', opacity: interpolate(fr, [0, 12, total - 18, total], [1, 0, 0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}} />
    </AbsoluteFill>
  );
};
