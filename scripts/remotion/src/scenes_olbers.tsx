import React from 'react';
import {C, Label, SceneProps, ease, layout, lerp, prog} from './common';

const dec = (L: Record<string, string>, v: number, n = 1) => v.toFixed(n).replace('.', L.decimal ?? ',');
const rnd = (i: number, k = 1) => { const x = Math.sin(i * 127.1 * k + 311.7) * 43758.5453; return x - Math.floor(x); };
const Obs: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => (
  <g><circle cx={x} cy={y - 26 * s} r={13 * s} fill={C.ink}/><path d={`M${x - 20 * s} ${y + 14 * s} Q${x} ${y - 24 * s} ${x + 20 * s} ${y + 14 * s} Z`} fill={C.ink}/></g>
);
const Star: React.FC<{x: number; y: number; r: number; o?: number; color?: string}> = ({x, y, r, o = 1, color = '#ffe9b8'}) => (
  <g opacity={o}><circle cx={x} cy={y} r={r * 2.6} fill={color} opacity={0.18}/><circle cx={x} cy={y} r={r} fill={color}/></g>
);

/** 0: hook: a dark sky fills with stars; if the universe were endless the whole sky would blaze. */
export const OHook: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, portrait} = layout(w, h);
  const n = Math.floor(lerp(40, 520, prog(f, fps * 1.5, durF * 0.8)));
  const glow = prog(f, durF * 0.42, durF * 0.86);
  const titleO = prog(f, 3, 14);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <rect x={0} y={0} width={w} height={h} fill="#ffcf8a" opacity={glow * (portrait ? 0.5 : 0.6)}/>
      {Array.from({length: n}, (_, i) => <Star key={i} x={rnd(i, 1) * w} y={rnd(i, 2) * h * 0.86} r={(1.6 + rnd(i, 3) * 3.2) * s} o={(0.55 + 0.45 * Math.sin(f / 11 + i)) * (1 - glow * 0.5)} color={glow > 0.5 ? '#fff6dd' : '#ffe9b8'}/>)}
      <Label x={cx} y={portrait ? h * 0.2 : h * 0.22} size={(portrait ? 58 : 76) * s} color={C.ink} opacity={titleO}>{L.hookTitle}</Label>
      {(portrait ? L.hookGlow.split(': ') : [L.hookGlow]).map((ln, j) => <Label key={j} x={cx} y={(portrait ? h * 0.64 + j * 60 * s : h * 0.62)} size={(portrait ? 40 : 44) * s} color={C.ink} weight={800} opacity={glow}>{ln}</Label>)}
    </svg>
  );
};

/** 1: line of sight: every ray ends on a star surface, the sky fills. */
export const LineSight: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const ox = cx, oy = cy + (portrait ? 330 : 270) * s, R = (portrait ? 440 : 520) * s;
  const N = Math.floor(lerp(4, 70, prog(f, fps * 1.2, durF * 0.8)));
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.1 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.losTitle}</Label>
      {Array.from({length: N}, (_, i) => {
        const a = -Math.PI * (0.06 + 0.88 * ((i * 0.618) % 1)), len = R * (0.55 + 0.45 * rnd(i, 5)) * prog(f, fps * 0.2 + i * 1.2, fps * 0.2 + i * 1.2 + 24);
        const x = ox + Math.cos(a) * len, y = oy + Math.sin(a) * len, star = len > R * 0.5;
        return <g key={i}><line x1={ox} y1={oy - 30 * s} x2={x} y2={y} stroke={C.cyan} strokeWidth={2.2 * s} opacity={0.5}/>{star && <circle cx={x} cy={y} r={(10 + 12 * rnd(i, 7)) * s} fill={C.amber}/>}</g>;
      })}
      <Obs x={ox} y={oy} s={s}/>
      <Label x={cx} y={oy + 80 * s} size={30 * s} color={C.cyan} opacity={prog(f, 30, 48)}>{L.losObs}</Label>
      <Label x={cx} y={portrait ? h * 0.76 : h * 0.92} size={(portrait ? 30 : 34) * s} color={C.amber} opacity={prog(f, durF * 0.55, durF * 0.55 + 24)}>{L.losNote}</Label>
    </svg>
  );
};

