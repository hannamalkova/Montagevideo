import './fonts';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';

export const TREND_FPS = 30;

// 'трендовий різдвяний декор' — layout from the tinsel-decor reference (two-tone title mid-frame
// over the first shots: warm yellow line + pale blue line), set in her Proxima Nova; static, no animation.
export const trendDefault = {duration: 17.8, line1: 'трендовий різдвяний', line2: 'декор', until: 3.5};
export const trendDuration = (p) => Math.round(p.duration * TREND_FPS);

const shadow = '0 2px 5px rgba(0,0,0,0.5), 0 0 18px rgba(0,0,0,0.35)';

export const Trend = ({line1, line2, until}) => {
  const fr = useCurrentFrame();
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('trend/base.mp4')} />
      {fr < Math.round(until * TREND_FPS) && (
        <div style={{position: 'absolute', top: 1080, left: 40, right: 40, textAlign: 'center', textShadow: shadow}}>
          <div style={{fontFamily: 'Proxima Nova', fontWeight: 400, fontSize: 84, lineHeight: '90px', color: '#F4EE72'}}>{line1}</div>
          <div style={{fontFamily: 'Proxima Nova', fontWeight: 400, fontSize: 92, lineHeight: '96px', color: '#DCEBF7'}}>{line2}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};
