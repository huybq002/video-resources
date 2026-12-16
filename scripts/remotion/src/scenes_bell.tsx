import React from 'react';
import {C, Label, SceneProps, layout, lerp, prog} from './common';

const dec = (L: Record<string, string>, v: number, n = 1) => v.toFixed(n).replace('.', L.decimal ?? ',');
const rnd = (i: number, k = 1) => { const x = Math.sin(i * 127.1 * k + 311.7) * 43758.5453; return x - Math.floor(x); };
const Particle: React.FC<{x: number; y: number; r: number; c: string; f: number; k?: number}> = ({x, y, r, c, f, k = 0}) => (
  <g><circle cx={x} cy={y} r={r * (2.1 + 0.18 * Math.sin(f / 8 + k))} fill={c} opacity={0.16}/><circle cx={x} cy={y} r={r} fill={c}/></g>
);
const Link: React.FC<{x1: number; x2: number; y: number; f: number; s: number; o?: number}> = ({x1, x2, y, f, s, o = 1}) => (
  <path d={Array.from({length: 60}, (_, i) => { const t = i / 59; return `${i ? 'L' : 'M'}${lerp(x1, x2, t)} ${y + Math.sin(t * 18 - f / 5) * 12 * s * Math.sin(Math.PI * t)}`; }).join(' ')} fill="none" stroke={C.violet} strokeWidth={4 * s} opacity={0.75 * o}/>
);
const bit = (i: number, f: number) => (rnd(i, 3) + Math.floor(f / 24) * 0.0 > 0.5 ? 1 : 0);

/** 0: hook: two distant particles, correlated, with no signal between them. */
export const BHook: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const dx = (portrait ? 330 : 560) * s, ax = cx - dx, bx = cx + dx, y = cy;
  const o = prog(f, 6, 24), pulse = ((f / fps) % 2.4) / 2.4, px = lerp(ax, cx, Math.min(1, pulse * 2.2));
  const crossO = prog(f, fps * 1.8, fps * 2.4);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.14 : h * 0.14} size={(portrait ? 56 : 72) * s} opacity={prog(f, 3, 14)}>{L.hookTitle}</Label>
      <Link x1={ax} x2={bx} y={y} f={f} s={s} o={o}/>
      <Particle x={ax} y={y} r={34 * s} c={C.cyan} f={f}/><Particle x={bx} y={y} r={34 * s} c={C.amber} f={f} k={2}/>
      <circle cx={px} cy={y} r={9 * s} fill={C.ink} opacity={pulse < 0.45 ? crossO : 0}/>
      <text x={cx} y={y + 14 * s} fontSize={52 * s} textAnchor="middle" fill="#d96a6a" fontWeight={800} opacity={crossO * (pulse >= 0.45 ? 1 : 0.0)}>✕</text>
      <Label x={cx} y={y - 80 * s} size={30 * s} color={C.dim} opacity={prog(f, 20, 40)}>{L.hookDist}</Label>
      <Label x={cx} y={y + 120 * s} size={32 * s} color="#d96a6a" opacity={crossO}>{L.hookNoSig}</Label>
      <Label x={ax} y={y + 90 * s} size={26 * s} color={C.cyan} opacity={o}>A</Label><Label x={bx} y={y + 90 * s} size={26 * s} color={C.amber} opacity={o}>B</Label>
    </svg>
  );
};

/** 1: an entangled pair: each side random, the two lists agree. */
export const Pair: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const n = portrait ? 8 : 14, rows = (c: string, y: number, shift: number) => Array.from({length: n}, (_, i) => {
    const t = prog(f, fps * 1.5 + i * 7, fps * 1.5 + i * 7 + 10), v = rnd(i + shift, 5) > 0.5 ? 1 : 0, x = cx - (n * 56 * s) / 2 + i * 56 * s;
    return <g key={i} opacity={t}><rect x={x} y={y} width={46 * s} height={56 * s} rx={10 * s} fill="none" stroke={c} strokeWidth={3 * s}/><text x={x + 23 * s} y={y + 40 * s} fontSize={32 * s} textAnchor="middle" fill={c} fontWeight={700}>{v}</text></g>;
  });
  const sy = portrait ? cy - 250 * s : cy - 190 * s, spread = prog(f, 20, fps * 1.4), dx = (portrait ? 330 : 520) * s * spread;
  const ya = portrait ? cy + 20 * s : cy + 30 * s, yb = ya + 110 * s;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.pairTitle}</Label>
      <circle cx={cx} cy={sy} r={26 * s} fill="none" stroke={C.violet} strokeWidth={5 * s}/>
      <Link x1={cx - dx} x2={cx + dx} y={sy} f={f} s={s} o={spread}/>
      <Particle x={cx - dx} y={sy} r={26 * s} c={C.cyan} f={f}/><Particle x={cx + dx} y={sy} r={26 * s} c={C.amber} f={f} k={2}/>
      <Label x={cx} y={ya - 28 * s} size={28 * s} color={C.dim} opacity={prog(f, fps * 1.5, fps * 2.2)}>{L.pairA}</Label>
      {rows(C.cyan, ya, 0)}
      {rows(C.amber, yb, 0)}
      <Label x={cx} y={yb + 120 * s} size={32 * s} color={C.violet} opacity={prog(f, durF * 0.55, durF * 0.55 + 20)}>{L.pairSame}</Label>
      <Label x={cx} y={yb + 170 * s} size={26 * s} color={C.dim} weight={500} opacity={prog(f, durF * 0.55, durF * 0.55 + 20)}>{L.pairRand}</Label>
    </svg>
  );
};

