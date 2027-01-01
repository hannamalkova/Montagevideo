import './fonts';
import {AbsoluteFill, OffthreadVideo, Audio, staticFile} from 'remotion';

export const CARE_FPS = 30;
// "запускаю енергію турботи про себе в 2027 рік" — reference layout: ~19 fast self-care cuts (0.3 s),
// small bold caption with an emoji row in the middle of the frame. Reference sound, Proxima Nova.
export const careDefault = {
  lines: ['запускаю енергію турботи', 'про себе в 2027 рік'],
  emoji: '🧘‍♀️🍵🕯️🤍',
  duration: 6.03,
};
export const careDuration = (p) => Math.round(p.duration * CARE_FPS);

export const CareReel = ({lines, emoji}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <OffthreadVideo src={staticFile('care/edit.mp4')} muted style={{width: 1080, height: 1920}} />
    <Audio src={staticFile('care/music.wav')} />
    <div style={{position: 'absolute', top: 870, left: 0, right: 0, textAlign: 'center', color: 'white',
      fontFamily: 'Proxima Nova', fontWeight: 700, fontSize: 38, lineHeight: '46px',
      textShadow: '0 0 3px rgba(0,0,0,0.55), 0 1px 8px rgba(0,0,0,0.35)'}}>
      {lines.map((l) => <div key={l}>{l}</div>)}
      <div style={{fontSize: 40, lineHeight: '56px', letterSpacing: 6, textShadow: 'none'}}>{emoji}</div>
    </div>
  </AbsoluteFill>
);
