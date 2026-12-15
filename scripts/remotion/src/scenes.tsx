import React from 'react';
import {spring} from 'remotion';
import {BlackHole, C, Label, SceneProps, Stars, ease, layout, lerp, prog} from './common';

const P = (cx: number, cy: number, r: number, a: number) => [cx + r * Math.cos(a), cy + r * Math.sin(a)] as const;

/** Beat 0: hook (0-2.4 s) = a ship that wants to hold still beside a rotating hole is swept around; then the dragged-rings reveal. */
export const Hook: React.FC<SceneProps> = ({f, w, h, fps, L}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const hook = f < fps * 2.4;
  const zoom = lerp(1.12, 1, spring({frame: f - fps * 2.3, fps, config: {damping: 200}}));
  const R = 215 * s, r0 = 58 * s;
  const sweep = prog(f, 4, fps * 2.3, (x) => x * x * (3 - 2 * x));
  const th = -0.35 + sweep * 5.0;
  const rr = lerp(R, R * 0.78, sweep);
  const [sx, sy] = P(cx, cy, rr, th);
  const [gx, gy] = P(cx, cy, R, -0.35);
  const tang = th + Math.PI / 2;
  const flame = 0.6 + 0.4 * Math.sin(f * 1.7);
  const titleO = prog(f, 3, 12) * (1 - prog(f, fps * 2.3, fps * 2.8));
  const ringO = prog(f, fps * 2.3, fps * 3.1);
  const rings = [290, 350, 410, 470].map((r) => r * s);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <g transform={`translate(${cx} ${cy}) scale(${zoom}) translate(${-cx} ${-cy})`}>
        <circle cx={cx} cy={cy} r={R * 1.18} fill={C.violet} opacity={0.2 + 0.05 * Math.sin(f / 7)} stroke={C.violet} strokeWidth={3}/>
        {rings.map((r, i) => (
          <g key={i} opacity={ringO * (0.9 - i * 0.14)} transform={`rotate(${f * (3.2 - i * 0.7)} ${cx} ${cy})`}>
            <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.violet} strokeWidth={4}/>
            {[0, 1.57, 3.14, 4.71].map((a) => { const [x1, y1] = P(cx, cy, r, a), [x2, y2] = P(cx, cy, r - 26 * s, a); return <line key={a} x1={x1} y1={y1} x2={x2} y2={y2} stroke={C.cyan} strokeWidth={5}/>; })}
          </g>
        ))}
        <BlackHole cx={cx} cy={cy} r={r0} />
        <circle cx={gx} cy={gy} r={20 * s} fill="none" stroke={C.cyan} strokeWidth={4} strokeDasharray="6 8" opacity={0.9}/>
        <g transform={`translate(${sx} ${sy}) rotate(${(tang * 180) / Math.PI})`}>
          <polygon points={`${22 * s},0 ${-14 * s},${-14 * s} ${-14 * s},${14 * s}`} fill={C.cyan}/>
          <polygon points={`${-14 * s},0 ${-(30 + 30 * flame) * s},${-7 * s} ${-(30 + 30 * flame) * s},${7 * s}`} fill={C.amber} opacity={0.95}/>
        </g>
        {sweep > 0.25 && <path d={`M${gx} ${gy} A${R} ${R} 0 ${th + 0.35 > Math.PI ? 1 : 0} 1 ${sx} ${sy}`} fill="none" stroke={C.cyan} strokeWidth={3} opacity={0.5} strokeDasharray="2 10"/>}
      </g>
      <Label x={cx} y={portrait ? h * 0.16 : h * 0.1} size={64 * s} opacity={titleO}>{L.hookTitle}</Label>
      <Label x={cx} y={portrait ? h * 0.20 : h * 0.15} size={30 * s} color={C.cyan} opacity={titleO * prog(f, 18, 30)}>{L.hookSub}</Label>
      <Label x={cx} y={h * 0.77} size={34 * s} opacity={ringO * prog(f, fps * 2.6, fps * 3.4)}>{L.dragLabel}</Label>
    </svg>
  );
};

