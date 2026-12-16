import React from 'react';
import {C, Label, SceneProps, ease, layout, lerp, prog} from './common';

const dec = (L: Record<string, string>, v: number, n = 1) => v.toFixed(n).replace('.', L.decimal ?? ',');
const jit = (i: number, f: number, a: number) => [Math.sin(f / 9 + i * 12.9898) * a, Math.cos(f / 11 + i * 78.233) * a] as const;

const Sun: React.FC<{cx: number; cy: number; r: number; f: number; rays?: boolean}> = ({cx, cy, r, f, rays = true}) => (
  <g>
    <defs><radialGradient id="sunG"><stop offset="0" stopColor="#ffe3a8"/><stop offset="55%" stopColor={C.amber}/><stop offset="100%" stopColor="#c8562a" stopOpacity="0.9"/></radialGradient>
      <radialGradient id="sunH"><stop offset="40%" stopColor={C.amber} stopOpacity="0.35"/><stop offset="100%" stopColor={C.amber} stopOpacity="0"/></radialGradient></defs>
    <circle cx={cx} cy={cy} r={r * (1.9 + 0.06 * Math.sin(f / 14))} fill="url(#sunH)"/>
    {rays && Array.from({length: 16}, (_, i) => { const a = (i / 16) * Math.PI * 2 + f / 120, r1 = r * 1.15, r2 = r * (1.4 + 0.12 * Math.sin(f / 9 + i)); return <line key={i} x1={cx + r1 * Math.cos(a)} y1={cy + r1 * Math.sin(a)} x2={cx + r2 * Math.cos(a)} y2={cy + r2 * Math.sin(a)} stroke={C.amber} strokeWidth={5} strokeLinecap="round" opacity={0.7}/>; })}
    <circle cx={cx} cy={cy} r={r} fill="url(#sunG)"/>
  </g>
);
const Proton: React.FC<{x: number; y: number; r: number; o?: number}> = ({x, y, r, o = 1}) => (
  <g opacity={o}><circle cx={x} cy={y} r={r} fill={C.cyan}/><text x={x} y={y + r * 0.42} fontSize={r * 1.3} textAnchor="middle" fill="#06202a" fontWeight={800} fontFamily="Inter, 'DejaVu Sans', sans-serif">+</text></g>
);

/** 0: hook: two protons rush together in the hot core and are thrown back (classical picture). */
export const SunHook: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const cyc = (f % (fps * 2)) / (fps * 2), r = 46 * s;
  const e = (x: number) => x * x * (3 - 2 * x);
  const d = (cyc < 0.5 ? lerp(430, 78, e(cyc / 0.5)) : lerp(78, 430, 1 - Math.pow(1 - (cyc - 0.5) / 0.5, 2))) * s * (portrait ? 0.72 : 1);
  const flash = cyc > 0.5 && cyc < 0.78 ? 1 - (cyc - 0.5) / 0.28 : 0;
  const titleO = prog(f, 3, 12) * (1 - prog(f, fps * 2.4, fps * 3));
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Sun cx={cx} cy={cy} r={(portrait ? 330 : 360) * s} f={f} rays={false}/>
      {Array.from({length: 46}, (_, i) => { const [jx, jy] = jit(i, f, 26 * s), ang = i * 2.399, rad = ((i * 37) % 100) / 100 * 330 * s; return <circle key={i} cx={cx + Math.cos(ang) * rad + jx} cy={cy + Math.sin(ang) * rad * 0.82 + jy} r={7 * s} fill={C.cyan} opacity={0.35}/>; })}
      <circle cx={cx} cy={cy} r={(30 + flash * 160) * s} fill="none" stroke={C.violet} strokeWidth={6} opacity={flash * 0.9}/>
      <Proton x={cx - d} y={cy} r={r}/><Proton x={cx + d} y={cy} r={r}/>
      <line x1={cx - d + r * 1.2} y1={cy} x2={cx - d + r * 1.2 + 60 * s * flash} y2={cy} stroke={C.violet} strokeWidth={8} opacity={flash}/>
      <line x1={cx + d - r * 1.2} y1={cy} x2={cx + d - r * 1.2 - 60 * s * flash} y2={cy} stroke={C.violet} strokeWidth={8} opacity={flash}/>
      <Label x={cx} y={portrait ? h * 0.16 : h * 0.12} size={(portrait ? 52 : 64) * s} opacity={titleO}>{L.hookTitle}</Label>
      <Label x={cx} y={portrait ? h * 0.2 : h * 0.175} size={(portrait ? 26 : 30) * s} color={C.cyan} opacity={titleO * prog(f, 18, 30)}>{L.hookSub}</Label>
      <Label x={cx} y={cy - 330 * s} size={32 * s} color={C.amber} opacity={prog(f, fps * 2.8, fps * 3.6)}>{L.coreTemp}</Label>
      <Label x={cx} y={cy + 150 * s} size={30 * s} color={C.violet} opacity={prog(f, fps * 3, fps * 3.8)}>{L.repel}</Label>
    </svg>
  );
};

