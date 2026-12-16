import React from 'react';
import {C, Label, SceneProps, layout, lerp, prog} from './common';

const dec = (L: Record<string, string>, v: number, n = 1) => v.toFixed(n).replace('.', L.decimal ?? ',');
const rnd = (i: number, k = 1) => { const x = Math.sin(i * 127.1 * k + 311.7) * 43758.5453; return x - Math.floor(x); };
const Gal: React.FC<{x: number; y: number; r: number; o?: number; c?: string}> = ({x, y, r, o = 1, c = '#ffe9b8'}) => (
  <g opacity={o}><ellipse cx={x} cy={y} rx={r * 2.4} ry={r * 1.1} fill={c} opacity={0.18} transform={`rotate(${(x * 7) % 90} ${x} ${y})`}/><circle cx={x} cy={y} r={r} fill={c}/></g>
);
/** scale-factor curve a(t) from a function; returns SVG path */
const curve = (x0: number, y0: number, W: number, H: number, fn: (u: number) => number, upto = 1) =>
  Array.from({length: 80}, (_, i) => { const u = (i / 79) * upto; return `${i ? 'L' : 'M'}${x0 + u * W} ${y0 - fn(u) * H}`; }).join(' ');

/** 0: hook: a speed gauge: expected to fall, actually rising. */
export const AHook: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const R = (portrait ? 300 : 340) * s, gy = cy + 120 * s, u1 = prog(f, fps * 1.2, fps * 2.6), u2 = prog(f, fps * 3.0, fps * 4.8);
  const ang = (v: number) => Math.PI * (1 - v), pt = (v: number, r = R) => [cx + Math.cos(ang(v)) * r, gy - Math.sin(ang(v)) * r] as const;
  const exp = 0.55 - 0.3 * u1, act = u2 > 0 ? lerp(0.55, 0.9, u2) : exp;
  const [nx, ny] = pt(Math.max(0, Math.min(1, u2 > 0 ? act : exp)), R * 0.88);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      {Array.from({length: 70}, (_, i) => { const k = ((f / fps) * (0.04 + 0.1 * rnd(i, 2)) + rnd(i, 3)) % 1, a = rnd(i, 4) * 6.283; return <circle key={i} cx={cx + Math.cos(a) * k * w * 0.55} cy={cy + Math.sin(a) * k * h * 0.5} r={(1.5 + k * 3) * s} fill="#ffe9b8" opacity={0.2 + 0.5 * k}/>; })}
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.14} size={(portrait ? 46 : 64) * s} opacity={prog(f, 3, 14)}>{L.hookTitle}</Label>
      <path d={`M${pt(0)[0]} ${pt(0)[1]} A${R} ${R} 0 0 1 ${pt(1)[0]} ${pt(1)[1]}`} fill="none" stroke="#2a3558" strokeWidth={26 * s} strokeLinecap="round"/>
      <path d={`M${pt(0)[0]} ${pt(0)[1]} A${R} ${R} 0 0 1 ${pt(Math.max(0.001, u2 > 0 ? act : exp))[0]} ${pt(Math.max(0.001, u2 > 0 ? act : exp))[1]}`} fill="none" stroke={u2 > 0 ? C.amber : C.cyan} strokeWidth={26 * s} strokeLinecap="round"/>
      <line x1={cx} y1={gy} x2={nx} y2={ny} stroke={C.ink} strokeWidth={8 * s} strokeLinecap="round"/><circle cx={cx} cy={gy} r={16 * s} fill={C.ink}/>
      <Label x={cx} y={gy + 90 * s} size={34 * s} color={C.cyan} opacity={u1 > 0 && u2 <= 0 ? 1 : 0.35}>{L.hookExp}</Label>
      <Label x={cx} y={gy + 140 * s} size={40 * s} color={C.amber} weight={800} opacity={u2}>{L.hookAct}</Label>
    </svg>
  );
};

