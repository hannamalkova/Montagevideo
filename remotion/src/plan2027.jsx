import './fonts';
import {AbsoluteFill, OffthreadVideo, Audio, Sequence, staticFile} from 'remotion';

export const PLAN_FPS = 30;
// "план на 2027" — reference layout: ~40 fast cuts (self-care, beauty, health, style), caption
// mid-frame from the first frame: bold title, gap, three regular lines. Reference sound, her Proxima Nova.
export const planDefault = {
  title: 'план на 2027',
  lines: ['зробити з себе', 'ту, в яку', 'закохаюся сама'],
  duration: 7.03,
};
export const planDuration = (p) => Math.round(p.duration * PLAN_FPS);

const shadow = '0 1px 3px rgba(0,0,0,0.6), 0 0 18px rgba(0,0,0,0.45)';
const base = {position: 'absolute', left: 0, right: 0, textAlign: 'center', color: '#f4f0e8', textShadow: shadow};

export const PlanReel = ({title, lines}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <OffthreadVideo src={staticFile('me/edit.mp4')} muted style={{width: 1080, height: 1920}} />
    <Audio src={staticFile('me/music.wav')} />
    <Sequence from={0}>
      <div style={{...base, top: 944, fontFamily: 'Proxima Nova', fontWeight: 700, fontSize: 42, lineHeight: '52px'}}>{title}</div>
      {lines.map((l, i) => (
        <div key={l} style={{...base, top: 1055 + i * 47, fontFamily: 'Proxima Nova', fontWeight: 400, fontSize: 37, lineHeight: '48px'}}>{l}</div>
      ))}
    </Sequence>
  </AbsoluteFill>
);
