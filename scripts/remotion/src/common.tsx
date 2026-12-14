import React from 'react';
import {Easing, interpolate} from 'remotion';
export const C = {bg: '#0b0f1d', ink: '#f6efe0', amber: '#f2a65a', violet: '#9b7ad8', cyan: '#5cc8d8', dim: '#aab6cc'};
export const ease = Easing.bezier(0.22, 1, 0.36, 1);
export const prog = (f: number, a: number, b: number, e = ease) =>
  interpolate(f, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export type SceneProps = {f: number; w: number; h: number; fps: number; L: Record<string, string>; durF: number};
export const layout = (w: number, h: number) => {
  const portrait = h > w;
  const s = portrait ? w / 1080 : h / 1080;
  return {portrait, s, cx: w / 2, cy: portrait ? h * 0.40 : h * 0.43};
};
export const Stars: React.FC<{w: number; h: number; f: number; seed?: number}> = ({w, h, f, seed = 3}) => {
  const out: React.ReactNode[] = [];
  let x = seed * 9301 + 49297;
  const rnd = () => ((x = (x * 9301 + 49297) % 233280) / 233280);
  for (let i = 0; i < 140; i++) {
    const px = rnd() * w, py = rnd() * h, r = 0.6 + rnd() * 1.5, tw = 0.5 + 0.5 * Math.sin(f / 18 + i);
    out.push(<circle key={i} cx={px - f * 0.04 * r} cy={py} r={r} fill="#8d9bbd" opacity={0.35 + 0.4 * tw * (r / 2)} />);
  }
  return <svg width={w} height={h} style={{position: 'absolute', inset: 0}}>{out}</svg>;
};
export const Label: React.FC<{x: number; y: number; size: number; color?: string; opacity?: number; children: React.ReactNode; anchor?: 'middle' | 'start' | 'end'; weight?: number}> = ({x, y, size, color = C.ink, opacity = 1, children, anchor = 'middle', weight = 600}) => (
  <text x={x} y={y} fontSize={size} fill={color} opacity={opacity} textAnchor={anchor} fontFamily="Inter, 'DejaVu Sans', sans-serif" fontWeight={weight}
    style={{paintOrder: 'stroke', stroke: 'rgba(5,8,18,.85)', strokeWidth: size * 0.12, strokeLinejoin: 'round'}}>{children}</text>
);
export const BlackHole: React.FC<{cx: number; cy: number; r: number; glow?: number}> = ({cx, cy, r, glow = 1}) => (
  <g>
    <defs>
      <radialGradient id="bhglow"><stop offset="55%" stopColor="#000" stopOpacity="0"/><stop offset="78%" stopColor={C.amber} stopOpacity={0.5 * glow}/><stop offset="100%" stopColor={C.amber} stopOpacity="0"/></radialGradient>
      <radialGradient id="bhcore"><stop offset="0" stopColor="#000"/><stop offset="85%" stopColor="#04050b"/><stop offset="100%" stopColor="#1b1330"/></radialGradient>
    </defs>
    <circle cx={cx} cy={cy} r={r * 1.9} fill="url(#bhglow)"/>
    <circle cx={cx} cy={cy} r={r} fill="url(#bhcore)"/>
    <circle cx={cx} cy={cy} r={r + 3} fill="none" stroke={C.amber} strokeWidth={4} opacity={0.9}/>
  </g>
);
