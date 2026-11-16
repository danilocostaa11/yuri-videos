import React from 'react';
import {
  AbsoluteFill, Sequence, Img, Audio, Loop, staticFile,
  useCurrentFrame, useVideoConfig, interpolate, spring, Easing,
} from 'remotion';
import {
  Grade, Vignette, Shade, Photo, Cut, Slam, Kicker, Lines, Box, Progress, Race,
  YEL, GRN, INK, A, I, clamp, useFont,
} from './Recorde';

const BLUE = '#2A5CAA';

// ---------- CAPA (frame 0 = capa do perfil) ----------
const Capa: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], [1.0, 1.06], clamp);
  return (
    <AbsoluteFill style={{background: INK}}>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile('capa_podio.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 20%',
          transform: `scale(${s})`, transformOrigin: '50% 30%'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(4,18,10,.75) 0%, rgba(4,18,10,0) 22%, rgba(4,18,10,0) 42%, rgba(4,18,10,.92) 66%, #04120A 100%)'}} />
      <div style={{position: 'absolute', left: 72, right: 72, top: 110, display: 'flex', justifyContent: 'space-between', ...I, fontSize: 26, letterSpacing: 5, color: '#fff'}}>
        <span>YURI COSTA</span><span style={{color: YEL}}>@yuri_costa_t72</span>
      </div>
      <div style={{position: 'absolute', left: 72, right: 72, top: 1080}}>
        <div style={{display: 'flex', gap: 0, height: 12, width: 300, borderRadius: 6, overflow: 'hidden', marginBottom: 26}}>
          <div style={{flex: 1, background: GRN}} /><div style={{flex: 1, background: YEL}} /><div style={{flex: 1, background: BLUE}} />
        </div>
        <div style={{...A, fontSize: 168, color: '#fff'}}>RECORDISTA</div>
        <div style={{...A, fontSize: 168, color: YEL}}>MUNDIAL</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 22, marginTop: 26}}>
          <div style={{...A, fontSize: 64, background: '#fff', color: INK, padding: '10px 22px', borderRadius: 14}}>14.49</div>
          <div style={{...I, fontSize: 34, color: '#fff', letterSpacing: 2}}>100M · T72 · FRAME RUNNING</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- pergunta-gancho ----------
const Pergunta: React.FC = () => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, #0B3A22 0%, ${INK} 70%)`}}>
    <Box top={720}>
      <Kicker t="TEMPORADA 2026" />
      <Lines lines={[{t: 'COMO ELE', size: 170}, {t: 'CHEGOU', size: 170}, {t: 'ATÉ AQUI?', c: YEL, size: 170}]} />
    </Box>
  </AbsoluteFill>
);

// ---------- etapa da temporada ----------
const Etapa: React.FC<{dur: number; foto: string; n: string; quando: string; onde: string; titulo: string[]; marca: string; ox?: number; oy?: number; pos?: string}> =
({dur, foto, n, quando, onde, titulo, marca, ox = 50, oy = 40, pos = '50% 40%'}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame: f - 14, fps, config: {damping: 16}});
  return (
    <AbsoluteFill>
      <Photo src={foto} dur={dur} ox={ox} oy={oy} from={1.06} to={1.2} pos={pos} />
      <Vignette /><Shade />
      {/* número da etapa gigante, vazado */}
      <div style={{position: 'absolute', right: 60, top: 160, ...A, fontSize: 300, color: 'transparent', WebkitTextStroke: `4px ${YEL}`, opacity: 0.9,
        transform: `translateY(${(1 - p) * -60}px)`}}>{n}</div>
      <Box top={1060}>
        <Kicker t={`${quando} · ${onde}`} />
        <Lines lines={titulo.map((t, i) => ({t, c: i === titulo.length - 1 ? YEL : '#fff', size: 118}))} />
        <div style={{marginTop: 22, display: 'inline-block', ...A, fontSize: 54, color: INK, background: '#fff', padding: '10px 22px', borderRadius: 12,
          opacity: p, transform: `translateX(${(1 - p) * -40}px)`}}>{marca}</div>
      </Box>
    </AbsoluteFill>
  );
};

