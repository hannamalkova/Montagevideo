import './fonts';
import {AbsoluteFill, OffthreadVideo, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import data from './gifts_words.json';

export const GIFTS_FPS = 30;
const f = (s) => Math.round(s * GIFTS_FPS);

// Talking-head reel about the judgement of parents' St Nicholas gifts. Threads screenshots
// pop up as stickers while she talks about them; one-word captions in Proxima Nova Bold.
export const giftsDefault = {
  duration: 47.2,
  words: data.words,
  stickers: [
    {src: 'gifts/grinch.jpg', from: 11.0, to: 18.9, rot: -2},   // "і відкрила Threads… звідки стільки осуду"
    {src: 'gifts/diana.jpg', from: 18.9, to: 25.05, rot: 2},    // "поклали гору подарунків — погані батьки"
    {src: 'gifts/lanna.jpg', from: 25.05, to: 33.5, rot: -1.5}, // "поклали один подарунок — недостатньо"
  ],
};
export const giftsDuration = (p) => f(p.duration);

const Sticker = ({src, len, rot}) => {
  const fr = useCurrentFrame();
  const s = interpolate(fr, [0, 6], [0.8, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.back(1.6))});
  const op = interpolate(fr, [0, 4, len - 5, len], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 950, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: op}}>
      <Img src={staticFile(src)} style={{width: 560, borderRadius: 24, transform: `scale(${s}) rotate(${rot}deg)`,
        transformOrigin: '50% 0%', boxShadow: '0 14px 40px rgba(0,0,0,0.35), 0 2px 8px rgba(0,0,0,0.25)'}} />
    </div>
  );
};

export const Gifts = ({words, stickers, video = 'gifts/base.mp4', captionTop = 1490}) => {
  const fr = useCurrentFrame();
  const t = fr / GIFTS_FPS;
  const cur = words.find((w) => t >= w.from && t < w.to);
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile(video)} />
      {stickers.map((s, i) => (
        <Sequence key={i} from={f(s.from)} durationInFrames={f(s.to) - f(s.from)}>
          <Sticker src={s.src} len={f(s.to) - f(s.from)} rot={s.rot} />
        </Sequence>
      ))}
      {cur && (
        <div style={{position: 'absolute', left: 60, right: 60, top: captionTop, textAlign: 'center', color: 'white',
          fontFamily: 'Proxima Nova', fontWeight: 700, fontSize: 70, lineHeight: '78px',
          textShadow: '0 2px 6px rgba(0,0,0,0.5), 0 0 18px rgba(0,0,0,0.3)'}}>
          {cur.text.toLowerCase().replace(/[.,!?…«»]/g, '')}
        </div>
      )}
    </AbsoluteFill>
  );
};

// Same talking-head caption style, no stickers (IMG_8191: 'шок в шоці', winter fair at VDNH).
import data2 from './sub2_words.json';
export const sub2Default = {duration: 25.3, words: data2.words, stickers: [], video: 'sub2/base.mp4', captionTop: 1300};
