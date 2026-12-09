import React from 'react';
import {loadFont as loadDisplay} from '@remotion/google-fonts/BricolageGrotesque';
import {loadFont as loadBody} from '@remotion/google-fonts/SchibstedGrotesk';
import {loadFont as loadPlexMono} from '@remotion/google-fonts/IBMPlexMono';
import {loadFont as loadHand} from '@remotion/google-fonts/Kalam';

// "Marked-up field notes": printed matter (tickets, tables, tags) on notebook paper, then a person goes over it
// with a red pen, a highlighter and a marker. The hand layer is the signature; everything printed stays quiet.
export const {fontFamily: DISPLAY} = loadDisplay('normal', {weights: ['600', '700', '800'], subsets: ['latin']});
export const {fontFamily: BODY} = loadBody('normal', {weights: ['400', '500', '600', '700'], subsets: ['latin']});
export const {fontFamily: MONO} = loadPlexMono('normal', {weights: ['400', '500'], subsets: ['latin']});
export const {fontFamily: HAND} = loadHand('normal', {weights: ['400', '700'], subsets: ['latin']});

export const P = {
  paper: '#F6F3EC', sheet: '#FCFBF7', card: '#FCFBF7', ink: '#173E34', text: '#22302A', muted: '#6B736D', rule: '#D8D1C3',
  accent: '#B9D58E', accentInk: '#3E6B2E', warn: '#B5352A', hl: '#F9DA6B', pen: '#C23A2E', penOnDark: '#FF7A66', marker: '#FBF7EC',
};

// strip emoji: the hand layer carries the tone instead
export const clean = (s: string) => (s ?? '').replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}▶◀]/gu, '').replace(/\s{2,}/g, ' ').trim();

const rng = (seed: number) => { let s = (seed * 2654435761) % 4294967296; return () => { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }; };
const smoothPath = (pts: number[][]) => {
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
  for (let i = 1; i < pts.length - 1; i++) {
    const mx = (pts[i][0] + pts[i + 1][0]) / 2, my = (pts[i][1] + pts[i + 1][1]) / 2;
    d += ` Q${pts[i][0].toFixed(1)},${pts[i][1].toFixed(1)} ${mx.toFixed(1)},${my.toFixed(1)}`;
  }
  const l = pts[pts.length - 1]; return d + ` L${l[0].toFixed(1)},${l[1].toFixed(1)}`;
};
// a hand-drawn loop: starts top-left, goes round a bit more than once, slightly off-centre each pass
export const roughEllipse = (cx: number, cy: number, rx: number, ry: number, seed = 1) => {
  const r = rng(seed), n = 46, turns = 1.13, a0 = -2.3 + r() * 0.4, pts: number[][] = [];
  const dx = (r() - 0.5) * rx * 0.08, dy = (r() - 0.5) * ry * 0.12;
  for (let i = 0; i <= n; i++) {
    const u = i / n, a = a0 + u * turns * 2 * Math.PI, w = 1 + 0.035 * Math.sin(u * 9 + seed) + (r() - 0.5) * 0.012;
    pts.push([cx + dx * u + rx * w * Math.cos(a), cy + dy * u + ry * w * Math.sin(a)]);
  }
  return smoothPath(pts);
};
export const roughLine = (x1: number, y1: number, x2: number, y2: number, seed = 1, bow = 0.04) => {
  const r = rng(seed), L = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / (L || 1), ny = (x2 - x1) / (L || 1), b = (r() - 0.3) * bow * L;
  return `M${x1},${y1} Q${(x1 + x2) / 2 + nx * b},${(y1 + y2) / 2 + ny * b} ${x2},${y2}`;
};
export const roughArrow = (x1: number, y1: number, x2: number, y2: number, seed = 1, bend = 0.25) => {
  const L = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
  const cx = (x1 + x2) / 2 + nx * bend * L, cy = (y1 + y2) / 2 + ny * bend * L;
  const ang = Math.atan2(y2 - cy, x2 - cx), h = Math.min(34, L * 0.22), r = rng(seed);
  const a1 = ang + Math.PI * (0.82 + r() * 0.04), a2 = ang - Math.PI * (0.8 + r() * 0.04);
  return {shaft: `M${x1},${y1} Q${cx},${cy} ${x2},${y2}`, head: `M${x2 + h * Math.cos(a1)},${y2 + h * Math.sin(a1)} L${x2},${y2} L${x2 + h * Math.cos(a2)},${y2 + h * Math.sin(a2)}`};
};

// one pen stroke that draws itself in (k: 0..1)
export const Stroke: React.FC<{d: string; k: number; color?: string; width?: number; opacity?: number}> = ({d, k, color = P.pen, width = 5, opacity = 0.92}) => (
  k <= 0 ? null : <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={`${Math.min(1, k)} 1.01`} opacity={opacity} />
);
// the svg canvas for pen marks: absolute, full frame, never blocks
export const Ink: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none', ...style}}>{children}</svg>
);
// handwriting that writes itself left to right (k: 0..1)
export const Hand: React.FC<{children: React.ReactNode; k: number; color?: string; size?: number; rot?: number; style?: React.CSSProperties; shadow?: boolean}> = ({children, k, color = P.pen, size = 44, rot = -2, style, shadow}) => (
  <div style={{fontFamily: HAND, fontWeight: 700, fontSize: size, lineHeight: 1.05, color, whiteSpace: 'nowrap', transform: `rotate(${rot}deg)`, clipPath: `inset(-20% ${(1 - Math.min(1, k)) * 100}% -20% -5%)`,
    textShadow: shadow ? '0 2px 3px rgba(0,0,0,0.35), 0 6px 22px rgba(0,0,0,0.45)' : undefined, ...style}}>{children}</div>
);