/** Beat 1: a spinning body makes a nearby orbit's line of nodes turn (Lense-Thirring); spin starts mid-beat so cause precedes effect. */
export const Node: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const spinOn = prog(f, fps * 1.6, fps * 2.4);
  const spin = ((f - fps * 1.6) * 2.6 * spinOn) % 360;
  const drift = prog(f, fps * 2.0, durF - 10, (x) => x) * 62;
  const rx = 330 * s, ry = 175 * s;
  const sat = (f / fps) * 2.0;
  const tilt = 0;
  const label = prog(f, 4, 18);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <defs><radialGradient id="pl" cx="38%" cy="35%"><stop offset="0" stopColor="#bfe9f4"/><stop offset="1" stopColor="#245f86"/></radialGradient>
        <clipPath id="plc"><circle cx={cx} cy={cy} r={96 * s}/></clipPath></defs>
      <ellipse cx={cx} cy={cy} rx={rx} ry={95 * s} fill="none" stroke="#7184a6" strokeWidth={3} strokeDasharray="6 9" opacity={0.8}/>
      <g transform={`rotate(${drift} ${cx} ${cy})`}>
        <ellipse cx={cx} cy={cy} rx={rx * 0.82} ry={ry} fill="none" stroke={C.violet} strokeWidth={5} transform={`rotate(${tilt} ${cx} ${cy})`}/>
        <line x1={cx - rx * 0.82} y1={cy} x2={cx + rx * 0.82} y2={cy} stroke="#a897ea" strokeWidth={2}/>
        <circle cx={cx + rx * 0.82} cy={cy} r={13 * s} fill={C.amber}/>
        <circle cx={cx - rx * 0.82} cy={cy} r={13 * s} fill={C.ink}/>
        <circle cx={cx + rx * 0.82 * Math.cos(sat)} cy={cy + ry * Math.sin(sat)} r={14 * s} fill={C.cyan}/>
      </g>
      <circle cx={cx} cy={cy} r={96 * s} fill="url(#pl)"/>
      <g clipPath="url(#plc)" opacity={0.55}>{[-60, -20, 20, 60].map((o, i) => <path key={i} d={`M${cx - 110 * s} ${cy + o * s}Q${cx} ${cy + (o - 22) * s} ${cx + 110 * s} ${cy + o * s}`} fill="none" stroke="#e8f6fb" strokeWidth={5} transform={`translate(${((spin * 1.4 + i * 40) % 220) - 110} 0)`} opacity={spinOn}/>)}</g>
      <path d={`M${cx - 135 * s} ${cy - 70 * s}Q${cx - 185 * s} ${cy} ${cx - 135 * s} ${cy + 70 * s}`} fill="none" stroke={C.amber} strokeWidth={7} opacity={spinOn} strokeLinecap="round"/>
      <Label x={cx} y={portrait ? h * 0.15 : h * 0.12} size={(portrait ? 40 : 54) * s} opacity={label}>{L.nodeTitle}</Label>
      <Label x={portrait ? w - 40 * s : cx + rx * 0.86} y={portrait ? cy - 300 * s : cy - 60 * s} size={28 * s} color={C.amber} opacity={prog(f, fps * 2.4, fps * 3.2)} anchor={portrait ? 'end' : 'start'}>{L.nodeMarker}</Label>
      <Label x={cx} y={cy + 345 * s} size={(portrait ? 23 : 32) * s} opacity={prog(f, fps * 1.6, fps * 2.6)}>{L.nodeNote}</Label>
    </svg>
  );
};