/** 1: the Coulomb barrier vs thermal energy (not to scale). */
export const Barrier: React.FC<SceneProps> = ({f, w, h, fps, L}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const W = (portrait ? 900 : 1100) * s, x0 = cx - W / 2, yb = cy + 220 * s, H = 460 * s;
  const rMin = 0.28, rMax = 3.4, k = rMin * H;
  const X = (r: number) => x0 + ((r - rMin) / (rMax - rMin)) * W, Y = (r: number) => yb - Math.min(H, k / r);
  const pts = Array.from({length: 80}, (_, i) => { const r = rMin + ((rMax - rMin) * i) / 79; return `${i ? 'L' : 'M'}${X(r)} ${Y(r)}`; }).join(' ');
  const u = ((f / fps) % 3.2) / 3.2, run = u < 0.55 ? ease(u / 0.55) : 1 - ease((u - 0.55) / 0.45) * 1.0;
  const rb = lerp(3.2, 1.35, Math.min(1, Math.max(0, u < 0.55 ? ease(u / 0.55) : 1 - ease((u - 0.55) / 0.45))));
  const reveal = prog(f, 6, 40);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.13 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.barTitle}</Label>
      <line x1={x0 - 30 * s} y1={yb} x2={x0 + W + 30 * s} y2={yb} stroke="#68789c" strokeWidth={3}/>
      <path d={`${pts} L${X(rMin)} ${yb + 60 * s}`} fill="none" stroke={C.violet} strokeWidth={7} strokeDasharray={2000} strokeDashoffset={2000 * (1 - reveal)}/>
      <Label x={X(rMin) + 10 * s} y={yb + 100 * s} size={26 * s} color={C.amber} anchor="start" opacity={prog(f, 40, 56)}>{L.barWell}</Label>
      <line x1={X(0.45)} y1={yb - H - 10 * s} x2={X(0.45)} y2={yb} stroke={C.amber} strokeWidth={3} strokeDasharray="4 9" opacity={prog(f, 30, 50)}/>
      <Label x={X(0.45) + 22 * s} y={yb - H * 0.88} size={38 * s} color={C.amber} anchor="start" opacity={prog(f, 30, 50)}>{L.barTop}</Label>
      <line x1={x0 + W * 0.45} y1={yb - 7 * s} x2={x0 + W} y2={yb - 7 * s} stroke={C.cyan} strokeWidth={6} opacity={prog(f, fps * 2.2, fps * 2.9)}/>
      <Label x={x0 + W} y={yb + 56 * s} size={28 * s} color={C.cyan} anchor="end" opacity={prog(f, fps * 2.2, fps * 2.9)}>{L.barThermal}</Label>
      <Proton x={X(rb)} y={Y(rb) - 30 * s} r={26 * s} o={prog(f, 20, 36)}/>
      <Label x={cx} y={yb + 165 * s} size={26 * s} color={C.dim} opacity={prog(f, fps * 3.4, fps * 4.2)}>{L.barNote}</Label>
    </svg>
  );
};

/** 2: short history. */
export const History: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const items = [{y: L.h1y, t: L.h1, at: 0.03}, {y: L.h2y, t: L.h2, at: 0.2}, {y: L.h3y, t: L.h3, at: 0.42}];
  const pos = (i: number) => portrait ? [w * 0.13, cy - 380 * s + i * 400 * s] as const : [cx + (i - 1) * 640 * s, cy] as const;
  const dotT = ((f / fps) * 0.18) % 1;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.1 : h * 0.12} size={(portrait ? 44 : 54) * s} opacity={prog(f, 4, 18)}>{L.histTitle}</Label>
      {portrait ? <line x1={pos(0)[0]} y1={pos(0)[1]} x2={pos(0)[0]} y2={pos(2)[1]} stroke="#68789c" strokeWidth={4}/> : <line x1={pos(0)[0] - 220 * s} y1={cy} x2={pos(2)[0] + 220 * s} y2={cy} stroke="#68789c" strokeWidth={4}/>}
      {(() => { const a = pos(0), b = pos(2); const x = portrait ? pos(0)[0] : lerp(a[0] - 220 * s, b[0] + 220 * s, dotT), y = portrait ? lerp(a[1], b[1], dotT) : cy; return <circle cx={x} cy={y} r={11 * s} fill={C.cyan} opacity={0.9}/>; })()}
      {items.map((it, i) => { const [x, y] = pos(i), o = prog(f, durF * it.at, durF * it.at + 18), up = (1 - o) * 30 * s; return (
        <g key={i} opacity={o} transform={`translate(0 ${up})`}>
          <circle cx={x} cy={y} r={24 * s} fill={i === 2 ? C.amber : C.violet}/>
          <Label x={portrait ? x + 60 * s : x} y={portrait ? y - 10 * s : y - 60 * s} anchor={portrait ? 'start' : 'middle'} size={60 * s} color={i === 2 ? C.amber : C.violet}>{it.y}</Label>
          {it.t.split('|').map((ln, j) => <Label key={j} x={portrait ? x + 60 * s : x} y={y + (portrait ? 50 : 90) * s + j * 40 * s} anchor={portrait ? 'start' : 'middle'} size={(portrait ? 27 : 26) * s} weight={500}>{ln}</Label>)}
        </g>); })}
    </svg>
  );
};