/** 1: expansion: galaxies recede, a(t) decelerating curve expected from gravity. */
export const Expand: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const k = 1 + 0.9 * prog(f, 10, durF * 0.85), gy = portrait ? cy - 220 * s : cy - 40 * s, gx = portrait ? cx : cx - 360 * s;
  const gW = (portrait ? 800 : 640) * s, px = portrait ? cx - 320 * s : cx + 190 * s, py = portrait ? cy + 520 * s : cy + 240 * s, pW = (portrait ? 640 : 520) * s, pH = (portrait ? 330 : 380) * s;
  const u = prog(f, fps * 2.4, fps * 5);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.exTitle}</Label>
      {Array.from({length: 26}, (_, i) => { const a = (rnd(i, 7) - 0.5) * gW, b = (rnd(i, 8) - 0.5) * gW * 0.6; return <Gal key={i} x={gx + (a / 1.9) * k} y={gy + (b / 1.9) * k} r={(5 + rnd(i, 9) * 5) * s} o={0.9}/>; })}
      <circle cx={gx} cy={gy} r={9 * s} fill={C.cyan}/><Label x={gx} y={gy + 34 * s} size={24 * s} color={C.cyan}>{L.exUs}</Label>
      <Label x={portrait ? cx : gx} y={portrait ? gy + 330 * s : gy + 300 * s} size={30 * s} color={C.dim} opacity={prog(f, 20, 40)}>{L.exHubble}</Label>
      <line x1={px} y1={py} x2={px + pW} y2={py} stroke="#68789c" strokeWidth={4 * s} opacity={u}/><line x1={px} y1={py} x2={px} y2={py - pH} stroke="#68789c" strokeWidth={4 * s} opacity={u}/>
      <path d={curve(px, py, pW, pH, (v) => Math.sqrt(v) * 0.9 + 0.05, u)} fill="none" stroke={C.cyan} strokeWidth={7 * s}/>
      <Label x={px + pW * 0.62} y={py - pH * 0.98} size={26 * s} color={C.cyan} opacity={u} anchor="middle">{L.exSlow}</Label>
      <Label x={px + pW / 2} y={py + 44 * s} size={22 * s} color={C.dim} weight={500} opacity={u}>{L.exTime}</Label>
    </svg>
  );
};

/** 2: standard candles: same real brightness, dimmer = farther. */
export const Candle: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const y = cy - (portrait ? 150 : 40) * s, ox = portrait ? cx : cx - 760 * s, oy = portrait ? cy + 400 * s : y, d1 = (portrait ? 330 : 560) * s, d2 = d1 * 2.2;
  const ex = (d: number) => portrait ? [ox, oy - d] as const : [ox + d, oy] as const;
  const flash = prog(f, fps * 1.2, fps * 1.6) * (1 - prog(f, fps * 1.6, fps * 2.6));
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.cnTitle}</Label>
      <circle cx={ox} cy={oy} r={11 * s} fill={C.cyan}/><Label x={ox} y={oy + 46 * s} size={24 * s} color={C.cyan}>{L.cnEarth}</Label>
      {[[d1, 1, 'near'], [d2, 0.2, 'far']].map(([d, b, k], i) => { const [x, yy] = ex(d as number); const o = prog(f, 12 + i * 24, 30 + i * 24); return (
        <g key={i} opacity={o}><line x1={ox} y1={oy} x2={x} y2={yy} stroke={C.cyan} strokeWidth={2 * s} strokeDasharray={`${8 * s} ${10 * s}`} opacity={0.5}/>
          <circle cx={x} cy={yy} r={(52 + 40 * flash) * s} fill={C.amber} opacity={0.14 + 0.2 * flash}/><circle cx={x} cy={yy} r={20 * s} fill={C.amber} opacity={b as number}/>
          <Label x={x} y={yy + (portrait ? 74 : 80) * s} size={26 * s} color={C.amber}>{i ? L.cnFar : L.cnNear}</Label></g>); })}
      <Label x={cx} y={portrait ? cy - 360 * s : cy - 170 * s} size={30 * s} color={C.violet} opacity={prog(f, fps * 2.8, fps * 3.6)}>{L.cnSame}</Label>
      <Label x={cx} y={portrait ? cy + 560 * s : cy + 250 * s} size={36 * s} color={C.ink} weight={700} opacity={prog(f, durF * 0.62, durF * 0.62 + 20)}>{L.cnRule}</Label>
      <Label x={cx} y={portrait ? cy + 612 * s : cy + 305 * s} size={26 * s} color={C.dim} weight={500} opacity={prog(f, durF * 0.4, durF * 0.4 + 20)}>{L.cnWD}</Label>
    </svg>
  );
};

