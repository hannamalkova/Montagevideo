import {AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate} from 'remotion';
import clips from './vechir_clips.json';

export const VECHIR_FPS = 30;
const f = (s) => Math.round(s * VECHIR_FPS);
const XF = 10; // soft cross-dissolve, frames

// 'Вечір': snow-stencil windows, the letter on the advent wreath, advent calendars.
// Clips cut from the 4K originals by tools/vechir_grade.py with no colour change;
// here only soft cross-dissolves and a fade-out (no zoom, no overlays). No audio.
export const vechirDefault = {clips};
export const vechirDuration = (p) => p.clips.reduce((a, c) => a + f(c.dur), 0) - XF * (p.clips.length - 1);

const Shot = ({src, len, first}) => {
  const fr = useCurrentFrame();
    const op = first ? 1 : interpolate(fr, [0, XF], [0, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: op}}>
    <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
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
      <AbsoluteFill style={{backgroundColor: 'black', opacity: interpolate(fr, [total - 18, total], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}} />
    </AbsoluteFill>
  );
};
