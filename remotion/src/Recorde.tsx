import React, {useEffect, useState} from 'react';
import {
  AbsoluteFill, Sequence, Img, OffthreadVideo, Audio, Loop, staticFile,
  useCurrentFrame, useVideoConfig, interpolate, spring, continueRender, delayRender, Easing,
} from 'remotion';

export const YEL = '#FFCD04';
export const GRN = '#00A859';
export const INK = '#04120A';
export const A: React.CSSProperties = {fontFamily: 'Anton, Impact, sans-serif', lineHeight: 0.92};
export const I: React.CSSProperties = {fontFamily: 'Inter, Arial, sans-serif', fontWeight: 800};
export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

export const useFont = () => {
  const [h] = useState(() => delayRender('font'));
  useEffect(() => {
    const f = new FontFace('Anton', `url(${staticFile('anton.woff2')})`);
    f.load().then((ff) => { (document.fonts as any).add(ff); continueRender(h); });
  }, [h]);
};

export const Grade: React.FC<{children: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{filter: 'contrast(1.07) saturate(1.12)'}}>{children}</AbsoluteFill>
);

export const Vignette: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 100%)'}} />
);

export const Shade: React.FC<{strong?: boolean}> = ({strong}) => (
  <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(4,18,10,.6) 0%, rgba(4,18,10,0) 16%, rgba(4,18,10,0) ${strong ? 40 : 48}%, rgba(4,18,10,.9) 76%, rgba(4,18,10,.95) 100%)`}} />
);

export const Photo: React.FC<{src: string; dur: number; ox?: number; oy?: number; from?: number; to?: number; pos?: string}> =
({src, dur, ox = 50, oy = 40, from = 1.04, to = 1.18, pos = '50% 40%'}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], [from, to], {...clamp, easing: Easing.out(Easing.quad)});
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: INK}}>
      <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos,
        transform: `scale(${s})`, transformOrigin: `${ox}% ${oy}%`}} />
    </AbsoluteFill>
  );
};

// whip-in: scene slides up fast with a flash, plus a whoosh
export const Cut: React.FC<{children: React.ReactNode; sfx?: boolean}> = ({children, sfx = true}) => {
  const f = useCurrentFrame();
  const y = interpolate(f, [0, 7], [140, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  const sc = interpolate(f, [0, 9], [1.1, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const flash = interpolate(f, [0, 5], [0.5, 0], clamp);
  return (
    <AbsoluteFill style={{transform: `translateY(${y}px) scale(${sc})`}}>
      {children}
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
      {sfx && <Audio src={staticFile('whoosh.wav')} volume={0.35} />}
    </AbsoluteFill>
  );
};

// big words that slam in (scale down + shake)
export const Slam: React.FC<{t: string; at: number; size: number; c?: string}> = ({t, at, size, c = '#fff'}) => {
  const f = useCurrentFrame() - at;
  if (f < 0) return null;
  const s = interpolate(f, [0, 5], [1.9, 1], {...clamp, easing: Easing.out(Easing.back(1.4))});
  const o = interpolate(f, [0, 3], [0, 1], clamp);
  const shake = f < 8 ? Math.sin(f * 2.3) * (8 - f) * 1.5 : 0;
  return (
    <div style={{...A, fontSize: size, color: c, opacity: o, transform: `scale(${s}) translateX(${shake}px)`, transformOrigin: '0% 60%',
      textShadow: '0 8px 40px rgba(0,0,0,.5)'}}>{t}</div>
  );
};

export const Kicker: React.FC<{t: string; bg?: string; fg?: string; at?: number}> = ({t, bg = YEL, fg = INK, at = 0}) => {
  const f = useCurrentFrame() - at;
  const w = interpolate(f, [0, 8], [0, 100], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <div style={{display: 'inline-block', background: bg, color: fg, ...I, fontSize: 30, letterSpacing: 5, padding: '10px 22px',
      borderRadius: 40, marginBottom: 20, clipPath: `inset(0 ${100 - w}% 0 0 round 40px)`}}>{t}</div>
  );
};

export const Lines: React.FC<{lines: {t: string; c?: string; size?: number}[]; delay?: number}> = ({lines, delay = 4}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <>
      {lines.map((l, i) => {
        const p = spring({frame: f - delay - i * 5, fps, config: {damping: 15, stiffness: 150}});
        return (
          <div key={i} style={{overflow: 'hidden', paddingTop: 18, marginTop: -18}}>
            <div style={{...A, fontSize: l.size ?? 150, color: l.c ?? '#fff', transform: `translateY(${(1 - p) * 115}%)`,
              textShadow: '0 6px 30px rgba(0,0,0,.45)'}}>{l.t}</div>
          </div>
        );
      })}
    </>
  );
};

export const Box: React.FC<{top: number; children: React.ReactNode}> = ({top, children}) => (
  <div style={{position: 'absolute', left: 72, right: 72, top}}>{children}</div>
);

const TopTag: React.FC<{right?: string}> = ({right = '12/11'}) => (
  <div style={{position: 'absolute', left: 72, right: 72, top: 110, display: 'flex', justifyContent: 'space-between',
    ...I, fontSize: 25, letterSpacing: 4, color: '#fff', textShadow: '0 2px 12px rgba(0,0,0,.7)'}}>
    <span>BRASILEIRO LOTERIAS CAIXA</span><span style={{color: YEL}}>{right}</span>
  </div>
);

export const Progress: React.FC<{total: number}> = ({total}) => {
  const f = useCurrentFrame();
  return <div style={{position: 'absolute', left: 0, top: 0, height: 8, width: `${(f / total) * 100}%`, background: YEL}} />;
};

// ---------- scenes ----------
const Hook: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const stripe = interpolate(f, [18, 30], [0, 100], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill>
      <Photo src="ent2.jpg" dur={dur} ox={76} oy={42} from={1.12} to={1.35} />
      <Shade strong />
      <Audio src={staticFile('boom.wav')} volume={0.9} />
      <Sequence from={9}><Audio src={staticFile('boom.wav')} volume={0.8} /></Sequence>
      <Box top={1060}>
        <Kicker t="100M · T72" />
        <Slam t="RECORDE" at={2} size={196} />
        <Slam t="MUNDIAL." at={11} size={196} c={YEL} />
        <div style={{display: 'flex', height: 14, marginTop: 22, width: `${stripe}%`, overflow: 'hidden', borderRadius: 7}}>
          <div style={{flex: 1, background: GRN}} /><div style={{flex: 1, background: YEL}} /><div style={{flex: 1, background: '#2A5CAA'}} />
        </div>
      </Box>
    </AbsoluteFill>
  );
};

const Resultado: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const v = interpolate(f, [6, 46], [0, 14.49], {...clamp, easing: Easing.out(Easing.cubic)});
  const txt = v.toFixed(2).padStart(5, '0');
  const stamp = spring({frame: f - 50, fps, config: {damping: 10, stiffness: 180}});
  const rows = [
    {p: '1º', n: 'YURI COSTA', t: '14.49', hi: true},
    {p: '2º', n: 'FELIPE COSTA', t: '15.27'},
    {p: '3º', n: 'JOÃO CUNHA', t: '15.55'},
  ];
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 30%, #0B3A22 0%, ${INK} 70%)`}}>
      <Sequence from={50}><Audio src={staticFile('boom.wav')} volume={1} /></Sequence>
      <Box top={300}>
        <div style={{...I, fontSize: 30, letterSpacing: 6, color: '#CDD2DA'}}>100M MASCULINO · T72</div>
        <div style={{...A, fontSize: 330, color: YEL, marginTop: 16, letterSpacing: -4, fontVariantNumeric: 'tabular-nums'}}>{txt}</div>
        <div style={{marginTop: 30, display: 'inline-block', transform: `scale(${interpolate(stamp, [0, 1], [2.4, 1])}) rotate(${interpolate(stamp, [0, 1], [-14, -3])}deg)`,
          opacity: stamp > 0.02 ? 1 : 0, transformOrigin: '20% 50%'}}>
          <div style={{...A, fontSize: 84, color: INK, background: '#fff', padding: '14px 30px', borderRadius: 14, border: `6px solid ${YEL}`}}>RECORDE MUNDIAL</div>
        </div>
      </Box>
      <Box top={990}>
        {rows.map((r, i) => {
          const p = spring({frame: f - 62 - i * 6, fps, config: {damping: 16}});
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, padding: '24px 28px', marginBottom: 14, borderRadius: 20,
              background: r.hi ? YEL : 'rgba(255,255,255,.08)', color: r.hi ? INK : '#fff', opacity: p, transform: `translateX(${(1 - p) * 80}px)`,
              border: r.hi ? 'none' : '2px solid rgba(255,255,255,.2)'}}>
              <div style={{...A, fontSize: 62, width: 80}}>{r.p}</div>
              <div style={{...A, fontSize: 62, flex: 1}}>{r.n}</div>
              <div style={{...A, fontSize: 62}}>{r.t}</div>
            </div>
          );
        })}
        <div style={{...I, fontWeight: 700, fontSize: 24, color: '#9FB3A6', marginTop: 10, opacity: interpolate(f, [80, 90], [0, 1], clamp)}}>
          Resultado oficial · 12/11/2026
        </div>
      </Box>
    </AbsoluteFill>
  );
};