/** 3: result: schematic Hubble diagram, data fainter (farther) than expected. */
export const Result: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const W = (portrait ? 860 : 1100) * s, H = (portrait ? 620 : 560) * s, x0 = cx - W / 2, y0 = cy + (portrait ? 330 : 280) * s;
  const base = (z: number) => Math.pow(z, 0.8) * 0.78, data = (z: number) => base(z) * (1 + 0.14 * Math.min(1, z * 1.6));
  const show = prog(f, fps * 2.2, fps * 3.4), n = 18;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.rsTitle}</Label>
      <line x1={x0} y1={y0} x2={x0 + W} y2={y0} stroke="#68789c" strokeWidth={4 * s}/><line x1={x0} y1={y0} x2={x0} y2={y0 - H} stroke="#68789c" strokeWidth={4 * s}/>
      <Label x={x0 + W / 2} y={y0 + 50 * s} size={26 * s} color={C.dim} weight={500}>{L.rsX}</Label>
      <Label x={x0 + 10 * s} y={y0 - H - 20 * s} size={26 * s} color={C.dim} weight={500} anchor="start">{L.rsY}</Label>
      <path d={curve(x0, y0, W, H, base, prog(f, 14, 50))} fill="none" stroke={C.cyan} strokeWidth={6 * s} strokeDasharray={`${14 * s} ${12 * s}`}/>
      <Label x={x0 + W * 0.82} y={y0 - base(0.82) * H + 80 * s} size={26 * s} color={C.cyan} opacity={prog(f, 40, 60)}>{L.rsExp}</Label>
      {Array.from({length: n}, (_, i) => { const z = 0.1 + 0.88 * (i / (n - 1)), jy = (rnd(i, 12) - 0.5) * 0.04; return <circle key={i} cx={x0 + z * W} cy={y0 - (data(z) + jy) * H} r={9 * s} fill={C.amber} opacity={prog(f, fps * 2.2 + i * 3, fps * 2.2 + i * 3 + 10)}/>; })}
      <Label x={x0 + W * 0.42} y={y0 - data(0.42) * H - 44 * s} size={28 * s} color={C.amber} opacity={show}>{L.rsData}</Label>
      <Label x={cx} y={y0 + 100 * s} size={(portrait ? 36 : 44) * s} color={C.amber} weight={800} opacity={prog(f, durF * 0.65, durF * 0.65 + 20)}>{L.rsFar}</Label>
      <Label x={cx} y={y0 + 144 * s} size={22 * s} color={C.dim} weight={500} opacity={prog(f, 30, 50)}>{L.rsNote}</Label>
    </svg>
  );
};

/** 4: scale factor a(t): decelerating, coasting, accelerating; favoured = accelerating. */
export const Accel: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const W = (portrait ? 860 : 1100) * s, H = (portrait ? 600 : 520) * s, x0 = cx - W / 2, y0 = cy + (portrait ? 280 : 240) * s;
  const u = prog(f, 20, fps * 3.5), u2 = prog(f, fps * 3.6, fps * 5);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.acTitle}</Label>
      <line x1={x0} y1={y0} x2={x0 + W} y2={y0} stroke="#68789c" strokeWidth={4 * s}/><line x1={x0} y1={y0} x2={x0} y2={y0 - H} stroke="#68789c" strokeWidth={4 * s}/>
      <Label x={x0 + W / 2} y={y0 + 48 * s} size={24 * s} color={C.dim} weight={500}>{L.acX}</Label>
      <path d={curve(x0, y0, W, H, (v) => Math.pow(v, 0.55) * 0.82 + 0.08, u)} fill="none" stroke={C.cyan} strokeWidth={5 * s} opacity={1 - 0.6 * u2}/>
      <path d={curve(x0, y0, W, H, (v) => v * 0.85 + 0.08, u)} fill="none" stroke={C.violet} strokeWidth={5 * s} opacity={1 - 0.6 * u2}/>
      <path d={curve(x0, y0, W, H, (v) => 0.1 + 0.9 * Math.pow(v, 1.9), u)} fill="none" stroke={C.amber} strokeWidth={9 * s}/>
      <Label x={x0 + W} y={y0 - H * 0.3} size={26 * s} color={C.cyan} anchor="end" opacity={u}>{`— ${L.acDec}`}</Label>
      <Label x={x0 + W} y={y0 - H * 0.3 + 38 * s} size={26 * s} color={C.violet} anchor="end" opacity={u}>{`— ${L.acCoast}`}</Label>
      <Label x={x0 + W} y={y0 - H * 0.3 + 78 * s} size={28 * s} color={C.amber} anchor="end" opacity={u2}>{`— `}{L.acAcc}</Label>
      <Label x={cx} y={y0 + 100 * s} size={30 * s} color={C.ink} weight={700} opacity={u2}>{L.acSigma}</Label>
    </svg>
  );
};

