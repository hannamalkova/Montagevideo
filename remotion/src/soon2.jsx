import '@fontsource/montserrat/300.css';
import {AbsoluteFill, OffthreadVideo, Sequence, Audio, staticFile, useCurrentFrame, interpolate, random} from 'remotion';

export const SOON2_FPS = 30;
const f = (s) => Math.round(s * SOON2_FPS);
const XF = 5; // cross-dissolve length, frames

// Christmas teaser v2: the user's own picks, decor and family alternating.
// Clips pre-graded (natural, like the reference: mild contrast, muted, light beige warmth, crisp) and trimmed by ffmpeg;
// here: soft dissolves, slow push-in, drifting golden bokeh, small text.
export const soon2Default = {
  text: 'coming soon…',
  music: 'soon2/music.wav',
  clips: [
    {id: 680, from: 0.6, dur: 1.0},   // paper star
    {id: 523, from: 2.3, dur: 1.0},   // hands hang a star
    {id: 619, from: 3.0, dur: 1.2},   // decorating with the boys
    {id: 516, from: 1.5, dur: 0.85},  // lamp and branches
    {id: 620, from: 1.8, dur: 1.15},  // gift by the tree
    {id: 531, from: 0.6, dur: 0.85},  // hand and ornament
    {id: 564, from: 0.0, dur: 1.4},   // twirl by the tree
    {id: 521, from: 1.8, dur: 0.85},  // gingerbread
    {id: 277, from: 5.6, dur: 1.2},   // little one runs past
    {id: 522, from: 1.0, dur: 0.85},  // striped pillow
    {id: 586, from: 2.0, dur: 1.2, zoom: 1.4, origin: '55% 45%'},   // on dad's shoulders, closer
    {id: 533, file: '533s', from: 0.2, dur: 1.7},   // gift guide on the tablet, 2x slow-mo
    {id: 576, from: 9.0, dur: 1.2},   // pillow fight
    {id: 355, from: 5.0, dur: 1.3},   // running through the sunlit garlands
    {id: 530, from: 0.2, dur: 0.85},  // bell
    {id: 541, from: 9.0, dur: 1.1},   // at the table
    {id: 525, from: 1.0, dur: 0.9},   // gingerbread bowl
    {id: 536, from: 0.5, dur: 1.5, at: 7.0},  // pulling the boys on the mattress
    {id: 509, from: 4.0, dur: 1.1},   // all on the bed
    {id: 527, file: '527s', from: 0.3, dur: 1.6},  // rocking horse, 2.5x slow-mo (minterpolate)
    {id: 409, from: 6.0, dur: 1.2},   // on the bed by the little tree
    {id: 488, from: 5.0, dur: 1.2},   // dance twirl
    {id: 524, from: 0.8, dur: 0.85},  // garland on plaid
    {id: 429, from: 2.4, dur: 1.5},   // sparkles
    {id: 679, from: 3.5, dur: 0.95},  // nutcracker
    {id: 415, from: 6.0, dur: 1.4, zoom: 1.5, origin: '47% 55%'},   // kiss, closer
    {id: 587, from: 5.6, dur: 2.2, zoom: 1.4, origin: '55% 45%'},   // everyone, arms up, closer
  ],
};
// shots overlap by XF frames
export const soon2Duration = (p) => p.clips.reduce((a, c) => a + f(c.dur), 0) - XF * (p.clips.length - 1);

const Shot = ({src, from, len, first, zoom = 1, origin = '50% 50%'}) => {
  const fr = useCurrentFrame();
  const z = zoom * interpolate(fr, [0, len], [1.02, 1.08]);
  const op = interpolate(fr, [0, XF], [first ? 1 : 0, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: op}}>
    <OffthreadVideo src={staticFile(src)} startFrom={f(from)} muted
      style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`, transformOrigin: origin}} />
  </AbsoluteFill>;
};

// soft golden out-of-focus lights drifting upward
const Bokeh = ({n = 26}) => {
  const fr = useCurrentFrame();
  return <AbsoluteFill style={{mixBlendMode: 'screen', pointerEvents: 'none'}}>
    {Array.from({length: n}).map((_, i) => {
      const r = (k) => random(`b${i}${k}`);
      const size = 30 + r('s') * 90;
      const speed = 0.4 + r('v') * 0.9;
      const x = r('x') * 1080 + Math.sin(fr / (40 + r('w') * 40) + i) * 25;
      const y = ((r('y') * 2200 - fr * speed) % 2200 + 2200) % 2200 - 140;
      const tw = 0.5 + 0.5 * Math.sin(fr / (12 + r('t') * 20) + i * 1.7);
      const op = (0.10 + r('o') * 0.22) * (0.6 + 0.4 * tw);
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: size, height: size, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(255,214,150,0.95) 0%, rgba(255,190,110,0.5) 45%, rgba(255,180,100,0) 70%)',
        filter: `blur(${2 + r('b') * 5}px)`, opacity: op}} />;
    })}
  </AbsoluteFill>;
};

export const Soon2 = ({text, music, clips}) => {
  const fr = useCurrentFrame();
  const total = soon2Duration({clips});
  let at = 0;
  const textOp = interpolate(fr, [8, 24, total - 14, total], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {clips.map((c, i) => {
        const a = at, len = f(c.dur);
        at += len - XF;
        return <Sequence key={i} from={a} durationInFrames={len}>
          <Shot src={`soon2n/${c.file || c.id}.mp4`} from={c.at !== undefined || c.file ? c.from : Math.min(c.from, 0.5)} len={len} first={i === 0} zoom={c.zoom} origin={c.origin} />
        </Sequence>;
      })}
      <Bokeh />
      <AbsoluteFill style={{backgroundColor: 'black', opacity: interpolate(fr, [total - 12, total], [0, 1], {extrapolateLeft: 'clamp'})}} />
      {music && <Audio src={staticFile(music)} volume={(t) => interpolate(t, [total - 24, total], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />}
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: textOp}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 300, fontSize: 64, color: 'white', letterSpacing: '0.12em',
          textShadow: '0 2px 6px rgba(0,0,0,0.45), 0 0 18px rgba(0,0,0,0.3), 0 0 30px rgba(255,200,130,0.35)'}}>
          {text}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
