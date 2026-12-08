import './fonts';
// reference look (user asked for the reference's fonts here): italic serif + upright serif, both with Cyrillic
import '@fontsource/playfair-display/600-italic.css';
import '@fontsource/cormorant-garamond/700.css';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';

export const TREND_FPS = 30;

// 'трендовий різдвяний декор' — layout from the tinsel-decor reference (two-tone title mid-frame
// over the first shots: warm yellow line + pale blue line), set in her Proxima Nova; static, no animation.
export const trendDefault = {duration: 20.4, line1: ['трендовий', 'різдвяний декор'], line2: 'не за всі гроші світу', until: 3.5};
export const trendDuration = (p) => Math.round(p.duration * TREND_FPS);

const shadow = '0 2px 5px rgba(0,0,0,0.5), 0 0 18px rgba(0,0,0,0.35)';

export const Trend = ({line1, line2, until}) => {
  const fr = useCurrentFrame();
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('trend/base.mp4')} />
      {fr < Math.round(until * TREND_FPS) && (
        <div style={{position: 'absolute', top: 1000, left: 40, right: 40, textAlign: 'center', textShadow: shadow}}>
          <div style={{fontFamily: 'Playfair Display', fontStyle: 'italic', fontWeight: 600, fontSize: 92, lineHeight: '100px', color: '#F4EE72'}}>{[].concat(line1).map((l, i) => <div key={i}>{l}</div>)}</div>
          <div style={{fontFamily: 'Cormorant Garamond', fontWeight: 700, fontSize: 88, lineHeight: '96px', color: '#DCEBF7'}}>{line2}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};