// ---------- linha do tempo (ponte) ----------
const Ponte: React.FC = () => {
  const f = useCurrentFrame();
  const w = interpolate(f, [0, 24], [0, 100], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: INK}}>
      <Box top={760}>
        <Kicker t="12/11 · IBIRAPUERA" />
        <Lines lines={[{t: 'E AÍ VEIO', size: 150}, {t: 'O BRASILEIRO.', c: YEL, size: 150}]} />
        <div style={{height: 10, width: `${w}%`, background: YEL, marginTop: 30, borderRadius: 5}} />
      </Box>
    </AbsoluteFill>
  );
};

// ---------- o recorde ----------
const Recorde: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const v = interpolate(f, [6, 44], [0, 14.49], {...clamp, easing: Easing.out(Easing.cubic)});
  const stamp = spring({frame: f - 48, fps, config: {damping: 10, stiffness: 180}});
  const bar = (frame: number) => spring({frame: f - frame, fps, config: {damping: 20}});
  // barras: quanto menor o tempo, maior a barra (relativo ao antigo recorde)
  const b1 = bar(70), b2 = bar(78);
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 30%, #0B3A22 0%, ${INK} 70%)`}}>
      <Sequence from={48}><Audio src={staticFile('boom.wav')} volume={1} /></Sequence>
      <Box top={280}>
        <div style={{...I, fontSize: 30, letterSpacing: 6, color: '#CDD2DA'}}>100M · T72 · 12/11/2026</div>
        <div style={{...A, fontSize: 330, color: YEL, marginTop: 16, letterSpacing: -4}}>{v.toFixed(2).padStart(5, '0')}</div>
        <div style={{marginTop: 26, display: 'inline-block', transform: `scale(${interpolate(stamp, [0, 1], [2.4, 1])}) rotate(${interpolate(stamp, [0, 1], [-14, -3])}deg)`,
          opacity: stamp > 0.02 ? 1 : 0, transformOrigin: '20% 50%'}}>
          <div style={{...A, fontSize: 84, color: INK, background: '#fff', padding: '14px 30px', borderRadius: 14, border: `6px solid ${YEL}`}}>RECORDE MUNDIAL</div>
        </div>
      </Box>
      <Box top={1000}>
        <div style={{...I, fontSize: 26, letterSpacing: 4, color: '#9FB3A6', marginBottom: 18, opacity: b1}}>MELHOR MARCA DO PLANETA</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, marginBottom: 16, opacity: b1}}>
          <div style={{height: 84, width: `${82 * b1}%`, background: YEL, borderRadius: 12, display: 'flex', alignItems: 'center', paddingLeft: 24, boxSizing: 'border-box'}}>
            <span style={{...A, fontSize: 48, color: INK, whiteSpace: 'nowrap'}}>YURI COSTA · BRA</span>
          </div>
          <span style={{...A, fontSize: 60, color: YEL}}>14.49</span>
        </div>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, opacity: b2}}>
          <div style={{height: 84, width: `${74 * b2}%`, background: 'rgba(255,255,255,.14)', border: '2px solid rgba(255,255,255,.25)', borderRadius: 12,
            display: 'flex', alignItems: 'center', paddingLeft: 24, boxSizing: 'border-box'}}>
            <span style={{...A, fontSize: 44, color: '#CDD2DA', whiteSpace: 'nowrap'}}>RECORDE ANTERIOR · ITA</span>
          </div>
          <span style={{...A, fontSize: 60, color: '#CDD2DA'}}>14.61</span>
        </div>
        <div style={{...I, fontWeight: 700, fontSize: 24, color: '#9FB3A6', marginTop: 22, opacity: interpolate(f, [90, 100], [0, 1], clamp)}}>
          Fontes: resultado oficial (12/11/2026) e Comitê Paralímpico Brasileiro
        </div>
      </Box>
    </AbsoluteFill>
  );
};

