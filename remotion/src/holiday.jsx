import './fonts';
import {AbsoluteFill, OffthreadVideo, Audio, Sequence, staticFile} from 'remotion';

export const HOLIDAY_FPS = 30;
// "Як починається день мами хлопців на канікулах …" — reference layout: her clip full-frame for
// 4.2 s, then a hard cut to black with the film clip letterboxed mid-frame; the caption stays in the
// same place throughout. Reference sound. Caption in her Proxima Nova.
// v4: bold, lowercase start; just under the film frame (knee level on her clip) — between v1 top and v2 feet.
export const holidayDefault = {
  lines: ['як починається день', 'мами хлопців на канікулах …'],
  cut: 4.2,
  duration: 11.36,
};
export const holidayDuration = (p) => Math.round(p.duration * HOLIDAY_FPS);

export const HolidayReel = ({lines, cut, duration}) => {
  const c = Math.round(cut * HOLIDAY_FPS);
  return <AbsoluteFill style={{backgroundColor: 'black'}}>
    <Sequence durationInFrames={c}>
      <OffthreadVideo src={staticFile('reel6/mine.mp4')} muted style={{width: 1080, height: 1920}} />
    </Sequence>
    <Sequence from={c}>
      <OffthreadVideo src={staticFile('reel6/film.mp4')} muted
        style={{position: 'absolute', top: 669, left: 0, width: 1080, height: 582}} />
    </Sequence>
    <Audio src={staticFile('reel6/audio.wav')} />
    <div style={{position: 'absolute', top: 1290, left: 60, right: 60, textAlign: 'center', color: 'white',
      fontFamily: 'Proxima Nova', fontWeight: 700, fontSize: 52, lineHeight: '86px',
      textShadow: '0 2px 6px rgba(0,0,0,0.6), 0 0 16px rgba(0,0,0,0.35)'}}>
      {lines.map((l) => <div key={l}>{l}</div>)}
    </div>
  </AbsoluteFill>;
};
