import '@fontsource/montserrat/300.css';
import {AbsoluteFill, OffthreadVideo, Sequence, Audio, staticFile, useCurrentFrame, interpolate} from 'remotion';

export const SOON_FPS = 30;
const f = (s) => Math.round(s * SOON_FPS);

// Christmas "coming soon" teaser: cuts land on the reference reel's cut grid,
// clips are pre-graded (warm shadows/highlights, muted, vignette) by ffmpeg.
export const soonDefault = {
  text: 'скоро…',
  music: 'soon/music.wav',
  cuts: [0, 0.90, 1.90, 3.00, 3.94, 5.27, 6.21, 7.31, 8.51, 9.64, 10.68, 11.81, 13.01, 14.45, 15.58, 17.28, 18.48],
  clips: [
    {id: 517, from: 1.0},  // carousel horse in lights
    {id: 523, from: 2.4},  // hand hanging a star
    {id: 642, from: 0.8},  // photographer at work
    {id: 619, from: 3.0},  // decorating the tree with the boys
    {id: 533, from: 3.5},  // tablet by the tree
    {id: 528, from: 0.6},  // striped bow
    {id: 452, from: 5.5},  // family in the green room
    {id: 521, from: 1.8},  // gingerbread
    {id: 415, from: 5.0},  // dance by the red curtain
    {id: 526, from: 1.2},  // clay pot and wreath
    {id: 498, from: 6.5},  // everyone laughing on the bed
    {id: 529, from: 1.0},  // felt star ornament
    {id: 434, from: 5.5},  // white shirts, red curtain
    {id: 679, from: 3.5},  // nutcracker
    {id: 558, from: 6.5},  // whole family under the tree
    {id: 680, from: 1.2},  // paper star
  ],
};
export const soonDuration = (p) => f(p.cuts[p.cuts.length - 1]);

const Shot = ({src, from, len}) => {
  const fr = useCurrentFrame();
  // slow push-in like the reference's handheld drift
  const z = interpolate(fr, [0, len], [1.02, 1.07]);
  return <OffthreadVideo src={staticFile(src)} startFrom={f(from)} muted
    style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />;
};

export const Soon = ({text, music, cuts, clips}) => {
  const fr = useCurrentFrame();
  const total = f(cuts[cuts.length - 1]);
  const textOp = interpolate(fr, [6, 20, total - 12, total], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {clips.map((c, i) => {
        const a = f(cuts[i]), len = f(cuts[i + 1]) - a;
        return (
          <Sequence key={i} from={a} durationInFrames={len}>
            <Shot src={`soon/${c.id}.mp4`} from={c.from} len={len} />
          </Sequence>
        );
      })}
      {music && <Audio src={staticFile(music)} volume={(t) => interpolate(t, [total - 15, total], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />}
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: textOp}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 300, fontSize: 64, color: 'white',
          letterSpacing: '0.12em', textShadow: '0 2px 6px rgba(0,0,0,0.45), 0 0 18px rgba(0,0,0,0.3)'}}>
          {text}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