/** Beat 2: ergosphere equatorial section; outside marker holds still, inside everything (and light) is carried round. */
export const Ergo: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const push = spring({frame: f, fps, config: {damping: 200}, durationInFrames: 40});
  const zoom = lerp(0.82, 1.08, push);
  const er = 250 * s, hr = 118 * s;
  const a1 = 0.0 + (f / fps) * 1.35, a2 = 2.4 + (f / fps) * 1.9, ph = -0.6 + (f / fps) * 2.4;
  const [p1x, p1y] = P(cx, cy, 190 * s, a1), [p2x, p2y] = P(cx, cy, 160 * s, a2), [phx, phy] = P(cx, cy, er * 0.92, ph);
  const trailPts = Array.from({length: 22}, (_, i) => P(cx, cy, er * 0.92, ph - i * 0.075));
  const strength = prog(f, fps * 2.4, fps * 4.2);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <g transform={`translate(${cx} ${cy}) scale(${zoom}) translate(${-cx} ${-cy})`}>
        <circle cx={cx} cy={cy} r={er} fill={C.violet} opacity={0.26} stroke={C.violet} strokeWidth={4}/>
        {[0.45, 0.7, 0.9].map((k, i) => <g key={i} transform={`rotate(${f * (4.4 - i * 1.4)} ${cx} ${cy})`} opacity={0.75}>
          {[0, 2.1, 4.2].map((a) => { const [x1, y1] = P(cx, cy, er * k, a), [x2, y2] = P(cx, cy, er * k, a + 0.9); return <path key={a} d={`M${x1} ${y1}A${er * k} ${er * k} 0 0 1 ${x2} ${y2}`} fill="none" stroke="#c9b6f5" strokeWidth={5} strokeLinecap="round"/>; })}</g>)}
        <BlackHole cx={cx} cy={cy} r={hr} />
        <circle cx={p1x} cy={p1y} r={17 * s} fill={C.amber}/><circle cx={p2x} cy={p2y} r={14 * s} fill={C.cyan}/>
        {trailPts.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={Math.max(1, (8 - i * 0.3) * s)} fill={C.ink} opacity={1 - i / 24}/>)}
        <circle cx={phx} cy={phy} r={9 * s} fill="#fff"/>
        <circle cx={cx + 430 * s} cy={cy - 60 * s} r={16 * s} fill={C.cyan}/>
        <line x1={cx + 430 * s} y1={cy - 100 * s} x2={cx + 430 * s} y2={cy - 190 * s} stroke={C.cyan} strokeWidth={4}/>
        <polygon points={`${cx + 430 * s},${cy - 205 * s} ${cx + 418 * s},${cy - 180 * s} ${cx + 442 * s},${cy - 180 * s}`} fill={C.cyan}/>
      </g>
      <Label x={cx} y={portrait ? h * 0.15 : h * 0.12} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.ergoTitle}</Label>
      <Label x={cx - er * 1.45} y={cy - er * 0.98} size={30 * s} color={C.violet} opacity={prog(f, fps * 0.6, fps * 1.2)}>{L.ergoName}</Label>
      <Label x={portrait ? w - 40 * s : cx + 430 * s * zoom} y={cy + (portrait ? -300 : 20) * s} anchor={portrait ? 'end' : 'middle'} size={28 * s} color={C.cyan} opacity={prog(f, fps * 1.0, fps * 1.8)}>{L.ergoStill}</Label>
      <Label x={cx} y={cy + er * 1.32} size={32 * s} opacity={prog(f, fps * 1.4, fps * 2.2)}>{L.ergoInside}</Label>
      <Label x={cx} y={cy + er * 1.32 + 46 * s} size={28 * s} color={C.dim} opacity={strength}>{L.ergoFar}</Label>
    </svg>
  );
};