/** 2: hidden variables: two gloves in two boxes. */
export const Gloves: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const dx = (portrait ? 230 : 420) * s, open = prog(f, durF * 0.45, durF * 0.6), y = cy;
  const Box: React.FC<{x: number; left: boolean; c: string}> = ({x, left, c}) => (
    <g>
      <rect x={x - 130 * s} y={y - 80 * s} width={260 * s} height={190 * s} rx={16 * s} fill="#161d33" stroke={c} strokeWidth={5 * s}/>
      <g opacity={open}><path d={`M${x - 60 * s} ${y + 60 * s} v-90 q0 -30 ${30 * s} -30 q${30 * s} 0 ${30 * s} 30 v${90 * s} z`} transform={left ? '' : `translate(${x * 2} 0) scale(-1 1)`} fill={C.ink} opacity={0.9}/></g>
      <Label x={x} y={y + 30 * s} size={90 * s} color={c} opacity={1 - open}>?</Label>
      <Label x={x} y={y + 190 * s} size={28 * s} color={c}>{left ? L.glA : L.glB}</Label>
    </g>
  );
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.1 : h * 0.12} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.glTitle}</Label>
      <Box x={cx - dx} left c={C.cyan}/><Box x={cx + dx} left={false} c={C.amber}/>
      <Label x={cx} y={y - 150 * s} size={30 * s} color={C.violet} opacity={prog(f, 20, 40)}>{L.glPre}</Label>
      <Label x={cx} y={y + 300 * s} size={30 * s} color={C.dim} opacity={prog(f, durF * 0.65, durF * 0.65 + 20)}>{L.glRule}</Label>
    </svg>
  );
};

/** 3: Bell 1964: two incompatible predictions about the same number. */
export const BellIdea: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const yr = prog(f, 6, 26), col = (x: number, y: number, t: string, c: string, at: number) => (
    <g opacity={prog(f, at, at + 20)}><rect x={x - (portrait ? 400 : 330) * s} y={y - 90 * s} width={(portrait ? 800 : 660) * s} height={200 * s} rx={22 * s} fill="none" stroke={c} strokeWidth={4 * s}/>
      {t.split('|').map((ln, j) => <Label key={j} x={x} y={y - 10 * s + j * 54 * s} size={(portrait ? 32 : 36) * s} color={c}>{ln}</Label>)}</g>
  );
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.16 : h * 0.2} size={(portrait ? 130 : 170) * s} color={C.violet} opacity={yr}>1964</Label>
      <Label x={cx} y={portrait ? h * 0.2 + 30 * s : h * 0.2 + 70 * s} size={34 * s} color={C.ink} opacity={prog(f, 24, 40)}>{L.bellWho}</Label>
      {col(portrait ? cx : cx - 360 * s, portrait ? cy + 20 * s : cy + 90 * s, L.bellLocal, C.cyan, fps * 1.5)}
      {col(portrait ? cx : cx + 360 * s, portrait ? cy + 290 * s : cy + 90 * s, L.bellQM, C.amber, fps * 3.3)}
      <Label x={cx} y={portrait ? cy + 520 * s : cy + 290 * s} size={34 * s} color={C.ink} weight={700} opacity={prog(f, durF * 0.7, durF * 0.7 + 20)}>{L.bellTest}</Label>
    </svg>
  );
};