const QUOTE = ['“TÔ', 'MUITO', 'FELIZ', 'POR', 'SABER', 'QUE', 'EU', 'BATI', 'UM', 'RECORDE', 'MUNDIAL.”'];
const Quote: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Photo src="ent1.jpg" dur={dur} ox={76} oy={38} from={1.25} to={1.5} />
      <Shade strong />
      <Box top={1020}>
        <Kicker t="YURI, DEPOIS DA PROVA" bg="#fff" />
        <div style={{display: 'flex', flexWrap: 'wrap', columnGap: 22, rowGap: 0}}>
          {QUOTE.map((w, i) => {
            const at = 8 + i * 5;
            const o = interpolate(f, [at, at + 4], [0, 1], clamp);
            const y = interpolate(f, [at, at + 6], [30, 0], {...clamp, easing: Easing.out(Easing.cubic)});
            const hot = w.startsWith('RECORDE') || w.startsWith('MUNDIAL');
            return <span key={i} style={{...A, fontSize: 110, color: hot ? YEL : '#fff', opacity: o, transform: `translateY(${y}px)`,
              display: 'inline-block', textShadow: '0 6px 30px rgba(0,0,0,.5)'}}>{w}</span>;
          })}
        </div>
      </Box>
    </AbsoluteFill>
  );
};

