import '@fontsource/montserrat/300.css';
import '@fontsource/montserrat/400.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import '@fontsource/montserrat/800.css';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';

export const K6_FPS = 30;
const f = (s) => Math.round(s * K6_FPS);

// Fast moments from a 2-hour Christmas shoot (base cut: tools/k6_edit.py, original colours, silent).
// Blog type: Montserrat SemiBold hook, Light aside, numbers in Bold.
export const k6Default = {line1: 'моменти, які хочеться', line2: ['поставити на паузу'], until: 10, holdTitle: true, animate: false, duration: 35.033333, showTitle: true};
export const k6Duration = (p) => f(p.duration);

const shadow = '0 2px 4px rgba(0,0,0,0.55), 0 3px 14px rgba(0,0,0,0.45), 0 0 30px rgba(0,0,0,0.3)';

export const K6 = ({line1, line2, until, showTitle = true, holdTitle = false, animate = true}) => {
  const fr = useCurrentFrame();
  const inA = animate ? interpolate(fr, [0, 8], [0, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}) : 1;
  const inB = animate ? interpolate(fr, [10, 18], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}) : 1;
  const out = holdTitle ? (fr < f(until) ? 1 : 0) : interpolate(fr, [f(until) - 8, f(until)], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('k6/base.mp4')} />
      <div style={{position: 'absolute', top: 1000, left: 40, right: 40, textAlign: 'center', color: 'white', textShadow: shadow, opacity: showTitle ? out : 0}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 400, fontSize: 54, lineHeight: '62px', letterSpacing: '-0.02em', opacity: inA,
          transform: `translateY(${(1 - inA) * 24}px)`}}>{line1}</div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 400, fontSize: 54, lineHeight: '62px', letterSpacing: '-0.02em', marginTop: 0, opacity: inB,
          transform: `translateY(${(1 - inB) * 24}px)`}}>
          {line2.map((t, i) => <div key={i}>{t}</div>)}
        </div>
      </div>
    </AbsoluteFill>
  );
};
