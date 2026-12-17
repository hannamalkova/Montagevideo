import './fonts';
import {AbsoluteFill, OffthreadVideo, Audio, staticFile} from 'remotion';

export const MOOD_FPS = 30;
// Layout from the reference: one small, thin white caption centred just above her head,
// static for the whole clip; reference's sound.
export const moodDefault = {lines: ['mood мами 4', 'перед Різдвом'], duration: 10.03};
export const moodDuration = (p) => Math.round(p.duration * MOOD_FPS);

export const Mood = ({lines}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <OffthreadVideo src={staticFile('mood/base.mp4')} muted />
    <div style={{position: 'absolute', top: 850, left: 0, right: 0, textAlign: 'center', color: 'white',
      fontFamily: 'Proxima Nova', fontWeight: 700, fontSize: 46, lineHeight: '54px',
      textShadow: '0 1px 3px rgba(0,0,0,0.6), 0 0 12px rgba(0,0,0,0.4)'}}>
      {lines.map((l, i) => <div key={i}>{l}</div>)}
    </div>
    <Audio src={staticFile('mood/music.wav')} />
  </AbsoluteFill>
);