/** 4: CHSH number line 0..3 with the local bound 2 and the quantum bound 2*sqrt(2). */
export const Chsh: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const W = (portrait ? 900 : 1500) * s, x0 = cx - W / 2, y = cy + 20 * s, X = (v: number) => x0 + (v / 3) * W;
  const u = prog(f, fps * 1.0, fps * 2.2), qb = 2 * Math.SQRT2;
  const sweep = prog(f, durF * 0.55, durF * 0.8) * 3;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.14} size={(portrait ? 46 : 60) * s} opacity={prog(f, 4, 18)}>{L.chTitle}</Label>
      <rect x={X(0)} y={y - 40 * s} width={(X(2) - X(0)) * u} height={80 * s} fill={C.cyan} opacity={0.3}/>
      <rect x={X(2)} y={y - 40 * s} width={(X(qb) - X(2)) * prog(f, fps * 2.2, fps * 3.4)} height={80 * s} fill={C.amber} opacity={0.35}/>
      <line x1={X(0)} y1={y} x2={X(3)} y2={y} stroke="#68789c" strokeWidth={4 * s}/>
      {[0, 1, 2, 3].map((v) => <g key={v}><line x1={X(v)} y1={y} x2={X(v)} y2={y + 18 * s} stroke="#68789c" strokeWidth={4 * s}/><Label x={X(v)} y={y + 56 * s} size={26 * s} color={C.dim} weight={500}>{String(v)}</Label></g>)}
      <line x1={X(2)} y1={y - 120 * s} x2={X(2)} y2={y + 40 * s} stroke={C.cyan} strokeWidth={6 * s} opacity={u}/>
      <Label x={X(2)} y={y - 140 * s} size={(portrait ? 40 : 46) * s} color={C.cyan} opacity={u}>{`S ≤ 2`}</Label>
      <Label x={X(2)} y={y - 100 * s} size={24 * s} color={C.cyan} weight={500} opacity={u}>{L.chLocal}</Label>
      <line x1={X(qb)} y1={y - 120 * s} x2={X(qb)} y2={y + 40 * s} stroke={C.amber} strokeWidth={6 * s} opacity={prog(f, fps * 3, fps * 3.6)}/>
      <Label x={X(qb)} y={y + 130 * s} size={(portrait ? 36 : 44) * s} color={C.amber} opacity={prog(f, fps * 3, fps * 3.6)}>{`2√2 ≈ ${dec(L, qb, 2)}`}</Label>
      <Label x={X(qb)} y={y + 170 * s} size={24 * s} color={C.amber} weight={500} opacity={prog(f, fps * 3, fps * 3.6)}>{L.chQuantum}</Label>
      <circle cx={X(Math.min(sweep, 3))} cy={y} r={14 * s} fill={C.ink} opacity={prog(f, durF * 0.55, durF * 0.6)}/>
    </svg>
  );
};

/** 5: timeline: 1972, 1982, 2022, and the loopholes before 2015. */
export const BHistory: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const items = [{y: L.t1y, t: L.t1, at: 0.04}, {y: L.t2y, t: L.t2, at: 0.2}, {y: L.t3y, t: L.t3, at: 0.4}, {y: L.t4y, t: L.t4, at: 0.66}];
  const pos = (i: number) => portrait ? [w * 0.13, cy - 540 * s + i * 340 * s] as const : [cx + (i - 1.5) * 470 * s, cy] as const;
  const dotT = ((f / fps) * 0.15) % 1;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.08 : h * 0.12} size={(portrait ? 44 : 54) * s} opacity={prog(f, 4, 18)}>{L.hsTitle}</Label>
      {portrait ? <line x1={pos(0)[0]} y1={pos(0)[1]} x2={pos(0)[0]} y2={pos(3)[1]} stroke="#68789c" strokeWidth={4}/> : <line x1={pos(0)[0] - 200 * s} y1={cy} x2={pos(3)[0] + 200 * s} y2={cy} stroke="#68789c" strokeWidth={4}/>}
      {(() => { const a = pos(0), b = pos(3); const x = portrait ? a[0] : lerp(a[0] - 200 * s, b[0] + 200 * s, dotT), yy = portrait ? lerp(a[1], b[1], dotT) : cy; return <circle cx={x} cy={yy} r={11 * s} fill={C.cyan} opacity={0.9}/>; })()}
      {items.map((it, i) => { const [x, yy] = pos(i), o = prog(f, durF * it.at, durF * it.at + 18), up = (1 - o) * 30 * s; return (
        <g key={i} opacity={o} transform={`translate(0 ${up})`}>
          <circle cx={x} cy={yy} r={22 * s} fill={i === 3 ? '#d96a6a' : i === 2 ? C.amber : C.violet}/>
          <Label x={portrait ? x + 56 * s : x} y={portrait ? yy - 8 * s : yy - 56 * s} anchor={portrait ? 'start' : 'middle'} size={(portrait ? 54 : 52) * s} color={i === 3 ? '#d96a6a' : i === 2 ? C.amber : C.violet}>{it.y}</Label>
          {it.t.split('|').map((ln, j) => <Label key={j} x={portrait ? x + 56 * s : x} y={yy + (portrait ? 46 : 84) * s + j * 38 * s} anchor={portrait ? 'start' : 'middle'} size={(portrait ? 27 : 25) * s} weight={500}>{ln}</Label>)}
        </g>); })}
    </svg>
  );
};