/** Beat 3: Gravity Probe B: gyroscope axis against a fixed guide star, then measured vs predicted drift with error bar. */
export const Probe: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const chartAt = Math.max(fps * 4.4, durF * 0.42);
  const earthSlide = prog(f, chartAt - 10, chartAt + 18);
  const ex = lerp(cx, portrait ? cx : cx - 330 * s, earthSlide), ey = lerp(cy, portrait ? cy - 150 * s : cy, earthSlide), es = lerp(1, 0.62, earthSlide);
  const orb = (f / fps) * 1.1;
  const drift = prog(f, 12, Math.max(durF, chartAt + 41), (x) => x) * (30 + 14 * Math.max(0, durF - chartAt - 40) / fps / 3);
  const [ox, oy] = P(ex, ey, 245 * s * es, orb - 1.57);
  const gx = ex + 55 * s * es, gy = ey - 55 * s * es;
  const barP = prog(f, chartAt + 14, chartAt + 60), predP = prog(f, chartAt + 40, chartAt + 70);
  const bx = portrait ? cx - 120 * s : cx + 120 * s, by0 = portrait ? cy + 520 * s : cy + 220 * s, sc = 6.2 * s;
  const m = 37.2 * sc * barP, e = 7.2 * sc, pr = 39.2 * sc;
  const num = (37.2 * barP).toFixed(1).replace('.', L.decimal ?? ',');
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <defs><radialGradient id="pl2" cx="38%" cy="35%"><stop offset="0" stopColor="#bfe9f4"/><stop offset="1" stopColor="#245f86"/></radialGradient></defs>
      <g opacity={1 - earthSlide * 0.1}>
        <circle cx={ex} cy={ey} r={245 * s * es} fill="none" stroke="#7184a6" strokeWidth={3} strokeDasharray="6 9" strokeDashoffset={-f * 0.9}/>
        <circle cx={ex} cy={ey} r={105 * s * es} fill="url(#pl2)"/>
        <path d={`M${ex + 245 * s * es * Math.cos(orb - 1.57 - 1.2)} ${ey + 245 * s * es * Math.sin(orb - 1.57 - 1.2)}A${245 * s * es} ${245 * s * es} 0 0 1 ${ox} ${oy}`} fill="none" stroke={C.amber} strokeWidth={9} strokeLinecap="round" opacity={0.5}/>
        <circle cx={ox} cy={oy} r={16 * s * es} fill={C.amber}/>
        <g transform={`rotate(${drift} ${gx} ${gy})`}><line x1={gx} y1={gy} x2={gx + 70 * s * es} y2={gy - 28 * s * es} stroke={C.amber} strokeWidth={7} strokeLinecap="round"/></g>
        <line x1={gx} y1={gy} x2={gx + 70 * s * es} y2={gy - 28 * s * es} stroke={C.cyan} strokeWidth={2} strokeDasharray="3 6" opacity={0.9}/>
        <polygon transform={`translate(0 ${portrait ? 0 : 75 * s})`} points={`${cx + 480 * s},${cy - 330 * s} ${cx + 488 * s},${cy - 310 * s} ${cx + 510 * s},${cy - 308 * s} ${cx + 493 * s},${cy - 294 * s} ${cx + 499 * s},${cy - 272 * s} ${cx + 480 * s},${cy - 285 * s} ${cx + 461 * s},${cy - 272 * s} ${cx + 467 * s},${cy - 294 * s} ${cx + 450 * s},${cy - 308 * s} ${cx + 472 * s},${cy - 310 * s}`} fill="#fff" opacity={1 - earthSlide}/>
      </g>
      <Label x={cx} y={portrait ? h * 0.12 : h * 0.12} size={(portrait ? 36 : 52) * s} opacity={prog(f, 4, 18)}>{L.probeTitle}</Label>
      <Label x={portrait ? w - 40 * s : cx + 480 * s} y={cy - 245 * s + (portrait ? 0 : 75 * s)} anchor={portrait ? 'end' : 'middle'} size={26 * s} color={C.dim} opacity={(1 - earthSlide) * prog(f, 20, 36)}>{L.probeStar}</Label>
      <Label x={cx} y={portrait ? h * 0.17 : h * 0.185} size={30 * s} color={C.cyan} opacity={(1 - earthSlide) * prog(f, 10, 28)}>{L.gpbSpec}</Label>
      <Label x={cx} y={by0 + 105 * s} size={30 * s} color={C.cyan} opacity={prog(f, chartAt + (durF - chartAt) * 0.55, chartAt + (durF - chartAt) * 0.55 + 20) * earthSlide}>{L.lageos}</Label>
      <Label x={portrait ? cx : ex + 270 * s * es} y={portrait ? ey + 330 * s : ey + 8 * s} size={28 * s} color={C.amber} anchor={portrait ? 'middle' : 'start'} opacity={(1 - earthSlide) * prog(f, 26, 44)}>{L.probeGyro}</Label>
      <g opacity={earthSlide}>
        <line x1={bx - 120 * s} y1={by0} x2={bx + 520 * s} y2={by0} stroke="#68789c" strokeWidth={3}/>
        <rect x={bx} y={by0 - m} width={130 * s} height={m} fill={C.amber} rx={6}/>
        <g opacity={barP}><line x1={bx + 65 * s} y1={by0 - m - e} x2={bx + 65 * s} y2={by0 - m + e} stroke={C.ink} strokeWidth={5}/><line x1={bx + 40 * s} y1={by0 - m - e} x2={bx + 90 * s} y2={by0 - m - e} stroke={C.ink} strokeWidth={5}/><line x1={bx + 40 * s} y1={by0 - m + e} x2={bx + 90 * s} y2={by0 - m + e} stroke={C.ink} strokeWidth={5}/></g>
        <line x1={bx - 60 * s} y1={by0 - pr} x2={bx + 520 * s} y2={by0 - pr} stroke={C.cyan} strokeWidth={5} strokeDasharray={`${580 * s * predP} 2000`}/>
        {f > chartAt + 75 && (() => {
          const k = ((f - chartAt - 75) % 75) / 75, px = bx - 60 * s + 580 * s * k;
          return <g><circle cx={px} cy={by0 - pr} r={26 * s} fill={C.cyan} opacity={0.18}/><circle cx={px} cy={by0 - pr} r={11 * s} fill={C.cyan}/><line x1={px} y1={by0 - pr} x2={px} y2={by0 - m} stroke={C.cyan} strokeWidth={3} strokeDasharray="4 7" opacity={0.7}/></g>;
        })()}
        <Label x={bx + 65 * s} y={by0 - m - e - 28 * s} size={40 * s} opacity={barP}>{`${num} ± 7${L.decimal ?? ","}2`}</Label>
        <Label x={bx + 520 * s} y={by0 - pr - 24 * s} size={30 * s} color={C.cyan} anchor="end" opacity={predP}>{L.probePred}</Label>
        <Label x={bx + 65 * s} y={by0 + 44 * s} size={28 * s} color={C.amber}>{L.probeMeas}</Label>
        <Label x={bx + 260 * s} y={by0 - pr - 230 * s} size={28 * s} color={C.dim}>{L.probeUnit}</Label>
        <Label x={bx + 330 * s} y={by0 + 44 * s} size={32 * s} opacity={prog(f, chartAt + 80, chartAt + 100)}>{L.probeErr}</Label>
      </g>
    </svg>
  );
};