/** 2: shells: x4 stars, /4 brightness each: equal light per shell, summed to infinity. */
export const Shells: React.FC<{} & SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const ox = portrait ? cx : cx - 360 * s, oy = portrait ? cy - 60 * s : cy + 80 * s, R1 = (portrait ? 150 : 140) * s, R2 = R1 * 2;
  const k1 = prog(f, 20, 45), k2 = prog(f, fps * 2.0, fps * 3.0), nb = Math.floor(lerp(2, 9, prog(f, durF * 0.55, durF * 0.9)));
  const bx = portrait ? cx - 220 * s : cx + 340 * s, by = portrait ? cy + 470 * s : cy + 250 * s, bw = 56 * s, bh = (portrait ? 40 : 66) * s;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.shTitle}</Label>
      <circle cx={ox} cy={oy} r={R1} fill="none" stroke={C.violet} strokeWidth={3 * s} opacity={k1}/>
      <circle cx={ox} cy={oy} r={R2} fill="none" stroke={C.violet} strokeWidth={3 * s} strokeDasharray={`${10 * s} ${12 * s}`} opacity={k2}/>
      <circle cx={ox} cy={oy} r={9 * s} fill={C.ink}/>
      {Array.from({length: 4}, (_, i) => { const a = i * 1.57 + 0.5; return <Star key={i} x={ox + Math.cos(a) * R1} y={oy + Math.sin(a) * R1} r={11 * s} o={k1}/>; })}
      {Array.from({length: 16}, (_, i) => { const a = i * 0.3927 + 0.2; return <Star key={i} x={ox + Math.cos(a) * R2} y={oy + Math.sin(a) * R2} r={5.5 * s} o={k2 * 0.8}/>; })}
      <Label x={ox} y={oy - R1 - 24 * s} size={28 * s} color={C.amber} opacity={k1}>{L.shOne}</Label>
      <Label x={ox} y={oy - R2 - 24 * s} size={28 * s} color={C.cyan} opacity={k2}>{L.shTwo}</Label>
      {Array.from({length: nb}, (_, i) => (
        <rect key={i} x={bx} y={by - (i + 1) * bh} width={bw} height={bh - 6 * s} rx={6 * s} fill={i % 2 ? C.amber : C.cyan} opacity={prog(f, durF * 0.5 + i * 7, durF * 0.5 + i * 7 + 10)}/>
      ))}
      <Label x={bx + bw / 2} y={by + 44 * s} size={26 * s} color={C.dim} opacity={prog(f, durF * 0.5, durF * 0.5 + 20)}>{L.shBars}</Label>
      <Label x={bx + bw / 2} y={by - (nb + 1) * bh - 10 * s} size={44 * s} color={C.amber} opacity={prog(f, durF * 0.8, durF * 0.8 + 18)}>∞</Label>
    </svg>
  );
};

/** 3: timeline of the question (1610, 18th century, 1823, 1848). */
export const OHistory: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const items = [{y: L.o1y, t: L.o1, at: 0.04}, {y: L.o2y, t: L.o2, at: 0.2}, {y: L.o3y, t: L.o3, at: 0.4}, {y: L.o4y, t: L.o4, at: 0.64}];
  const pos = (i: number) => portrait ? [w * 0.13, cy - 540 * s + i * 340 * s] as const : [cx + (i - 1.5) * 470 * s, cy] as const;
  const dotT = ((f / fps) * 0.15) % 1;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.08 : h * 0.12} size={(portrait ? 44 : 54) * s} opacity={prog(f, 4, 18)}>{L.histTitle}</Label>
      {portrait ? <line x1={pos(0)[0]} y1={pos(0)[1]} x2={pos(0)[0]} y2={pos(3)[1]} stroke="#68789c" strokeWidth={4}/> : <line x1={pos(0)[0] - 200 * s} y1={cy} x2={pos(3)[0] + 200 * s} y2={cy} stroke="#68789c" strokeWidth={4}/>}
      {(() => { const a = pos(0), b = pos(3); const x = portrait ? a[0] : lerp(a[0] - 200 * s, b[0] + 200 * s, dotT), y = portrait ? lerp(a[1], b[1], dotT) : cy; return <circle cx={x} cy={y} r={11 * s} fill={C.cyan} opacity={0.9}/>; })()}
      {items.map((it, i) => { const [x, y] = pos(i), o = prog(f, durF * it.at, durF * it.at + 18), up = (1 - o) * 30 * s; return (
        <g key={i} opacity={o} transform={`translate(0 ${up})`}>
          <circle cx={x} cy={y} r={22 * s} fill={i === 2 ? C.amber : C.violet}/>
          <Label x={portrait ? x + 56 * s : x} y={portrait ? y - 8 * s : y - 56 * s} anchor={portrait ? 'start' : 'middle'} size={(portrait ? 54 : 52) * s} color={i === 2 ? C.amber : C.violet}>{it.y}</Label>
          {it.t.split('|').map((ln, j) => <Label key={j} x={portrait ? x + 56 * s : x} y={y + (portrait ? 46 : 84) * s + j * 38 * s} anchor={portrait ? 'start' : 'middle'} size={(portrait ? 27 : 25) * s} weight={500}>{ln}</Label>)}
        </g>); })}
    </svg>
  );
};