/** 3: a wave meeting a barrier: it decays inside and a small amplitude remains outside. */
export const Tunnel: React.FC<SceneProps> = ({f, w, h, fps, L}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const W = (portrait ? 960 : 1500) * s, x0 = cx - W / 2, yc = cy + 20 * s, A = 120 * s;
  const bx0 = cx - 110 * s, bx1 = cx + 110 * s, kap = 2.2 / (220 * s);
  const amp = (x: number) => x < bx0 ? A : x < bx1 ? A * Math.exp(-kap * (x - bx0)) : A * Math.exp(-kap * (bx1 - bx0));
  const kw = (2 * Math.PI) / (95 * s), ph = f * 0.18;
  const go = prog(f, 8, 40);
  const path = Array.from({length: 241}, (_, i) => { const x = x0 + (W * i) / 240; return `${i ? 'L' : 'M'}${x} ${yc - amp(x) * Math.sin(kw * x - ph) * go}`; }).join(' ');
  const env = (sg: number) => Array.from({length: 121}, (_, i) => { const x = x0 + (W * i) / 120; return `${i ? 'L' : 'M'}${x} ${yc + sg * amp(x) * go}`; }).join(' ');
  const out = amp(bx1 + 1) / A;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.13 : h * 0.11} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.tunTitle}</Label>
      <rect x={bx0} y={yc - 230 * s} width={bx1 - bx0} height={460 * s} fill={C.violet} opacity={0.22} stroke={C.violet} strokeWidth={4}/>
      <Label x={cx} y={yc - 255 * s} size={30 * s} color={C.violet} opacity={prog(f, 20, 40)}>{L.tunBarrier}</Label>
      <path d={env(-1)} fill="none" stroke={C.dim} strokeWidth={2} strokeDasharray="6 8" opacity={0.7}/><path d={env(1)} fill="none" stroke={C.dim} strokeWidth={2} strokeDasharray="6 8" opacity={0.7}/>
      <path d={path} fill="none" stroke={C.cyan} strokeWidth={6} strokeLinecap="round"/>
      <Label x={x0 + W * 0.2} y={yc + 190 * s} size={30 * s} color={C.cyan} opacity={prog(f, 30, 50)}>{L.tunWave}</Label>
      <Label x={portrait ? x0 + W : x0 + W * 0.84} anchor={portrait ? 'end' : 'middle'} y={yc + 190 * s} size={(portrait ? 26 : 30) * s} color={C.amber} opacity={prog(f, fps * 2.6, fps * 3.4)}>{L.tunOut}</Label>
      {Array.from({length: 5}, (_, i) => { const t = ((f / fps) * 0.9 + i / 5) % 1; return <circle key={i} cx={bx1 + 60 * s + t * (W / 2 - 170 * s)} cy={yc + 30 * s * Math.sin(i * 3 + f / 30)} r={9 * s} fill={C.amber} opacity={Math.sin(t * Math.PI) * out * 5 * prog(f, fps * 2.6, fps * 3.4)}/>; })}
    </svg>
  );
};