/** Beat 3: Penrose process: a body enters the ergosphere, splits; one piece falls in with negative energy, the other leaves with more. */
export const Penrose: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const R = 215 * s, r0 = 58 * s;
  const tS = durF * 0.36, tE = durF * 0.8;
  const A = [cx - (portrait ? 480 : 640) * s, cy - 300 * s] as const, S = [cx - 70 * s, cy - 150 * s] as const;
  const Out = [cx + (portrait ? 480 : 640) * s, cy - 330 * s] as const;
  const a1 = prog(f, 8, tS, (x) => x), a2 = prog(f, tS, tE, (x) => x * x * 0.4 + x * 0.6);
  const bx = lerp(A[0], S[0], a1), by = lerp(A[1], S[1], a1);
  const split = f >= tS;
  // falling piece spirals into the horizon; escaping piece accelerates away
  const ang = Math.atan2(S[1] - cy, S[0] - cx) + a2 * 2.4, rr = lerp(Math.hypot(S[0] - cx, S[1] - cy), r0 * 1.08, a2);
  const [fx, fy] = P(cx, cy, rr, ang);
  const ex = lerp(S[0], Out[0], a2), ey = lerp(S[1], Out[1], a2);
  const swirl = [0.55, 0.75, 0.95].map((k) => k * 180 * s);
  const line = (k: number, label: string, at: number, y: number, color?: string) => <Label key={k} x={cx} y={y} size={30 * s} color={color} opacity={prog(f, at, at + 14)}>{label}</Label>;
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <circle cx={cx} cy={cy} r={R} fill={C.violet} opacity={0.2 + 0.04 * Math.sin(f / 8)} stroke={C.violet} strokeWidth={3}/>
      {swirl.map((r, i) => <circle key={i} cx={cx} cy={cy} r={r} fill="none" stroke={C.violet} strokeWidth={4} strokeDasharray={`${60 * s} ${90 * s}`} strokeDashoffset={-f * (3.4 - i * 0.7)} opacity={0.7 - i * 0.12}/>)}
      <BlackHole cx={cx} cy={cy} r={r0}/>
      <line x1={A[0]} y1={A[1]} x2={bx} y2={by} stroke={C.cyan} strokeWidth={3} strokeDasharray="3 9" opacity={0.6}/>
      {!split && <circle cx={bx} cy={by} r={24 * s} fill={C.cyan}/>}
      {split && <g>
        <line x1={S[0]} y1={S[1]} x2={fx} y2={fy} stroke={C.violet} strokeWidth={3} strokeDasharray="3 8" opacity={0.7}/>
        <circle cx={fx} cy={fy} r={15 * s} fill={C.violet}/>
        <line x1={S[0]} y1={S[1]} x2={ex} y2={ey} stroke={C.amber} strokeWidth={5} opacity={0.75}/>
        <circle cx={ex} cy={ey} r={lerp(15, 28, a2) * s} fill={C.amber}/>
        <circle cx={ex} cy={ey} r={lerp(30, 58, a2) * s} fill={C.amber} opacity={0.18}/>
      </g>}
      <Label x={cx} y={portrait ? h * 0.15 : h * 0.12} size={(portrait ? 40 : 54) * s} opacity={prog(f, 4, 18)}>{L.penTitle}</Label>
      {line(1, L.penIn, 20, cy + 300 * s)}
      {line(2, L.penFall, tS + 10, cy + 345 * s, C.violet)}
      {line(3, L.penOut, tS + 40, cy + 390 * s, C.amber)}
      {line(4, L.penCap, Math.max(tE, tS + 80), cy + 435 * s, C.cyan)}
    </svg>
  );
};

