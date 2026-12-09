import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {LF3, Cover, FPS} from './LF3';
import {DISPLAY, MONO, P, Hand} from './ui';
import H from './hook.json';
type Any = any; // eslint-disable-line @typescript-eslint/no-explicit-any
const D = H as Any;
export const HOOK_TOTAL = D.total as number;
const c01 = (k: number) => Math.min(Math.max(k, 0), 1);
const easeOut = (k: number) => 1 - Math.pow(1 - c01(k), 3);
const Punch: React.FC<{children: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame(); const k = easeOut(f / 7);
  return <AbsoluteFill style={{transform: `scale(${1.07 - 0.07 * k})`}}>{children}</AbsoluteFill>;
};
// rewind: the clock runs back from the end of the video to the start, then we cut to the intro
const RewindCard: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const bar = 1 - Math.pow(c01(t / 1.7), 1.6);
  const secs = (D.mainTotal ?? 900) * bar;  // clock winds back from the end of the main edit
  const out = c01((t - (D.card - 0.25)) / 0.25);
  const tc = `${String(Math.floor(secs / 60)).padStart(2, '0')}:${String(Math.floor(secs % 60)).padStart(2, '0')}`;
  const jit = Math.floor(t * 24) % 2 ? 1.5 : -1.5; // tape wobble while it rewinds
  return (
    <AbsoluteFill style={{background: P.ink, opacity: 1 - out}}>
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, backgroundSize: '384px 384px', opacity: 0.35, mixBlendMode: 'screen'}} />
      <div style={{position: 'absolute', left: 150, top: 250, fontFamily: MONO, fontSize: 30, color: P.accent, display: 'flex', alignItems: 'center', gap: 16}}>
        <svg width={44} height={26} viewBox="0 0 44 26"><path d="M22 2 L4 13 L22 24 Z M42 2 L24 13 L42 24 Z" fill={P.accent} /></svg>rewind
      </div>
      <div style={{position: 'absolute', left: 140, top: 300, fontFamily: DISPLAY, fontWeight: 800, fontSize: 300, lineHeight: 1, letterSpacing: -14, color: P.paper, fontVariantNumeric: 'tabular-nums', transform: `translateX(${bar > 0.02 ? jit : 0}px)`}}>{tc}</div>
      <div style={{position: 'absolute', left: 150, right: 150, top: 640, height: 3, background: 'rgba(246,243,236,0.18)'}}>
        <div style={{position: 'absolute', left: `${100 * bar}%`, top: -14, width: 3, height: 31, background: P.accent}} />
        <div style={{width: `${100 * bar}%`, height: 3, background: P.accent}} />
      </div>
      <div style={{position: 'absolute', left: 150, top: 700}}><Hand k={(t - 0.35) / 0.7} color={P.hl} size={96} rot={-3}>{D.rewindLabel ?? `${Math.floor((D.mainTotal ?? 900) / 60)} minutes earlier…`}</Hand></div>
    </AbsoluteFill>
  );
};
const Headline: React.FC<{words: string[]}> = ({words}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 90, bottom: 100, display: 'flex', gap: 34, alignItems: 'baseline'}}>
      {words.map((w, i) => { const k = easeOut((f - 3 - i * 6) / 6); const hl = w.startsWith('^^'); const tx = hl ? w.slice(2, -2) : w; return (
        <span key={i} style={{position: 'relative', fontFamily: DISPLAY, fontWeight: 800, fontSize: 168, letterSpacing: -7, lineHeight: 1, color: P.marker,
          textShadow: '0 4px 30px rgba(0,0,0,0.5)', opacity: k, transform: `translateY(${(1 - k) * 40}px)`, display: 'inline-block'}}>{tx}
          {hl && <svg viewBox="0 0 100 10" preserveAspectRatio="none" style={{position: 'absolute', left: -4, width: 'calc(100% + 8px)', bottom: -16, height: 22, overflow: 'visible'}}>
            <path d="M1,6 Q45,1 99,4" fill="none" stroke={P.hl} strokeWidth={4} strokeLinecap="round" pathLength={1} strokeDasharray={`${c01((f - 16) / 6)} 1.01`} /></svg>}
        </span>
      ); })}
    </div>
  );
};
export const Hook: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill style={{background: '#111'}}>
      <Audio src={staticFile('audio/hook_mix.wav')} />
      {D.clips.map((c: Any, i: number) => (
        <Sequence key={i} from={Math.round(c.at * FPS)} durationInFrames={c.frames + (i < D.clips.length - 1 ? Math.round((D.clips[i + 1].at - c.at) * FPS) - c.frames : Math.round((D.cardAt - c.at) * FPS) - c.frames)}>
          <Punch>
            {c.face ? <AbsoluteFill><OffthreadVideo src={staticFile('camera_plate.mp4')} startFrom={Math.round(c.src * FPS)} muted style={{width: 1920, height: 1080}} />
              <AbsoluteFill style={{background: 'linear-gradient(transparent 55%, rgba(0,0,0,0.45))'}} /><Headline words={c.headline} /></AbsoluteFill>
              : <Sequence from={-Math.round(c.src * FPS)}><LF3 mute noCover /></Sequence>}
          </Punch>
          <div style={{position: 'absolute', left: 40, top: 34, fontFamily: MONO, fontSize: 21, color: P.paper, background: P.pen, padding: '7px 14px 8px'}}>coming up</div>
        </Sequence>
      ))}
      <Sequence from={Math.round(D.cardAt * FPS)}><RewindCard /></Sequence>
      {t < 0.6 && <Cover t={t} />}
    </AbsoluteFill>
  );
};
