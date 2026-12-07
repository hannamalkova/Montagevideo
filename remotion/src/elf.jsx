import '@fontsource/montserrat/500.css';
import '@fontsource/montserrat/500-italic.css';
import '@fontsource/montserrat/700.css';
import {AbsoluteFill, OffthreadVideo, Img, staticFile, useCurrentFrame, interpolate} from 'remotion';
import data from './elf_subs.json';

export const ELF_FPS = 30;
const f = (s) => Math.round(s * ELF_FPS);

// 'Ельфи' vlog (1 December): the elves' letter and advent calendars for the boys.
// Base cut with live sound and original colours from tools/elf_edit.py; here only the
// title card (reference layout: "*(… vlog)" + italic lines with /01 tags + the user's stickers),
// placed low so it does not cover the face, in the blog's heavier weights
// and small centred subtitles. Fonts: blog Montserrat.
export const elfDefault = {
  title: '*(перший Christmas vlog)',
  lines: ['як до нас завітали ельфи', 'і які завдання лишили'],
  titleUntil: 5.0,
  // one word at a time, like the blog's captions; none over her intro (user: start at 'Подивимося…')
  subs: data.words.slice(data.words.findIndex((w) => w.text.startsWith('Подивимося'))),
};
export const elfDuration = () => f(data.duration);

const shadow = '0 1px 3px rgba(0,0,0,0.6), 0 0 14px rgba(0,0,0,0.35)';

const Title = ({title, lines, until}) => {
  const fr = useCurrentFrame();
  const op = interpolate(fr, [0, 6, f(until) - 8, f(until)], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const tag = {fontFamily: 'Montserrat', fontWeight: 500, fontSize: 18, verticalAlign: 'top', marginLeft: 6, opacity: 0.85};
  const line = (text, i, indent) => (
    <div key={i} style={{paddingLeft: indent, fontFamily: 'Montserrat', fontStyle: 'italic', fontWeight: 500, fontSize: 60, lineHeight: '68px'}}>
      {i === 1 && <span style={{...tag, marginLeft: 0, marginRight: 6}}>/02</span>}
      {text}
      {i !== 1 && <span style={tag}>/0{i + 1}</span>}
    </div>
  );
  return (
    <AbsoluteFill style={{opacity: op, color: 'white', textShadow: shadow}}>
      <div style={{position: 'absolute', top: 1060, left: 0, right: 0, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 64, letterSpacing: '-0.02em', marginBottom: 14}}>{title}</div>
        <div>
          {line(lines[0], 0, 0)}
          {line(lines[1], 1, 70)}
        </div>
      </div>
      {/* user's stickers: crochet tree and glossy gift (backgrounds keyed out) */}
      <Img src={staticFile('elf/tree.png')} style={{position: 'absolute', top: 840, right: 50, width: 150,
        transform: `rotate(${8 + Math.sin(fr / 10) * 3}deg)`, filter: 'drop-shadow(0 6px 12px rgba(0,0,0,0.35))'}} />
      <Img src={staticFile('elf/gift.png')} style={{position: 'absolute', top: 1290, left: 60, width: 140,
        transform: `rotate(${-10 + Math.sin(fr / 12 + 1) * 4}deg)`, filter: 'drop-shadow(0 6px 12px rgba(0,0,0,0.35))'}} />
    </AbsoluteFill>
  );
};

export const Elf = ({title, lines, titleUntil, subs}) => {
  const fr = useCurrentFrame();
  const t = fr / ELF_FPS;
  const cur = subs.find((s) => t >= s.from && t < s.to);
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('elf/base.mp4')} />
      <Title title={title} lines={lines} until={titleUntil} />
      {cur && (
        <div style={{position: 'absolute', left: 60, right: 60, top: 1400, textAlign: 'center', color: 'white',
          fontFamily: 'Montserrat', fontWeight: 700, fontSize: 64, lineHeight: '72px', letterSpacing: '-0.01em',
          textShadow: '0 2px 6px rgba(0,0,0,0.45), 0 0 18px rgba(0,0,0,0.25)'}}>
          {cur.text.toLowerCase().replace(/[.,!?…«»]/g, '')}
        </div>
      )}
    </AbsoluteFill>
  );
};