export const Clip: React.FC<{src: string; start: number; dur: number; vol?: number; rate?: number}> = ({src, start, dur, vol = 1, rate = 1}) => {
  const f = useCurrentFrame();
  const v = interpolate(f, [0, 6, dur - 6, dur], [0, vol, vol, 0], clamp);
  return <OffthreadVideo src={staticFile(src)} startFrom={start} playbackRate={rate} volume={v}
    style={{width: '100%', height: '100%', objectFit: 'cover'}} />;
};

const XFade: React.FC<{a: React.ReactNode; b: React.ReactNode; at: number; len?: number}> = ({a, b, at, len = 10}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [at, at + len], [0, 1], clamp);
  return (<AbsoluteFill>{a}<AbsoluteFill style={{opacity: o}}>{b}</AbsoluteFill></AbsoluteFill>);
};

const Amanha: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const row = (i: number) => {
    const p = spring({frame: f - 18 - i * 7, fps, config: {damping: 18}});
    return {opacity: p, transform: `translateX(${(1 - p) * -60}px)`};
  };
  const box: React.CSSProperties = {display: 'flex', alignItems: 'center', gap: 28, background: 'rgba(255,255,255,.08)',
    border: '2px solid rgba(255,255,255,.25)', borderRadius: 22, padding: '22px 28px'};
  const pill = (bg: string): React.CSSProperties => ({...A, fontSize: 40, background: bg, padding: '10px 20px', borderRadius: 12, color: '#fff'});
  return (
    <AbsoluteFill>
      <Photo src="shaka.jpg" dur={dur} ox={50} oy={30} from={1.15} to={1.05} pos="50% 20%" />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(4,18,10,.35) 0%, rgba(4,18,10,.2) 30%, rgba(4,18,10,.94) 55%, #04120A 100%)'}} />
      <Box top={880}><Kicker t="SEXTA · 13/11" /><Lines lines={[{t: 'E AMANHÃ', size: 130}, {t: 'TEM MAIS.', c: YEL, size: 130}]} /></Box>
      <div style={{position: 'absolute', left: 72, right: 72, top: 1270, display: 'flex', flexDirection: 'column', gap: 16}}>
        <div style={{...box, ...row(0)}}>
          <div style={{...A, fontSize: 76, color: YEL, width: 240}}>09H18</div>
          <div style={{...A, fontSize: 58, flex: 1, color: '#fff'}}>400M</div><div style={pill(GRN)}>T72</div>
        </div>
        <div style={{...box, ...row(1)}}>
          <div style={{...A, fontSize: 76, color: YEL, width: 240}}>15H10</div>
          <div style={{...A, fontSize: 50, flex: 1, color: '#fff'}}>ARREMESSO DE PESO</div><div style={pill('#2A5CAA')}>F33</div>
        </div>
        <div style={{...I, fontSize: 30, color: '#fff', marginTop: 8, ...row(2)}}>@yuri_costa_t72</div>
      </div>
    </AbsoluteFill>
  );
};

// race: normal speed, then slow-mo on the final metres
export const Race: React.FC<{fast: number; slow: number; fastFrom: number; slowFrom: number; caption?: boolean}> =
({fast, slow, fastFrom, slowFrom, caption = true}) => (
  <AbsoluteFill>
    <Sequence durationInFrames={fast}><Clip src="prova60.mp4" start={fastFrom} dur={fast} vol={1} rate={1.15} /></Sequence>
    <Sequence from={fast} durationInFrames={slow}>
      <Clip src="prova60.mp4" start={slowFrom} dur={slow} vol={0.5} rate={0.55} />
      <AbsoluteFill style={{background: '#fff', opacity: 0}} />
    </Sequence>
    <Vignette /><Shade />
    {caption && (
      <>
        <Sequence durationInFrames={fast}><Box top={1180}><Kicker t="100M · FRAME RUNNING" /><Lines lines={[{t: 'É AGORA,'}, {t: 'YURI!', c: YEL}]} /></Box></Sequence>
        <Sequence from={fast}><Box top={1180}><Kicker t="CÂMERA LENTA" bg="#fff" /><Lines lines={[{t: 'OS ÚLTIMOS'}, {t: 'METROS.', c: YEL}]} /></Box></Sequence>
      </>
    )}
  </AbsoluteFill>
);

