import './fonts';
import {AbsoluteFill, OffthreadVideo, Audio, Sequence, staticFile} from 'remotion';

export const MUM_FPS = 30;
// "та сама мама… / інший день…" — reference layout: six ~3 s shots alternating a tired mum and a
// happy day with the kids; small bold caption in the upper quarter. Reference sound, Proxima Nova.
export const mumDefault = {
  cuts: [0, 3.06667, 6.3, 9.2, 12.2333, 15.2667, 18.36],
  captions: ['та сама мама…', 'інший день…'],
  captionTop: 250,
};
export const mumDuration = (p) => Math.round(p.cuts[p.cuts.length - 1] * MUM_FPS);

export const MumReel = ({cuts, captions, captionTop}) => (
  <AbsoluteFill style={{backgroundColor: 'black'}}>
    <OffthreadVideo src={staticFile('mum/edit.mp4')} muted style={{width: 1080, height: 1920}} />
    <Audio src={staticFile('mum/music.wav')} />
    {cuts.slice(0, -1).map((a, i) => (
      <Sequence key={i} from={Math.round(a * MUM_FPS)} durationInFrames={Math.round(cuts[i + 1] * MUM_FPS) - Math.round(a * MUM_FPS)}>
        <div style={{position: 'absolute', top: captionTop, left: 0, right: 0, textAlign: 'center', color: 'white',
          fontFamily: 'Proxima Nova', fontWeight: 700, fontSize: 52, lineHeight: '60px',
          textShadow: '0 0 3px rgba(0,0,0,0.8), 0 1px 6px rgba(0,0,0,0.5)'}}>{captions[i % 2]}</div>
      </Sequence>
    ))}
  </AbsoluteFill>
);
