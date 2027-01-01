import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/700.css';
import {
  registerRoot, Composition, AbsoluteFill, OffthreadVideo, Sequence, Audio,
  staticFile, useVideoConfig,
} from 'remotion';
import {SnowReel, snowDefault, snowDuration, SNOW_FPS} from './snow';
import {CareReel, careDefault, careDuration, CARE_FPS} from './care';
import {MumReel, mumDefault, mumDuration, MUM_FPS} from './samemum';
import {PlanReel, planDefault, planDuration, PLAN_FPS} from './plan2027';
import {HolidayReel, holidayDefault, holidayDuration, HOLIDAY_FPS} from './holiday';
import {Mood, moodDefault, moodDuration, MOOD_FPS} from './mood';
import {Ref9, ref9Default, ref9Duration, REF9_FPS} from './ref9';
import {Trend, trendDefault, trendDuration, TREND_FPS} from './trend';
import {Bal, balDefault, balDuration, BAL_FPS} from './bal';
import {Gifts, giftsDefault, giftsDuration, GIFTS_FPS, sub2Default} from './gifts';
import {K6, k6Default, k6Duration, K6_FPS} from './k6';
import {Elf, elfDefault, elfDuration, ELF_FPS} from './elf';
import {Vechir, vechirDefault, vechirDuration, VECHIR_FPS} from './vechir';
import {Soon2, soon2Default, soon2Duration, SOON2_FPS} from './soon2';
import {Soon, soonDefault, soonDuration, SOON_FPS} from './soon';
import {Self, selfDefault, selfDuration, SELF_FPS} from './self';
import {Love2, love2Default, love2Duration, LOVE2_FPS} from './love2';
import {Love, loveDefault, loveDuration, LOVE_FPS} from './love';
import {Gym, gymDefault, gymDuration, GYM_FPS} from './gym';
import {Thanks, thanksDefault, thanksDuration, THANKS_FPS} from './thanks';
import {Behind, behindDefault, behindDuration, BEHIND_FPS} from './behind';
import {Ranok, ranokDefault, ranokDuration, RANOK_FPS} from './ranok';
import {Mama, mamaDefault, mamaDuration, MAMA_FPS} from './mama';
import {Animals, animalsDefault, animalsDuration, ANIMALS_FPS} from './animals';

const FPS = 30;
const YELLOW = '#EBC620';

const font = {
  fontFamily: 'Montserrat',
  fontSize: 44,
  lineHeight: '51px',
  color: 'white',
  letterSpacing: 0.2,
  // Source has a bright ceiling behind the text (reference had a beige wall),
  // so a soft shadow keeps it readable.
  textShadow: '0 2px 3px rgba(0,0,0,0.55), 0 0 14px rgba(0,0,0,0.45)',
};

const List = ({items, top}) => (
  <div style={{position: 'absolute', left: 129, top, ...font, fontWeight: 600}}>
    {items.map((it, i) => (
      <div key={i} style={{color: it.yellow ? YELLOW : 'white'}}>{`${i + 1}. ${it.text}`}</div>
    ))}
  </div>
);

// Timing (seconds, output timeline) mirrors the reference:
// list -> kid sits, his line -> hug, updated list.
const Trener = ({trimStart, lineAt, listAt}) => {
  const {durationInFrames} = useVideoConfig();
  const f = (s) => Math.round(s * FPS);
  const base = [
    {text: 'Скласти план тренувань'},
    {text: 'Купити спортінвентар'},
    {text: 'Оплатити оренду'},
  ];
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('IMG_4243_lock_slow.mp4')} startFrom={f(trimStart)} muted />
      {/* Reference track, extended by 3 intro beats so its drop lands on the kid's line */}
      <Audio src={staticFile('music_v4.wav')} />
      <Sequence durationInFrames={f(lineAt)}>
        <List items={base} top={308} />
      </Sequence>
      <Sequence from={f(lineAt)} durationInFrames={f(listAt) - f(lineAt)}>
        <div style={{position: 'absolute', left: 0, right: 0, top: 368, textAlign: 'center',
          ...font, fontWeight: 700, color: YELLOW}}>
          – Сенсейко, я загубив капці
        </div>
      </Sequence>
      <Sequence from={f(listAt)} durationInFrames={durationInFrames - f(listAt)}>
        <List items={[{text: 'Знайти капці', yellow: true}, ...base]} top={322} />
      </Sequence>
    </AbsoluteFill>
  );
};