// ---------- a reportagem ----------
const Materia: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const W = 1000, K = W / 1320; // escala do print
  const enter = spring({frame: f, fps, config: {damping: 16}});
  const pan = interpolate(f, [24, 60], [0, -150], {...clamp, easing: Easing.inOut(Easing.quad)});
  const zoom = interpolate(f, [24, dur], [1, 1.04], clamp);
  const hl = (x0: number, x1: number, y: number, at: number) => {
    const w = interpolate(f, [at, at + 10], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
    return <div style={{position: 'absolute', left: x0 * K, top: (y - 30) * K, width: (x1 - x0) * K * w, height: 62 * K,
      background: 'rgba(255,205,4,.55)', mixBlendMode: 'multiply', borderRadius: 4}} />;
  };
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, #12305A 0%, #081428 75%)`}}>
      <Box top={150}>
        <Kicker t="SAIU NO SITE DO CPB" bg="#fff" />
        <Lines lines={[{t: 'VIROU', size: 120}, {t: 'NOTÍCIA.', c: YEL, size: 120}]} />
      </Box>
      <div style={{position: 'absolute', left: 40, top: 560, width: W, height: 1000, overflow: 'hidden', borderRadius: 26,
        boxShadow: '0 30px 80px rgba(0,0,0,.5)', transform: `translateY(${(1 - enter) * 300}px) rotate(${(1 - enter) * 6 - 1.2}deg)`, background: '#fff'}}>
        <div style={{position: 'relative', transform: `translateY(${pan}px) scale(${zoom})`, transformOrigin: '30% 30%'}}>
          <Img src={staticFile('cpb_materia.jpg')} style={{width: W, display: 'block'}} />
          {hl(345, 705, 510, 30)}
          {hl(625, 772, 626, 42)}
          {hl(1055, 1185, 626, 52)}
        </div>
      </div>
      <div style={{position: 'absolute', left: 72, top: 1660, ...I, fontWeight: 700, fontSize: 24, color: '#A9B8D6'}}>cpb.org.br · 12/11/2026</div>
    </AbsoluteFill>
  );
};

// ---------- a frase ----------
const FRASE = ['“ESTAVA', 'NERVOSO', 'NO', 'COMEÇO,', 'MAS', 'CONSEGUI', 'SEGUIR', 'O', 'QUE', 'O', 'DIEGO', 'ME', 'FALA', 'SEMPRE.”'];
const Frase: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Photo src="ent1.jpg" dur={dur} ox={76} oy={38} from={1.25} to={1.45} />
      <Shade strong />
      <Box top={960}>
        <Kicker t="YURI, AO CPB" bg="#fff" />
        <div style={{display: 'flex', flexWrap: 'wrap', columnGap: 20}}>
          {FRASE.map((w, i) => {
            const at = 6 + i * 4;
            const o = interpolate(f, [at, at + 4], [0, 1], clamp);
            const y = interpolate(f, [at, at + 6], [30, 0], {...clamp, easing: Easing.out(Easing.cubic)});
            const hot = w.startsWith('DIEGO');
            return <span key={i} style={{...A, fontSize: 98, color: hot ? YEL : '#fff', opacity: o, transform: `translateY(${y}px)`,
              display: 'inline-block', textShadow: '0 6px 30px rgba(0,0,0,.5)'}}>{w}</span>;
          })}
        </div>
        <div style={{...I, fontSize: 28, color: '#CDD2DA', marginTop: 18, opacity: interpolate(f, [70, 80], [0, 1], clamp)}}>
          Treinador: Diego Wittner · @diwittner
        </div>
      </Box>
    </AbsoluteFill>
  );
};