/** 4: finite age: the light horizon grows; only stars inside it are visible. */
export const FiniteAge: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const Rm = (portrait ? 430 : 300) * s, r = Rm * prog(f, fps * 1.5, durF * 0.78), oy = cy + (portrait ? 20 : -10) * s;
  const yrs = 13.8 * prog(f, fps * 1.5, durF * 0.78);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.1 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.faTitle}</Label>
      <circle cx={cx} cy={oy} r={Math.max(r, 1)} fill={C.cyan} opacity={0.09}/>
      <circle cx={cx} cy={oy} r={Math.max(r, 1)} fill="none" stroke={C.cyan} strokeWidth={4 * s} opacity={0.85}/>
      {Array.from({length: 90}, (_, i) => { const a = rnd(i, 11) * Math.PI * 2, d = Math.sqrt(rnd(i, 12)) * Rm * 1.25, x = cx + Math.cos(a) * d, y = oy + Math.sin(a) * d * 0.94, inside = d < r; return <Star key={i} x={x} y={y} r={(2.5 + rnd(i, 13) * 3.5) * s} o={inside ? 1 : 0.18} color={inside ? '#ffe9b8' : '#6a7490'}/>; })}
      <circle cx={cx} cy={oy} r={8 * s} fill={C.ink}/>
      <Label x={portrait ? cx : cx + Rm * 1.55} anchor={portrait ? 'middle' : 'start'} y={portrait ? oy + Rm * 1.32 + 20 * s : oy} size={(portrait ? 46 : 60) * s} color={C.cyan} opacity={prog(f, 20, 40)}>{`${dec(L, yrs, 1)} ${L.faUnit}`}</Label>
      <Label x={portrait ? cx : cx + Rm * 1.55} anchor={portrait ? 'middle' : 'start'} y={portrait ? oy + Rm * 1.32 + 70 * s : oy + 50 * s} size={26 * s} color={C.dim} weight={500} opacity={prog(f, fps * 3, fps * 3.8)}>{L.faNote}</Label>
      <Label x={cx} y={portrait ? oy - Rm * 1.28 - 8 * s : oy + Rm * 1.28 + 18 * s} size={28 * s} color={C.dim} opacity={prog(f, durF * 0.8, durF * 0.8 + 20)}>{L.faBeyond}</Label>
    </svg>
  );
};

/** 5: redshift: a wave stretches from visible to microwave while the temperature falls 3000 K -> 2.73 K. */
export const Redshift: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const u = prog(f, fps * 1.5, durF * 0.78), W = (portrait ? 940 : 1500) * s, x0 = cx - W / 2, yc = cy + (portrait ? -20 : 0) * s, A = 90 * s;
  const lam = lerp(34 * s, 360 * s, u * u), temp = Math.exp(lerp(Math.log(3000), Math.log(2.73), u));
  const col = u < 0.35 ? '#ffd9a0' : u < 0.7 ? '#e8693a' : '#7a2a2a', op = u > 0.85 ? lerp(1, 0.25, (u - 0.85) / 0.15) : 1;
  const pts = Array.from({length: 240}, (_, i) => { const x = (i / 239) * W; return `${i ? 'L' : 'M'}${x0 + x} ${yc + Math.sin((x / lam) * 2 * Math.PI - f / 6) * A}`; }).join(' ');
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.1 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.rsTitle}</Label>
      <path d={pts} fill="none" stroke={col} strokeWidth={8 * s} strokeLinecap="round" opacity={op}/>
      <Label x={x0} y={yc - 190 * s} size={30 * s} color={C.amber} anchor="start" opacity={prog(f, 20, 40)}>{L.rsThen}</Label>
      <Label x={x0 + W} y={yc - 190 * s} size={30 * s} color="#d96a6a" anchor="end" opacity={prog(f, durF * 0.6, durF * 0.6 + 20)}>{L.rsNow}</Label>
      <Label x={cx} y={yc + 240 * s} size={(portrait ? 76 : 96) * s} color={col === '#7a2a2a' ? '#d96a6a' : col}>{`${temp >= 100 ? Math.round(temp).toLocaleString('en-US').replace(',', L.thousand ?? ',') : dec(L, temp, 2)} K`}</Label>
      <Label x={cx} y={yc + 300 * s} size={28 * s} color={C.dim} weight={500} opacity={prog(f, 24, 44)}>{L.rsLabel}</Label>
      <Label x={cx} y={yc + 350 * s} size={28 * s} color={C.cyan} opacity={u > 0.9 ? prog(f, durF * 0.8, durF * 0.8 + 18) : 0}>{L.rsInvis}</Label>
    </svg>
  );
};