// ---------- REEL (feed) ----------
const R = {
  hook: [0, 75], aquec: [75, 90], larg: [165, 54], race: [219, 390], res: [609, 150],
  quote: [759, 120], tor: [879, 135], fim: [1014, 156],
} as const;
export const REEL_TOTAL = 1170;

export const RecordeReel: React.FC = () => {
  useFont();
  const s = (k: keyof typeof R) => ({from: R[k][0], durationInFrames: R[k][1]});
  return (
    <AbsoluteFill style={{background: INK}}>
      <Loop durationInFrames={700}><Audio src={staticFile('pista.mp4')} startFrom={10} volume={0.3} /></Loop>
      <Grade>
        <Sequence {...s('hook')}><Hook dur={75} /></Sequence>
        <Sequence {...s('aquec')}><Cut>
          <Clip src="aquec.mp4" start={0} dur={90} vol={0.5} /><Shade />
          <Box top={1180}><Kicker t="12/11 · IBIRAPUERA" /><Lines lines={[{t: 'ANTES DA'}, {t: 'LARGADA…', c: YEL}]} /></Box>
        </Cut></Sequence>
        <Sequence {...s('larg')}><Cut>
          <Photo src="largada.jpg" dur={54} ox={48} oy={45} from={1.05} to={1.3} /><Shade />
          <Box top={1180}><Lines lines={[{t: 'FOCO.'}]} /></Box>
        </Cut></Sequence>
        {/* 165f @1.15x covers clip 0.6s→6.9s ; 225f @0.55x covers 8.6s→12.7s */}
        <Sequence {...s('race')}><Cut><Race fast={165} slow={225} fastFrom={18} slowFrom={258} /></Cut></Sequence>
        <Sequence {...s('res')}><Cut><Resultado /></Cut></Sequence>
        <Sequence {...s('quote')}><Cut><Quote dur={120} /></Cut></Sequence>
        <Sequence {...s('tor')}><Cut>
          <XFade at={66} a={<Photo src="tor2.jpg" dur={75} ox={50} oy={45} from={1.0} to={1.12} />}
            b={<Sequence from={66}><Photo src="familia.jpg" dur={70} ox={50} oy={30} from={1.0} to={1.1} pos="50% 30%" /></Sequence>} />
          <Shade /><Box top={1180}><Lines lines={[{t: 'E A TORCIDA'}, {t: 'VIU DE PERTO.', c: YEL}]} /></Box>
        </Cut></Sequence>
        <Sequence {...s('fim')}><Cut><Amanha dur={156} /></Cut></Sequence>
      </Grade>
      <Sequence durationInFrames={R.fim[0]}><TopTag /></Sequence>
      <Progress total={REEL_TOTAL} />
    </AbsoluteFill>
  );
};

// ---------- STORY (15s) ----------
const T = {hook: [0, 60], race: [60, 150], res: [210, 120], tor: [330, 45], fim: [375, 105]} as const;
export const STORY_TOTAL = 480;

export const RecordeStory: React.FC = () => {
  useFont();
  const s = (k: keyof typeof T) => ({from: T[k][0], durationInFrames: T[k][1]});
  return (
    <AbsoluteFill style={{background: INK}}>
      <Grade>
        <Sequence {...s('hook')}><Hook dur={60} /></Sequence>
        <Sequence {...s('race')}><Cut><Race fast={45} slow={105} fastFrom={150} slowFrom={330} caption={false} />
          <Box top={1180}><Kicker t="100M · T72" /><Lines lines={[{t: 'VOANDO'}, {t: 'BAIXO.', c: YEL}]} /></Box>
        </Cut></Sequence>
        <Sequence {...s('res')}><Cut><Resultado /></Cut></Sequence>
        <Sequence {...s('tor')}><Cut><Photo src="tor2.jpg" dur={45} ox={50} oy={45} from={1.0} to={1.1} /><Shade />
          <Box top={1180}><Lines lines={[{t: 'É DO BRASIL!', c: YEL}]} /></Box></Cut></Sequence>
        <Sequence {...s('fim')}><Cut><Amanha dur={105} /></Cut></Sequence>
      </Grade>
      <Sequence durationInFrames={T.fim[0]}><TopTag /></Sequence>
      <Progress total={STORY_TOTAL} />
    </AbsoluteFill>
  );
};
