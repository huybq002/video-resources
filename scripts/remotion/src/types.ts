export type Phrase = {text: string; startMs: number; endMs: number};
export type Props = {
  width: number; height: number; fps: number; durationMs: number;
  beats: {startMs: number; endMs: number}[];
  phrases: Phrase[];
  labels: Record<string, string>;
  sceneSet?: string;
  transitions: {kind: 'fade' | 'slide-left' | 'slide-up' | 'wipe'; frames: number; reason: string}[];
};