/** 5: composition donut: 68 / 27 / 5. */
export const Donut: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const R = (portrait ? 210 : 230) * s, dx = portrait ? cx : cx - 300 * s, dy = portrait ? cy - 160 * s : cy, C0 = 2 * Math.PI * R;
  const parts = [{v: 68, c: C.amber, t: L.dnDE, at: 0.1}, {v: 27, c: C.violet, t: L.dnDM, at: 0.45}, {v: 5, c: C.cyan, t: L.dnOM, at: 0.7}];
  let acc = 0;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.09 : h * 0.1} size={(portrait ? 42 : 54) * s} opacity={prog(f, 4, 18)}>{L.dnTitle}</Label>
      {parts.map((p, i) => { const a = acc; acc += p.v; const k = prog(f, durF * p.at, durF * p.at + 40), len = (p.v / 100) * C0 * k;
        return <circle key={i} cx={dx} cy={dy} r={R} fill="none" stroke={p.c} strokeWidth={70 * s} strokeDasharray={`${len} ${C0}`} strokeDashoffset={-(a / 100) * C0} transform={`rotate(-90 ${dx} ${dy})`}/>; })}
      <Label x={dx} y={dy + 22 * s} size={(portrait ? 76 : 90) * s} color={C.amber} weight={800} opacity={prog(f, durF * 0.3, durF * 0.3 + 20)}>{`${L.dnPct68}`}</Label>
      {parts.map((p, i) => { const ly = portrait ? dy + R + 120 * s + i * 80 * s : dy - 110 * s + i * 110 * s, lx = portrait ? cx - 230 * s : dx + R + 120 * s; return (
        <g key={i} opacity={prog(f, durF * p.at, durF * p.at + 20)}><circle cx={lx} cy={ly - 12 * s} r={16 * s} fill={p.c}/>
          <Label x={lx + 36 * s} y={ly} size={(portrait ? 32 : 38) * s} color={C.ink} anchor="start">{`${p.v}%  ${p.t}`}</Label></g>); })}
    </svg>
  );
};

/** 6: 1998 -> 2011 timeline with the open question. */
export const Nobel: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const names = ['Saul Perlmutter', 'Brian Schmidt', 'Adam Riess'];
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <Label x={cx} y={portrait ? h * 0.1 : h * 0.12} size={(portrait ? 120 : 170) * s} color={C.amber} opacity={prog(f, 6, 26)}>2011</Label>
      <Label x={cx} y={portrait ? h * 0.1 + 70 * s : h * 0.12 + 70 * s} size={36 * s} opacity={prog(f, 20, 36)}>{L.nbPrize}</Label>
      {names.map((n, i) => { const x = portrait ? cx : cx + (i - 1) * 520 * s, y = portrait ? cy - 120 * s + i * 150 * s : cy + 40 * s, o = prog(f, fps * 1.2 + i * 14, fps * 1.2 + i * 14 + 18); return (
        <g key={i} opacity={o}><rect x={x - 220 * s} y={y - 58 * s} width={440 * s} height={110 * s} rx={20 * s} fill="none" stroke={i === 1 ? C.violet : i === 0 ? C.cyan : C.amber} strokeWidth={4 * s}/><Label x={x} y={y + 12 * s} size={40 * s}>{n}</Label></g>); })}
      <Label x={cx} y={portrait ? cy + 440 * s : cy + 250 * s} size={(portrait ? 40 : 54) * s} color={C.amber} weight={800} opacity={prog(f, durF * 0.6, durF * 0.6 + 20)}>{L.nbQ}</Label>
      <Label x={cx} y={portrait ? cy + 500 * s : cy + 310 * s} size={26 * s} color={C.dim} weight={500} opacity={prog(f, durF * 0.7, durF * 0.7 + 20)}>{L.nbNote}</Label>
    </svg>
  );
};

/** 7: outro: the expanding field again with 68% and a question mark. */
export const AOutro: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const k = 1 + (f / fps) * 0.09 + Math.pow(f / fps, 2) * 0.012;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      {Array.from({length: 60}, (_, i) => { const a = (rnd(i, 21) - 0.5) * w * 0.9, b = (rnd(i, 22) - 0.5) * h * 0.8; return <Gal key={i} x={cx + a * k * 0.7} y={cy + b * k * 0.7} r={(3 + rnd(i, 23) * 5) * s} o={Math.max(0, 0.9 - Math.hypot(a, b) * k * 0.0004)}/>; })}
      <Label x={cx} y={portrait ? h * 0.3 : h * 0.34} size={(portrait ? 120 : 160) * s} color={C.amber} weight={800} opacity={prog(f, 8, 28)}>{L.ouBig}</Label>
      <Label x={cx} y={portrait ? h * 0.3 + 70 * s : h * 0.34 + 80 * s} size={(portrait ? 38 : 48) * s} opacity={prog(f, 24, 40)}>{L.ouTitle}</Label>
      <Label x={cx} y={portrait ? h * 0.7 : h * 0.66} size={30 * s} color={C.cyan} opacity={prog(f, fps * 2.4, fps * 3.2)}>{L.ouSub}</Label>
    </svg>
  );
};