/** 4: Gamow window: thermal tail x tunnelling probability = narrow peak near 6 keV. */
export const Gamow: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const W = (portrait ? 900 : 1240) * s, H = (portrait ? 480 : 520) * s, x0 = cx - W / 2, yb = cy + (portrait ? 330 : 250) * s;
  const kT = 1.35, EG = 493, Emax = 20, N = 160;
  const E = (i: number) => 0.25 + ((Emax - 0.25) * i) / (N - 1);
  const f1 = (e: number) => Math.exp(-e / kT), f2 = (e: number) => Math.exp(-Math.sqrt(EG / e));
  const g = (e: number) => f1(e) * f2(e);
  const m1 = f1(0.25), m2 = f2(Emax);
  let gm = 0; for (let i = 0; i < N; i++) gm = Math.max(gm, g(E(i)));
  const X = (e: number) => x0 + (e / Emax) * W;
  const draw = prog(f, 10, durF * 0.55);
  const lim = Math.floor(draw * (N - 1));
  const line = (fn: (e: number) => number, norm: number) => Array.from({length: lim + 1}, (_, i) => `${i ? 'L' : 'M'}${X(E(i))} ${yb - (fn(E(i)) / norm) * H}`).join(' ');
  const area = `${line(g, gm)} L${X(E(lim))} ${yb} L${X(E(0))} ${yb} Z`;
  const peakO = prog(f, durF * 0.5, durF * 0.5 + 24);
  const pk = 6.08;
  const pulse = 0.5 + 0.5 * Math.sin(f / 10);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.1} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.gamTitle}</Label>
      <line x1={x0} y1={yb} x2={x0 + W} y2={yb} stroke="#68789c" strokeWidth={3}/><line x1={x0} y1={yb} x2={x0} y2={yb - H - 20 * s} stroke="#68789c" strokeWidth={3}/>
      <Label x={x0 + W} y={yb + 82 * s} size={26 * s} color={C.dim} anchor="end">{L.gamAxis}</Label>
      {[0, 5, 10, 15, 20].map((v) => <g key={v}><line x1={X(v)} y1={yb} x2={X(v)} y2={yb + 10 * s} stroke="#68789c" strokeWidth={3}/><Label x={X(v)} y={yb + 40 * s} size={22 * s} color={C.dim} weight={500}>{String(v)}</Label></g>)}
      <path d={area} fill={C.amber} opacity={0.35}/>
      <path d={line(f1, m1)} fill="none" stroke={C.cyan} strokeWidth={6} strokeLinecap="round"/>
      <path d={line(f2, m2)} fill="none" stroke={C.violet} strokeWidth={6} strokeLinecap="round"/>
      <path d={line(g, gm)} fill="none" stroke={C.amber} strokeWidth={8} strokeLinecap="round"/>
      <line x1={X(kT)} y1={yb} x2={X(kT)} y2={yb - H * 0.55} stroke={C.cyan} strokeWidth={3} strokeDasharray="4 8" opacity={prog(f, 20, 40)}/>
      <Label x={X(kT) + 12 * s} y={yb - H * 0.58} size={26 * s} color={C.cyan} anchor="start" opacity={prog(f, 20, 40)}>{L.gamKT}</Label>
      <g opacity={peakO}>
        <line x1={X(pk)} y1={yb} x2={X(pk)} y2={yb - H - 6 * s} stroke={C.amber} strokeWidth={3} strokeDasharray="4 8"/>
        <circle cx={X(pk)} cy={yb - (g(pk) / gm) * H} r={(12 + 5 * pulse) * s} fill={C.amber}/>
        <Label x={X(pk) + 18 * s} y={yb - H - 14 * s} size={34 * s} color={C.amber} anchor="start">{L.gamPeak}</Label>
      </g>
      <Label x={portrait ? x0 + W : x0 + W * 0.6} y={yb - H * 0.72} size={(portrait ? 22 : 26) * s} color={C.cyan} anchor={portrait ? 'end' : 'start'} opacity={prog(f, 40, 60)}>{L.gamMB}</Label>
      <Label x={portrait ? x0 + W : x0 + W * 0.6} y={yb - H * 0.72 + 34 * s} size={(portrait ? 22 : 26) * s} color={C.violet} anchor={portrait ? 'end' : 'start'} opacity={prog(f, 50, 70)}>{L.gamTun}</Label>
      <Label x={cx} y={yb + 130 * s} size={24 * s} color={C.dim} weight={500} opacity={prog(f, durF * 0.6, durF * 0.6 + 20)}>{L.gamNote}</Label>
    </svg>
  );
};