/** 6: the two ingredients, and what a static universe would do (temperature rising to a star's). */
export const Combine: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const bw = (portrait ? 720 : 1100) * s, bx = cx - bw / 2, by = cy + (portrait ? 330 : 220) * s, bh = 34 * s, fillU = prog(f, durF * 0.45, durF * 0.9);
  const card = (x: number, y: number, t: string, c: string, at: number) => (
    <g opacity={prog(f, at, at + 18)}><rect x={x - 250 * s} y={y - 60 * s} width={500 * s} height={120 * s} rx={22 * s} fill="none" stroke={c} strokeWidth={4 * s}/><Label x={x} y={y + 12 * s} size={36 * s} color={c}>{t}</Label></g>
  );
  const y1 = portrait ? cy - 380 * s : cy - 190 * s;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.cbTitle}</Label>
      {card(portrait ? cx : cx - 300 * s, y1, L.cbAge, C.cyan, 16)}
      <Label x={cx} y={portrait ? y1 + 150 * s : y1 + 16 * s} size={50 * s} color={C.ink} opacity={prog(f, 30, 44)}>+</Label>
      {card(portrait ? cx : cx + 300 * s, portrait ? y1 + 260 * s : y1, L.cbRed, C.amber, 30)}
      <Label x={cx} y={by - 90 * s} size={30 * s} color={C.dim} opacity={prog(f, durF * 0.4, durF * 0.4 + 20)}>{L.cbStatic}</Label>
      <rect x={bx} y={by - bh / 2} width={bw} height={bh} rx={bh / 2} fill="#1c2540" opacity={prog(f, durF * 0.4, durF * 0.4 + 20)}/>
      <rect x={bx} y={by - bh / 2} width={bw * fillU} height={bh} rx={bh / 2} fill={C.amber} opacity={prog(f, durF * 0.4, durF * 0.4 + 20)}/>
      <Label x={bx + bw} y={by + 60 * s} anchor="end" size={26 * s} color={C.amber} opacity={prog(f, durF * 0.8, durF * 0.8 + 20)}>{L.cbStar}</Label>
      <Label x={bx} y={by + 60 * s} anchor="start" size={26 * s} color={C.dim} opacity={prog(f, durF * 0.4, durF * 0.4 + 20)}>{L.cbCold}</Label>
      <Label x={cx} y={by + 110 * s} size={36 * s} color={C.amber} opacity={prog(f, durF * 0.8, durF * 0.8 + 20)}>{L.cbYears}</Label>
    </svg>
  );
};

/** 7: outro: a calm night sky with a faint, invisible microwave glow emerging. */
export const OOutro: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const glow = prog(f, fps * 2.2, durF * 0.9);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      {Array.from({length: 26}, (_, i) => <ellipse key={i} cx={rnd(i, 21) * w} cy={rnd(i, 22) * h * 0.8} rx={(120 + rnd(i, 23) * 220) * s} ry={(90 + rnd(i, 24) * 160) * s} fill="#b04a3a" opacity={glow * 0.07 * (0.4 + rnd(i, 25))}/>)}
      {Array.from({length: 120}, (_, i) => <Star key={i} x={rnd(i, 31) * w} y={rnd(i, 32) * h * 0.86} r={(1.4 + rnd(i, 33) * 3) * s} o={0.5 + 0.5 * Math.sin(f / 13 + i)}/>)}
      <Label x={cx} y={portrait ? h * 0.3 : h * 0.34} size={(portrait ? 54 : 70) * s} opacity={prog(f, 6, 22)}>{L.outroTitle}</Label>
      <Label x={cx} y={portrait ? h * 0.3 + 70 * s : h * 0.34 + 80 * s} size={(portrait ? 28 : 34) * s} color={C.cyan} opacity={prog(f, fps * 1.8, fps * 2.6)}>{L.outroSub}</Label>
      <Label x={cx} y={portrait ? h * 0.72 : h * 0.7} size={26 * s} color="#d98a7a" weight={500} opacity={glow}>{L.outroCmb}</Label>
    </svg>
  );
};