const Fim: React.FC<{dur: number}> = ({dur}) => (
  <AbsoluteFill>
    <Photo src="familia.jpg" dur={dur} ox={50} oy={30} from={1.05} to={1.15} pos="50% 30%" />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(4,18,10,.3) 0%, rgba(4,18,10,.15) 30%, rgba(4,18,10,.94) 56%, #04120A 100%)'}} />
    <Box top={980}>
      <Kicker t="OBRIGADO, TORCIDA" />
      <Lines lines={[{t: 'ISSO É SÓ', size: 160}, {t: 'O COMEÇO.', c: YEL, size: 160}]} />
      <div style={{...I, fontSize: 32, color: '#fff', marginTop: 26}}>@yuri_costa_t72 · 100M T72 · 14.49 · RECORDE MUNDIAL</div>
    </Box>
  </AbsoluteFill>
);

// ---------- timeline ----------
const S = {
  capa: [0, 60], perg: [60, 60],
  e1: [120, 90], e2: [210, 90], e3: [300, 90],
  ponte: [390, 54], corrida: [444, 186], rec: [630, 150],
  mat: [780, 165], frase: [945, 135], podio: [1080, 90], fim: [1170, 150],
} as const;
export const TEMP_TOTAL = 1320;

export const Temporada: React.FC = () => {
  useFont();
  const s = (k: keyof typeof S) => ({from: S[k][0], durationInFrames: S[k][1]});
  return (
    <AbsoluteFill style={{background: INK}}>
      <Loop durationInFrames={700}><Audio src={staticFile('pista.mp4')} startFrom={10} volume={0.28} /></Loop>
      <Grade>
        <Sequence {...s('capa')}><Capa dur={60} /></Sequence>
        <Sequence {...s('perg')}><Cut><Pergunta /></Cut></Sequence>
        <Sequence {...s('e1')}><Cut><Etapa dur={90} foto="etapa_meeting.jpg" n="01" quando="AGO" onde="MEETING SP"
          titulo={['OURO E', 'RECORDE BRASILEIRO']} marca="400M · 1:04.37" ox={45} oy={55} pos="40% 60%" /></Cut></Sequence>
        <Sequence {...s('e2')}><Cut><Etapa dur={90} foto="etapa_circuito.jpg" n="02" quando="AGO" onde="CIRCUITO INTERNACIONAL"
          titulo={['DOIS OUROS.', 'RECORDE DE NOVO.']} marca="400M · 1:02.83" ox={50} oy={45} /></Cut></Sequence>
        <Sequence {...s('e3')}><Cut><Etapa dur={90} foto="etapa_cali.jpg" n="03" quando="SET" onde="CALI, COLÔMBIA"
          titulo={['OURO E RECORDE', 'DAS AMÉRICAS']} marca="400M · 1:02.51" ox={50} oy={45} /></Cut></Sequence>
        <Sequence {...s('ponte')}><Cut><Ponte /></Cut></Sequence>
        <Sequence {...s('corrida')}><Cut>
          <Race fast={60} slow={126} fastFrom={150} slowFrom={300} caption={false} />
          <Box top={1180}><Kicker t="100M · FRAME RUNNING" /><Lines lines={[{t: 'OS 100 METROS'}, {t: 'MAIS RÁPIDOS', c: YEL}]} /></Box>
        </Cut></Sequence>
        <Sequence {...s('rec')}><Cut><Recorde /></Cut></Sequence>
        <Sequence {...s('mat')}><Cut><Materia dur={165} /></Cut></Sequence>
        <Sequence {...s('frase')}><Cut><Frase dur={135} /></Cut></Sequence>
        <Sequence {...s('podio')}><Cut>
          <Photo src="podio.jpg" dur={90} ox={50} oy={35} from={1.05} to={1.2} pos="50% 30%" /><Shade />
          <Box top={1180}><Kicker t="CAMPEONATO BRASILEIRO" /><Lines lines={[{t: 'NO LUGAR'}, {t: 'MAIS ALTO.', c: YEL}]} /></Box>
        </Cut></Sequence>
        <Sequence {...s('fim')}><Cut><Fim dur={150} /></Cut></Sequence>
      </Grade>
      <Progress total={TEMP_TOTAL} />
    </AbsoluteFill>
  );
};
