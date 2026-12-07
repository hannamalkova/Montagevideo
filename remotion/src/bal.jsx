import './fonts';
import {AbsoluteFill, OffthreadVideo, staticFile} from 'remotion';

export const BAL_FPS = 30;

// Balcony fairy lights: the reference's caption (translated into Ukrainian) in Proxima Nova Thin,
// centred, static for the whole reel like the reference; her extra line below in Regular.
export const balDefault = {
  duration: 31.8,
  lines: ['а потім з’являється він:', 'на голову вищий', 'на тон спокійніший', 'на жарт смішніший',
    'на характер стійкіший', 'на крок сміливіший'],
  extra: 'і любить Різдво так само, як і ти',
};
export const balDuration = (p) => Math.round(p.duration * BAL_FPS);

const shadow = '0 1px 3px rgba(0,0,0,0.55), 0 0 14px rgba(0,0,0,0.35)';

export const Bal = ({lines, extra}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <OffthreadVideo src={staticFile('bal/base.mp4')} />
    <div style={{position: 'absolute', top: 1180, left: 60, right: 60, textAlign: 'center', color: 'white', textShadow: shadow}}>
      {lines.map((l, i) => (
        <div key={i} style={{fontFamily: 'Proxima Nova', fontWeight: 250, fontSize: 52, lineHeight: '60px'}}>{l}</div>
      ))}
      <div style={{fontFamily: 'Proxima Nova', fontWeight: 400, fontSize: 52, lineHeight: '60px', marginTop: 26}}>{extra}</div>
    </div>
  </AbsoluteFill>
);
