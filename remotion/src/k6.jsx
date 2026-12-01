import '@fontsource/montserrat/300.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';

export const K6_FPS = 30;
const f = (s) => Math.round(s * K6_FPS);

// Fast moments from a 2-hour Christmas shoot (base cut: tools/k6_edit.py, original colours, silent).
// Blog type: Montserrat SemiBold hook, Light aside, numbers in Bold.
export const k6Default = {line1: '2 години зйомки', line2: ['', '6', ' образів з ', '4', ' дітьми'], until: 4.2, duration: 35.033333, showTitle: false};
export const k6Duration = (p) => f(p.duration);

const shadow = '0 2px 4px rgba(0,0,0,0.55), 0 3px 14px rgba(0,0,0,0.45), 0 0 30px rgba(0,0,0,0.3)';

export const K6 = ({line1, line2, until, showTitle = true}) => {
  const fr = useCurrentFrame();
  const inA = interpolate(fr, [0, 8], [0, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const inB = interpolate(fr, [10, 18], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const out = interpolate(fr, [f(until) - 8, f(until)], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('k6/base.mp4')} />
      <div style={{position: 'absolute', top: 210, left: 60, right: 60, textAlign: 'center', color: 'white', textShadow: shadow, opacity: showTitle ? out : 0}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 92, lineHeight: '104px', opacity: inA,
          transform: `translateY(${(1 - inA) * 24}px)`}}>{line1}</div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 300, fontSize: 68, lineHeight: '84px', marginTop: 8, opacity: inB,
          transform: `translateY(${(1 - inB) * 24}px)`}}>
          {line2.map((t, i) => <span key={i} style={{fontWeight: /\d/.test(t) ? 700 : 300}}>{t}</span>)}
        </div>
      </div>
    </AbsoluteFill>
  );
};
