// The blog's fonts (Proxima Nova family, supplied by the user; files live in
// remotion/public/fonts and are not committed because they are licensed).
// Import this module in any composition and use:
//   fontFamily: 'Proxima Nova'            weights 250 (Thin), 400 (Regular), 700 (Bold)
//   fontFamily: 'Proxima Nova Condensed'  weights 250 (Thin), 700 (Bold)
import {continueRender, delayRender, staticFile} from 'remotion';

const FACES = [
  ['Proxima Nova', 'ProximaNovaT-Thin.ttf', 250],
  ['Proxima Nova', 'ProximaNova-Regular.ttf', 400],
  ['Proxima Nova', 'ProximaNova-Bold.ttf', 700],
  ['Proxima Nova Condensed', 'ProximaNovaCond-Thin.ttf', 250],
  ['Proxima Nova Condensed', 'ProximaNovaCond-Bold.ttf', 700],
];

if (typeof document !== 'undefined' && !window.__proximaLoaded) {
  window.__proximaLoaded = true;
  const handle = delayRender('Loading Proxima Nova');
  Promise.all(FACES.map(([family, file, weight]) => {
    const face = new FontFace(family, `url(${staticFile(`fonts/${file}`)}) format('truetype')`, {weight: String(weight)});
    document.fonts.add(face);
    return face.load();
  })).then(() => continueRender(handle)).catch((e) => { console.error(e); continueRender(handle); });
}