/** 6: Delft 2015: 1.3 km, 245 trials counting up, S = 2.42 +- 0.20 against the bound 2. */
export const Delft: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const dx = (portrait ? 300 : 520) * s, y = cy - (portrait ? 300 : 190) * s, trials = Math.round(245 * prog(f, fps * 2, durF * 0.6));
  const W = (portrait ? 860 : 1300) * s, x0 = cx - W / 2, ny = cy + (portrait ? 230 : 190) * s, X = (v: number) => x0 + ((v - 1.5) / 1.5) * W, show = prog(f, durF * 0.6, durF * 0.8);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.08 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.dlTitle}</Label>
      <Link x1={cx - dx} x2={cx + dx} y={y} f={f} s={s} o={prog(f, 12, 30)}/>
      <Particle x={cx - dx} y={y} r={26 * s} c={C.cyan} f={f}/><Particle x={cx + dx} y={y} r={26 * s} c={C.amber} f={f} k={2}/>
      <Label x={cx} y={y - 50 * s} size={30 * s} color={C.dim} opacity={prog(f, 20, 40)}>{L.dlDist}</Label>
      <Label x={cx} y={y + 120 * s} size={(portrait ? 64 : 76) * s} color={C.ink} opacity={prog(f, fps * 1.8, fps * 2.4)}>{`${trials} ${L.dlTrials}`}</Label>
      <line x1={X(1.5)} y1={ny} x2={X(3)} y2={ny} stroke="#68789c" strokeWidth={4 * s} opacity={show}/>
      {[2, 2.5, 3].map((v) => <Label key={v} x={X(v)} y={ny + 50 * s} size={24 * s} color={C.dim} weight={500} opacity={show}>{dec(L, v, 1)}</Label>)}
      <line x1={X(2)} y1={ny - 70 * s} x2={X(2)} y2={ny + 14 * s} stroke={C.cyan} strokeWidth={6 * s} opacity={show}/>
      <Label x={X(2)} y={ny - 90 * s} size={28 * s} color={C.cyan} opacity={show}>{L.dlBound}</Label>
      <line x1={X(2.22)} y1={ny - 24 * s} x2={X(2.62)} y2={ny - 24 * s} stroke={C.amber} strokeWidth={8 * s} opacity={show}/>
      <circle cx={X(2.42)} cy={ny - 24 * s} r={14 * s} fill={C.amber} opacity={show}/>
      <Label x={X(2.42)} y={ny + 110 * s} size={(portrait ? 44 : 52) * s} color={C.amber} opacity={show}>{`S = ${dec(L, 2.42, 2)} ± ${dec(L, 0.2, 2)}`}</Label>
      <Label x={cx} y={ny + 170 * s} size={28 * s} color={C.dim} weight={500} opacity={prog(f, durF * 0.82, durF * 0.82 + 20)}>{L.dlP}</Label>
    </svg>
  );
};

/** 7: outro: still entangled, but no message passes. */
export const BOutro: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const dx = (portrait ? 300 : 480) * s;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Link x1={cx - dx} x2={cx + dx} y={cy - 60 * s} f={f} s={s}/>
      <Particle x={cx - dx} y={cy - 60 * s} r={30 * s} c={C.cyan} f={f}/><Particle x={cx + dx} y={cy - 60 * s} r={30 * s} c={C.amber} f={f} k={2}/>
      <Label x={cx} y={portrait ? h * 0.22 : h * 0.24} size={(portrait ? 54 : 70) * s} opacity={prog(f, 6, 22)}>{L.ouTitle}</Label>
      <Label x={cx} y={cy + 110 * s} size={34 * s} color="#d96a6a" opacity={prog(f, fps * 1.4, fps * 2.0)}>{L.ouNo}</Label>
      <Label x={cx} y={cy + 170 * s} size={30 * s} color={C.cyan} opacity={prog(f, fps * 3, fps * 3.8)}>{L.ouApp}</Label>
    </svg>
  );
};