/** 5: rarity: almost every collision bounces; the average proton waits ~9 billion years. */
export const Rare: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const cols = portrait ? 8 : 12, rows = portrait ? 6 : 5, cw = (portrait ? 118 : 100) * s, ch = (portrait ? 118 : 96) * s;
  const gx = cx - (cols * cw) / 2, gy = (portrait ? h * 0.2 : h * 0.2);
  const cells = [] as React.ReactNode[];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const i = r * cols + c, ph = ((f / fps) * 0.9 + (i * 0.173) % 1) % 1, d = (ph < 0.5 ? lerp(34, 6, ph / 0.5) : lerp(6, 34, (ph - 0.5) / 0.5)) * s;
    const x = gx + c * cw + cw / 2, y = gy + r * ch + ch / 2, fl = ph > 0.5 && ph < 0.62 ? 1 - (ph - 0.5) / 0.12 : 0;
    cells.push(<g key={i}><circle cx={x - d} cy={y} r={9 * s} fill={C.cyan}/><circle cx={x + d} cy={y} r={9 * s} fill={C.cyan}/><circle cx={x} cy={y} r={(8 + fl * 18) * s} fill="none" stroke={C.violet} strokeWidth={3} opacity={fl}/></g>);
  }
  const hits = Math.floor((f / fps) * 41000 * prog(f, 0, 30));
  const yrs = 9 * prog(f, durF * 0.3, durF * 0.8);
  const gridBottom = gy + rows * ch;
  const fmt = (n: number) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.1} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.rareTitle}</Label>
      {cells}
      <Label x={cx} y={gridBottom + 50 * s} size={32 * s} color={C.violet} opacity={prog(f, 20, 40)}>{`${L.rareHits}: ${fmt(hits)}   ·   ${L.rareFused}: 0`}</Label>
      <Label x={cx} y={gridBottom + 100 * s} size={30 * s} color={C.dim} weight={500} opacity={prog(f, durF * 0.15, durF * 0.15 + 20)}>{L.rareScatter}</Label>
      <Label x={cx} y={gridBottom + 165 * s} size={(portrait ? 76 : 88) * s} color={C.amber} opacity={prog(f, durF * 0.3, durF * 0.3 + 20)}>{`${dec(L, yrs, 1)} ${L.rareUnit}`}</Label>
      <Label x={cx} y={gridBottom + 212 * s} size={28 * s} color={C.cyan} weight={500} opacity={prog(f, durF * 0.3, durF * 0.3 + 20)}>{L.rareWait}</Label>
    </svg>
  );
};

/** 6: scale: the Sun's output each second. */
export const Scale: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const rows = [{v: 6.2, ex: '¹¹', t: L.sc1, at: 0.18}, {v: 4.26, ex: '⁹', t: L.sc2, at: 0.42}, {v: 3.8, ex: '²⁶', t: L.sc3, at: 0.66}];
  const sy = portrait ? cy - 160 * s : cy - 40 * s, sx = portrait ? cx : cx - 470 * s;
  const tx = portrait ? cx : cx + 330 * s, ty0 = portrait ? cy + 280 * s : cy - 190 * s;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.1} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.scTitle}</Label>
      <Sun cx={sx} cy={sy} r={(portrait ? 190 : 210) * s} f={f}/>
      {rows.map((r, i) => { const a = durF * r.at, o = prog(f, a, a + 18), v = r.v * prog(f, a, a + 50); return (
        <g key={i} opacity={o}>
          <Label x={tx} y={ty0 + i * (portrait ? 150 : 190) * s} size={(portrait ? 68 : 76) * s} color={i === 2 ? C.amber : C.ink}>{`${dec(L, v, i === 1 ? 2 : 1)} × 10${r.ex}`}</Label>
          <Label x={tx} y={ty0 + 46 * s + i * (portrait ? 150 : 190) * s} size={28 * s} color={C.cyan} weight={500}>{r.t}</Label>
        </g>); })}
    </svg>
  );
};

/** 7: closing: a proton passes the barrier again and again under the Sun. */
export const SunOutro: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const t = ((f / fps) * 0.45) % 1, W = (portrait ? 820 : 1100) * s, x0 = cx - W / 2, y = cy + 260 * s;
  const px = x0 + t * W, near = Math.abs(px - cx) < 60 * s;
  const o = t < 0.42 || t > 0.58 ? 1 : 0.25;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Sun cx={cx} cy={cy - 120 * s} r={(portrait ? 210 : 190) * s} f={f}/>
      <rect x={cx - 50 * s} y={y - 110 * s} width={100 * s} height={220 * s} fill={C.violet} opacity={0.25} stroke={C.violet} strokeWidth={4}/>
      <Proton x={px} y={y} r={22 * s} o={near ? 0.4 : o}/>
      <circle cx={x0 + W * ((t + 0.0) % 1)} cy={y} r={42 * s} fill="none" stroke={C.cyan} strokeWidth={2} opacity={0.35}/>
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.1} size={(portrait ? 46 : 60) * s} opacity={prog(f, 6, 22)}>{L.outroTitle}</Label>
    </svg>
  );
};