const Root = () => (
  <>
  <Composition
    id="Trener"
    component={Trener}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={Math.round(10.35 * FPS)}
    defaultProps={{trimStart: 0.1, lineAt: 4.65, listAt: 6.9}}
  />
  <Composition
    id="Animals"
    component={Animals}
    fps={ANIMALS_FPS}
    width={1080}
    height={1920}
    durationInFrames={animalsDuration(animalsDefault)}
    defaultProps={animalsDefault}
    calculateMetadata={({props}) => ({durationInFrames: animalsDuration(props)})}
  />
  <Composition
    id="Mama"
    component={Mama}
    fps={MAMA_FPS}
    width={1080}
    height={1920}
    durationInFrames={mamaDuration(mamaDefault)}
    defaultProps={mamaDefault}
  />
  <Composition
    id="Ranok"
    component={Ranok}
    fps={RANOK_FPS}
    width={1080}
    height={1920}
    durationInFrames={ranokDuration(ranokDefault)}
    defaultProps={ranokDefault}
  />
  <Composition
    id="Behind"
    component={Behind}
    fps={BEHIND_FPS}
    width={1080}
    height={1920}
    durationInFrames={behindDuration(behindDefault)}
    defaultProps={behindDefault}
  />
  <Composition
    id="Thanks"
    component={Thanks}
    fps={THANKS_FPS}
    width={1080}
    height={1920}
    durationInFrames={thanksDuration(thanksDefault)}
    defaultProps={thanksDefault}
  />
  <Composition
    id="Gym"
    component={Gym}
    fps={GYM_FPS}
    width={1080}
    height={1920}
    durationInFrames={gymDuration(gymDefault)}
    defaultProps={gymDefault}
  />
  <Composition
    id="Love"
    component={Love}
    fps={LOVE_FPS}
    width={1080}
    height={1920}
    durationInFrames={loveDuration(loveDefault)}
    defaultProps={loveDefault}
  />
  <Composition
    id="Love2"
    component={Love2}
    fps={LOVE2_FPS}
    width={1080}
    height={1920}
    durationInFrames={love2Duration(love2Default)}
    defaultProps={love2Default}
  />
  <Composition
    id="Self"
    component={Self}
    fps={SELF_FPS}
    width={1080}
    height={1920}
    durationInFrames={selfDuration(selfDefault)}
    defaultProps={selfDefault}
  />
  <Composition
    id="Soon"
    component={Soon}
    fps={SOON_FPS}
    width={1080}
    height={1920}
    durationInFrames={soonDuration(soonDefault)}
    defaultProps={soonDefault}
  />
  <Composition
    id="Soon2"
    component={Soon2}
    fps={SOON2_FPS}
    width={1080}
    height={1920}
    durationInFrames={soon2Duration(soon2Default)}
    defaultProps={soon2Default}
  />
  <Composition
    id="Vechir"
    component={Vechir}
    fps={VECHIR_FPS}
    width={1080}
    height={1920}
    durationInFrames={vechirDuration(vechirDefault)}
    defaultProps={vechirDefault}
  />
  <Composition
    id="Elf"
    component={Elf}
    fps={ELF_FPS}
    width={1080}
    height={1920}
    durationInFrames={elfDuration()}
    defaultProps={elfDefault}
  />
  <Composition
    id="K6"
    component={K6}
    fps={K6_FPS}
    width={1080}
    height={1920}
    durationInFrames={k6Duration(k6Default)}
    defaultProps={k6Default}
  />
  <Composition
    id="Gifts"
    component={Gifts}
    fps={GIFTS_FPS}
    width={1080}
    height={1920}
    durationInFrames={giftsDuration(giftsDefault)}
    defaultProps={giftsDefault}
  />
  <Composition
    id="Sub2"
    component={Gifts}
    fps={GIFTS_FPS}
    width={1080}
    height={1920}
    durationInFrames={giftsDuration(sub2Default)}
    defaultProps={sub2Default}
  />
  <Composition
    id="Bal"
    component={Bal}
    fps={BAL_FPS}
    width={1080}
    height={1920}
    durationInFrames={balDuration(balDefault)}
    defaultProps={balDefault}
  />
  <Composition
    id="Trend"
    component={Trend}
    fps={TREND_FPS}
    width={1080}
    height={1920}
    durationInFrames={trendDuration(trendDefault)}
    defaultProps={trendDefault}
  />
  <Composition
    id="Ref9"
    component={Ref9}
    fps={REF9_FPS}
    width={1080}
    height={1920}
    durationInFrames={ref9Duration(ref9Default)}
    defaultProps={ref9Default}
  />
  <Composition
    id="Mood"
    component={Mood}
    fps={MOOD_FPS}
    width={1080}
    height={1920}
    durationInFrames={moodDuration(moodDefault)}
    defaultProps={moodDefault}
  />
  <Composition
    id="Snow"
    component={SnowReel}
    fps={SNOW_FPS}
    width={1080}
    height={1920}
    durationInFrames={snowDuration(snowDefault)}
    defaultProps={snowDefault}
  />
  <Composition
    id="Holiday"
    component={HolidayReel}
    fps={HOLIDAY_FPS}
    width={1080}
    height={1920}
    durationInFrames={holidayDuration(holidayDefault)}
    defaultProps={holidayDefault}
  />
  <Composition
    id="Plan2027"
    component={PlanReel}
    fps={PLAN_FPS}
    width={1080}
    height={1920}
    durationInFrames={planDuration(planDefault)}
    defaultProps={planDefault}
  />
  <Composition
    id="SameMum"
    component={MumReel}
    fps={MUM_FPS}
    width={1080}
    height={1920}
    durationInFrames={mumDuration(mumDefault)}
    defaultProps={mumDefault}
  />
  <Composition
    id="Care2027"
    component={CareReel}
    fps={CARE_FPS}
    width={1080}
    height={1920}
    durationInFrames={careDuration(careDefault)}
    defaultProps={careDefault}
  />
  </>
);

registerRoot(Root);