/** Beat 4: Blandford-Znajek jets + a tilted disk precessing (Lense-Thirring); the M87 jet position angle wobbles with a ~11 yr period. */
export const Jet: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const phase = (f / fps) * 0.85;
  const tilt = 24 * Math.sin(phase);
  const jetL = 330 * s;
  const dots = Array.from({length: 7}, (_, i) => { const a = f / 22 + (i * Math.PI * 2) / 7; return [cx + 300 * s * Math.cos(a), cy + 64 * s * Math.sin(a)] as const; });
  const pulses = [0, 1, 2].map((k) => ((f / 45 + k / 3) % 1));
  const wx = cx - 330 * s, ww = 660 * s, wy = cy + 380 * s, amp = 42 * s;
  const curve = Array.from({length: 61}, (_, i) => `${i ? 'L' : 'M'}${wx + (ww * i) / 60} ${wy - amp * Math.sin((i / 60) * Math.PI * 2)}`).join(' ');
  const dpos = ((phase / (Math.PI * 2)) % 1);
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <defs><linearGradient id="jetg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.cyan} stopOpacity="0"/><stop offset="1" stopColor={C.cyan} stopOpacity="0.85"/></linearGradient><linearGradient id="jetg2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor={C.cyan} stopOpacity="0"/><stop offset="1" stopColor={C.cyan} stopOpacity="0.85"/></linearGradient></defs>
      <g transform={`rotate(${tilt} ${cx} ${cy})`}>
        <polygon points={`${cx - 16 * s},${cy} ${cx + 16 * s},${cy} ${cx + 60 * s},${cy - jetL} ${cx - 60 * s},${cy - jetL}`} fill="url(#jetg)" opacity={0.55}/>
        <polygon points={`${cx - 16 * s},${cy} ${cx + 16 * s},${cy} ${cx + 60 * s},${cy + jetL} ${cx - 60 * s},${cy + jetL}`} fill="url(#jetg2)" opacity={0.55}/>
        {pulses.map((k, i) => <g key={i}><circle cx={cx} cy={cy - 80 * s - k * jetL * 0.9} r={9 * s} fill={C.ink} opacity={1 - k}/><circle cx={cx} cy={cy + 80 * s + k * jetL * 0.9} r={9 * s} fill={C.ink} opacity={1 - k}/></g>)}
        {[-1, 1].map((m) => <path key={m} d={`M${cx + m * 40 * s} ${cy - 20 * s} C${cx + m * 170 * s} ${cy - 90 * s} ${cx + m * 170 * s} ${cy + 90 * s} ${cx + m * 40 * s} ${cy + 20 * s}`} fill="none" stroke={C.violet} strokeWidth={3} strokeDasharray="6 8" strokeDashoffset={-f * 1.2} opacity={0.8}/>)}
        <ellipse cx={cx} cy={cy} rx={300 * s} ry={64 * s} fill="none" stroke={C.amber} strokeWidth={7} opacity={0.75}/>
        {dots.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={7 * s} fill={C.amber}/>)}
      </g>
      <BlackHole cx={cx} cy={cy} r={50 * s}/>
      <Label x={cx} y={portrait ? h * 0.15 : h * 0.1} size={(portrait ? 38 : 52) * s} opacity={prog(f, 4, 18)}>{L.jetTitle}</Label>
      <Label x={cx} y={portrait ? h * 0.19 : h * 0.145} size={28 * s} color={C.violet} opacity={prog(f, 14, 30)}>{L.jetBZ}</Label>
      <g opacity={prog(f, durF * 0.4, durF * 0.4 + 24)}>
        <path d={curve} fill="none" stroke={C.dim} strokeWidth={3}/>
        <circle cx={wx + ww * dpos} cy={wy - amp * Math.sin(dpos * Math.PI * 2)} r={11 * s} fill={C.amber}/>
        <Label x={cx} y={wy + 78 * s} size={28 * s} color={C.amber}>{L.jetM87}</Label>
      </g>
    </svg>
  );
};

