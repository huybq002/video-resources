import React from 'react';
import {AbsoluteFill, Composition, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {TransitionSeries, linearTiming, springTiming} from '@remotion/transitions';
import {fade} from '@remotion/transitions/fade';
import {slide} from '@remotion/transitions/slide';
import {wipe} from '@remotion/transitions/wipe';
import {C, Stars} from './common';
import {Ergo, Hook, Jet, Node, Outro, Penrose, Probe} from './scenes';
import {AHook, Expand, Candle, Result, Accel, Donut, Nobel, AOutro} from './scenes_accel';
import {BHook, Pair, Gloves, BellIdea, Chsh, BHistory, Delft, BOutro} from './scenes_bell';
import {OHook, LineSight, Shells, OHistory, FiniteAge, Redshift, Combine, OOutro} from './scenes_olbers';
import {Barrier, Gamow, History, Rare, Scale, SunHook, SunOutro, Tunnel} from './scenes_sun';
import type {Props} from './types';

const Captions: React.FC<{p: Props}> = ({p}) => {
  const f = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const t = (f / fps) * 1000;
  const cur = p.phrases.find((x) => t >= x.startMs - 60 && t < x.endMs + 120);
  if (!cur) return null;
  const a = interpolate(t, [cur.startMs - 60, cur.startMs + 120, cur.endMs - 80, cur.endMs + 120], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const portrait = height > width;
  const size = portrait ? 46 : 44;
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: portrait ? 220 : 70}}>
      <div style={{opacity: a, width: portrait ? 900 : 1500, textAlign: 'center', color: C.ink, fontFamily: "Inter, 'DejaVu Sans', sans-serif", fontWeight: 700, fontSize: size, lineHeight: 1.22,
        textShadow: '0 0 4px rgba(4,6,14,.95), 0 2px 8px rgba(4,6,14,.9), 0 0 18px rgba(4,6,14,.7)'}}>{cur.text}</div>
    </AbsoluteFill>
  );
};

const Explainer: React.FC<Props> = (p) => {
  const {fps, width, height} = useVideoConfig();
  const frame = useCurrentFrame();
  const fr = (ms: number) => Math.round((ms / 1000) * fps);
  const k = fps / 30; // scenes are authored in 30 fps units; render at higher fps for smoother motion
  const scenes = p.sceneSet === 'accel-teaser' ? [AHook, Candle, Result, Donut, AOutro] : p.sceneSet === 'accel' ? [AHook, Expand, Candle, Result, Accel, Donut, Nobel, AOutro] : p.sceneSet === 'bell' ? [BHook, Pair, Gloves, BellIdea, Chsh, BHistory, Delft, BOutro] : p.sceneSet === 'olbers' ? [OHook, LineSight, Shells, OHistory, FiniteAge, Redshift, Combine, OOutro] : p.sceneSet === 'sun' ? [SunHook, Barrier, History, Tunnel, Gamow, Rare, Scale, SunOutro] : [Hook, Node, Ergo, Penrose, Jet, Probe, Outro];
  const pres = (k: Props['transitions'][number]['kind']): any => k === 'fade' ? fade() : k === 'wipe' ? wipe({direction: 'from-left'}) : k === 'slide-up' ? slide({direction: 'from-bottom'}) : slide({direction: 'from-right'});
  const items: React.ReactNode[] = [];
  p.beats.forEach((b, i) => {
    const Scene = scenes[i];
    const last = i === p.beats.length - 1;
    const tNext = last ? 0 : Math.round(p.transitions[i].frames * k);
    const base = fr(b.endMs) - fr(b.startMs);
    const dur = base + tNext + (last ? 0 : 0);
    items.push(
      <TransitionSeries.Sequence key={`s${i}`} durationInFrames={dur}>
        <SceneFrame Scene={Scene} w={width} h={height} k={k} L={p.labels} durF={dur / k} seed={i + 1} />
      </TransitionSeries.Sequence>
    );
    if (!last) items.push(<TransitionSeries.Transition key={`t${i}`} presentation={pres(p.transitions[i].kind)} timing={p.transitions[i].kind === 'slide-left' || p.transitions[i].kind === 'slide-up' ? springTiming({durationInFrames: tNext, config: {damping: 200}}) : linearTiming({durationInFrames: tNext})} />);
  });
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <TransitionSeries>{items}</TransitionSeries>
      <Captions p={p} />
    </AbsoluteFill>
  );
};

const SceneFrame: React.FC<{Scene: React.FC<any>; w: number; h: number; k: number; L: Record<string, string>; durF: number; seed: number}> = ({Scene, w, h, k, L, durF, seed}) => {
  const f = useCurrentFrame() / k;
  const push = 1 + 0.025 * Math.min(1, f / Math.max(1, durF)); // slow continuous camera push-in keeps the picture alive between beats
  return (
    <AbsoluteFill style={{background: C.bg}}>
      <AbsoluteFill style={{transform: `scale(${push})`, transformOrigin: '50% 45%'}}>
        <Stars w={w} h={h} f={f} seed={seed} />
        <Scene f={f} w={w} h={h} fps={30} L={L} durF={durF} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <Composition
    id="Explainer"
    component={Explainer}
    fps={30}
    width={1920}
    height={1080}
    durationInFrames={900}
    defaultProps={{width: 1920, height: 1080, fps: 30, durationMs: 30000, beats: [{startMs: 0, endMs: 30000}], phrases: [], labels: {}, transitions: []} as Props}
    calculateMetadata={({props}) => ({durationInFrames: Math.round((props.durationMs / 1000) * props.fps), fps: props.fps, width: props.width, height: props.height})}
  />
);