/** Beat 6: closing image: dragged rings turning round the hole. */
export const Outro: React.FC<SceneProps> = ({f, w, h, fps, L, durF}) => {
  const {s, cx, cy, portrait} = layout(w, h);
  const rings = [150, 220, 290, 360, 430].map((r) => r * s);
  const zoom = lerp(1, 1.12, prog(f, 0, durF, (x) => x));
  return (
    <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>
      <g transform={`translate(${cx} ${cy}) scale(${zoom}) translate(${-cx} ${-cy})`}>
        {rings.map((r, i) => (
          <g key={i} opacity={(0.95 - i * 0.14) * prog(f, i * 4, i * 4 + 16)} transform={`rotate(${f * (3.4 - i * 0.6)} ${cx} ${cy})`}>
            <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.violet} strokeWidth={4}/>
            {[0, 1.57, 3.14, 4.71].map((a) => { const [x1, y1] = P(cx, cy, r, a), [x2, y2] = P(cx, cy, r - 26 * s, a); return <line key={a} x1={x1} y1={y1} x2={x2} y2={y2} stroke={C.cyan} strokeWidth={5}/>; })}
          </g>
        ))}
        <BlackHole cx={cx} cy={cy} r={58 * s}/>
      </g>
      <Label x={cx} y={portrait ? h * 0.16 : h * 0.1} size={(portrait ? 44 : 60) * s} opacity={prog(f, 6, 22)}>{L.outroTitle}</Label>
    </svg>
  );
};
