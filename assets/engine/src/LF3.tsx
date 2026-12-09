import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {BODY, DISPLAY, HAND, MONO, P, Hand, Ink, Stroke, clean, roughArrow, roughEllipse, roughLine} from './ui';
import SHOTS from '../public/shots/shots.json';
import LOGOS from './logos.json';
import LF from './lf3.json';

// Agent drift long-form v3: piece-to-camera footage under architecture motion graphics.
// Camera morphs between full frame, a circle inset (A2UI style) and a side split; visuals pull out slowly from a detail.
const SANS = BODY;
export const FPS = 24;
type Any = any; // eslint-disable-line @typescript-eslint/no-explicit-any
const D = LF as Any;
export const TOTAL = D.total as number;
const SH = SHOTS as Any;
const LG = LOGOS as Any;

const DK = {bg: '#0E1A15', bar: '#0A1410', line: '#1E2E27', text: '#E4E0D5', dim: '#5E6E66', kw: '#B9D58E', str: '#F2C879', num: '#F09A7A', fn: '#8FC1E8', com: '#7C8C84'};
const TONE: Record<string, [string, string]> = {ink: [P.ink, P.paper], accent: [P.accent, P.ink], warn: [P.warn, '#fff'], ok: [P.accentInk, '#fff'], ghost: [P.sheet, P.ink], hl: [P.hl, P.ink]};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const c01 = (k: number) => Math.min(Math.max(k, 0), 1);
const easeOut = (k: number) => 1 - Math.pow(1 - c01(k), 3);
const easeInOut = (k: number) => { k = c01(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const smooth = (k: number) => { k = c01(k); return k * k * (3 - 2 * k); };
const k01 = (t: number, a: number, d = 0.33) => easeOut((t - a) / d);

const Rich: React.FC<{text: string; dark?: boolean}> = ({text, dark}) => {
  const parts = clean(text).split(/(\*\*[^*]+\*\*|==[^=]+==|\+\+[^+]+\+\+|\^\^[^^]+\^\^|`[^`]+`)/g).filter(Boolean);
  return <>{parts.map((p, i) => {
    if (p.startsWith('**')) return <b key={i} style={{color: dark ? P.paper : P.ink, fontWeight: 700}}>{p.slice(2, -2)}</b>;
    if (p.startsWith('==')) return <b key={i} style={{color: dark ? '#F09A7A' : P.warn, fontWeight: 700}}>{p.slice(2, -2)}</b>;
    if (p.startsWith('++')) return <b key={i} style={{color: dark ? P.accent : P.accentInk, fontWeight: 700}}>{p.slice(2, -2)}</b>;
    if (p.startsWith('^^')) return <span key={i} style={{background: `linear-gradient(transparent 52%, ${P.hl} 52%)`, padding: '0 4px'}}>{p.slice(2, -2)}</span>;
    if (p.startsWith('`')) return <span key={i} style={{fontFamily: MONO, fontSize: '0.82em', background: dark ? '#1E2E27' : '#ECE6D8', padding: '1px 9px', borderRadius: 3}}>{p.slice(1, -1)}</span>;
    return <React.Fragment key={i}>{p}</React.Fragment>;
  })}</>;
};
const Kicker: React.FC<{text: string; color?: string; size?: number}> = ({text, color = P.muted, size = 24}) => (
  text ? <div style={{fontFamily: MONO, fontWeight: 400, fontSize: size, color}}>{clean(text)}</div> : null
);
const Heading: React.FC<{s: Any; t: number}> = ({s, t}) => {
  if (!s.title) return null;
  const cur = s.titles ? ([...s.titles].reverse().find((x: Any) => t >= x[0]) ?? [0, s.kicker, s.title]) : [0, s.kicker, s.title];
  const k = k01(t, s.from, 0.4);
  return (
    <div style={{position: 'absolute', left: 110, right: 110, top: 78, opacity: k, transform: `translateY(${(1 - k) * 10}px)`}}>
      <Kicker text={cur[1]} />
      <div style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 62, letterSpacing: -2, color: P.ink, marginTop: 6, lineHeight: 1.04}}><Rich text={cur[2]} /></div>
    </div>
  );
};
const Chip: React.FC<{text: string; tone: string; style?: React.CSSProperties}> = ({text, tone, style}) => {
  const [bg, fg] = TONE[tone] ?? TONE.ink;
  return <span style={{fontFamily: MONO, fontWeight: 500, fontSize: 22, color: fg, background: bg, padding: '5px 11px', borderRadius: 2, whiteSpace: 'nowrap', ...style}}>{clean(text)}</span>;
};
const Grid: React.FC = () => (
  <AbsoluteFill style={{background: P.paper}}>
    <AbsoluteFill style={{backgroundImage: 'radial-gradient(rgba(23,62,52,0.16) 1.3px, transparent 1.6px)', backgroundSize: '40px 40px', backgroundPosition: '20px 20px'}} />
    <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, backgroundSize: '384px 384px', opacity: 0.55, mixBlendMode: 'multiply'}} />
  </AbsoluteFill>
);

// slow pull-out from a detail to the whole frame (A2UI style)
const pullXf = (s: Any, t: number) => {
  const p = s.pull; if (!p) return undefined;
  const k = smooth((t - (p.at ?? s.from)) / (p.d ?? 3.5));
  const z = p.z0 + (1 - p.z0) * k;
  const fx = p.fx + (960 - p.fx) * k, fy = p.fy + (540 - p.fy) * k;
  return `translate(${960 - fx * z}px, ${540 - fy * z}px) scale(${z})`;
};
const Stage: React.FC<{s: Any; t: number; children: React.ReactNode}> = ({s, t, children}) => (
  <AbsoluteFill>
    <Grid />
    <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transformOrigin: '0 0', transform: pullXf(s, t)}}>{children}</div>
  </AbsoluteFill>
);

// ---------- evidence, full width: the page fills the frame, starts on the line, highlighter sweeps, slow pull-out ----------
const Marker: React.FC<{rects: Any[]; k: number; sc: number; ox: number; oy: number}> = ({rects, k, sc, ox, oy}) => <>{rects.map((r: Any, ri: number) => {
  const kk = easeOut(c01(k * rects.length - ri));
  if (kk <= 0) return null;
  return <div key={ri} style={{position: 'absolute', left: ox + (r.x - 8) * sc, top: oy + (r.y + r.h * 0.04) * sc, width: (r.w + 16) * sc * kk, height: r.h * 0.96 * sc, background: P.hl, mixBlendMode: 'multiply', opacity: 0.9, borderRadius: 4 * sc}} />;
})}</>;
const Evidence: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const meta = SH[s.img];
  if (s.layout === 'card') return <EvidenceCard s={s} t={t} />;
  const base = 1920 / meta.w;
  const tg = meta.targets?.[s.focus ?? 0];
  const rs = tg?.rects ?? [];
  const cx = rs.length ? (Math.min(...rs.map((r: Any) => r.x)) + Math.max(...rs.map((r: Any) => r.x + r.w))) / 2 : meta.w / 2;
  const cy = rs.length ? (Math.min(...rs.map((r: Any) => r.y)) + Math.max(...rs.map((r: Any) => r.y + r.h))) / 2 : meta.h / 2;
  const pa = s.pullAt ?? s.from + 1.2, pd = s.pullDur ?? 4;
  const k = smooth((t - pa) / pd);
  const span = rs.length ? Math.max(...rs.map((r: Any) => r.x + r.w)) - Math.min(...rs.map((r: Any) => r.x)) : meta.w;
  const z0 = Math.max(1.15, Math.min(s.z0 ?? 1.6, (meta.w * 0.86) / span));
  const z = z0 + ((s.z1 ?? 1.08) - z0) * k;
  const sc = base * z;
  const fx = cx + (meta.w / 2 - cx) * k * 0.6, fy = cy + (meta.h * 0.45 - cy) * k * 0.4;
  let ox = 960 - fx * sc, oy = 500 - fy * sc;
  ox = Math.min(0, Math.max(1920 - meta.w * sc, ox)); oy = Math.min(0, Math.max(1080 - meta.h * sc, oy));
  return (
    <AbsoluteFill style={{background: '#fff', overflow: 'hidden'}}>
      <Img src={staticFile(`shots/${s.img}.png`)} style={{position: 'absolute', left: ox, top: oy, width: meta.w * sc, height: meta.h * sc, maxWidth: 'none'}} />
      {(s.hl ?? []).map((h: Any, hi: number) => {
        const tgt = meta.targets?.[h.i]; if (!tgt) return null;
        return <Marker key={hi} rects={tgt.rects} k={(t - h.at) / (h.d ?? 0.7)} sc={sc} ox={ox} oy={oy} />;
      })}
      <div style={{position: 'absolute', left: 40, top: 34, opacity: k01(t, s.from + 0.2), background: P.ink, padding: '7px 14px 8px', fontFamily: MONO, fontSize: 21, color: P.paper}}>
        <span style={{color: P.accent}}>source</span>&nbsp;&nbsp;{s.source}
      </div>
      {s.claim && <Claim s={s} t={t} />}
    </AbsoluteFill>
  );
};
// a short claim bar that slides up after the pull-out (bottom-left, clear of the circle)
const Claim: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const at = s.claimAt ?? (s.pullAt ?? s.from + 1.2) + 1.2;
  const k = k01(t, at, 0.45); if (k <= 0) return null;
  return <div style={{position: 'absolute', left: 40, bottom: 44, maxWidth: 1300, background: P.ink, color: P.paper, padding: '18px 28px 20px', fontFamily: DISPLAY, fontWeight: 700, fontSize: 42, letterSpacing: -0.8, lineHeight: 1.15, clipPath: `inset(0 ${(1 - k) * 100}% 0 0)`}}><Rich text={s.claim} dark /></div>;
};
const EvidenceCard: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const meta = SH[s.img];
  const PW = 880, PH = 860, PX = 940, PY = 110;
  const tg = meta.targets?.[0];
  const cy = tg ? tg.rects[0].y : meta.h / 2;
  const z = 1 + 0.35 * (1 - smooth((t - (s.pullAt ?? s.from + 1.5)) / 3.5));
  const sc = (PW / meta.w) * z;
  let ox = PW / 2 - meta.w / 2 * sc, oy = PH * 0.42 - cy * sc;
  ox = Math.min(0, Math.max(PW - meta.w * sc, ox)); oy = Math.min(0, Math.max(PH - meta.h * sc, oy));
  return (
    <AbsoluteFill>
      <Grid />
      <div style={{position: 'absolute', left: 110, top: 250, width: 760}}>
        <Kicker text={s.source} />
        <div style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 66, lineHeight: 1.02, letterSpacing: -2.2, color: P.ink, marginTop: 14, opacity: k01(t, s.from + 0.2)}}><Rich text={s.title} /></div>
        {s.logo && <div style={{marginTop: 40, display: 'inline-block', background: P.sheet, border: `1.5px solid ${P.rule}`, padding: '18px 26px', opacity: k01(t, s.from + 0.6)}}><Img src={staticFile(`logos/${s.logo}.png`)} style={{height: 60, width: 60 * LG[s.logo][0] / LG[s.logo][1]}} /></div>}
      </div>
      <div style={{position: 'absolute', left: PX, top: PY, width: PW, height: PH, overflow: 'hidden', background: '#fff', border: `1.5px solid ${P.rule}`, boxShadow: '0 1px 0 rgba(23,62,52,0.06), 0 18px 40px -22px rgba(23,62,52,0.35)'}}>
        <Img src={staticFile(`shots/${s.img}.png`)} style={{position: 'absolute', left: ox, top: oy, width: meta.w * sc, height: meta.h * sc, maxWidth: 'none'}} />
        {(s.hl ?? []).map((h: Any, hi: number) => { const tgt = meta.targets?.[h.i]; return tgt ? <Marker key={hi} rects={tgt.rects} k={(t - h.at) / 0.7} sc={sc} ox={ox} oy={oy} /> : null; })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- architecture diagram: nodes land, curved dotted wires draw, dashes travel along them ----------
const anchor = (a: Any, b: Any) => {
  const acx = a.x + a.w / 2, acy = a.y + a.h / 2, bcx = b.x + b.w / 2, bcy = b.y + b.h / 2;
  if (Math.abs(bcx - acx) > Math.abs(bcy - acy) * 1.2) { const d = Math.sign(bcx - acx); return {h: true, p: [[acx + (d * a.w) / 2, acy], [bcx - (d * b.w) / 2, bcy]]}; }
  const d = Math.sign(bcy - acy); return {h: false, p: [[acx, acy + (d * a.h) / 2], [bcx, bcy - (d * b.h) / 2]]};
};
const curve = (a: Any, b: Any) => {
  const {h, p: [[x1, y1], [x2, y2]]} = anchor(a, b);
  const d = `M${x1},${y1} C${h ? (x1 + x2) / 2 : x1},${h ? y1 : (y1 + y2) / 2} ${h ? (x1 + x2) / 2 : x2},${h ? y2 : (y1 + y2) / 2} ${x2},${y2}`;
  return {d, x1, y1, x2, y2};
};
const bez = (c: Any, u: number) => { // point on the cubic used by curve()
  const m = /M([\d.-]+),([\d.-]+) C([\d.-]+),([\d.-]+) ([\d.-]+),([\d.-]+) ([\d.-]+),([\d.-]+)/.exec(c.d)!.slice(1).map(Number);
  const q = 1 - u;
  return [q * q * q * m[0] + 3 * q * q * u * m[2] + 3 * q * u * u * m[4] + u * u * u * m[6], q * q * q * m[1] + 3 * q * q * u * m[3] + 3 * q * u * u * m[5] + u * u * u * m[7]];
};
const Node: React.FC<{n: Any; s: Any; t: number}> = ({n, s, t}) => {
  const k = k01(t, n.at, 0.35);
  if (k <= 0) return null;
  const st = [...(s.states ?? [])].reverse().find((x: Any) => x.node === n.id && t >= x.at);
  const tone = st?.tone ?? n.tone;
  const border = tone === 'warn' ? P.warn : tone === 'ok' ? P.accentInk : st?.hot || n.hot ? P.ink : P.rule;
  const bump = st ? 1 + 0.05 * Math.sin(c01((t - st.at) / 0.3) * Math.PI) : 1;
  return (
    <div style={{position: 'absolute', left: n.x, top: n.y, width: n.w, height: n.h, boxSizing: 'border-box', background: n.dark ? P.ink : P.sheet, border: `${border === P.rule ? 2 : 3}px ${n.dashed ? 'dashed' : 'solid'} ${border === P.rule ? '#BFB6A4' : border}`, borderRadius: 3,
      padding: '16px 22px', opacity: k, transform: `translateY(${(1 - k) * 14}px) scale(${(0.96 + 0.04 * k) * bump})`, display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
      {n.icon && <div style={{fontFamily: MONO, fontSize: 19, color: n.dark ? P.accent : P.muted, marginBottom: 6}}>{clean(n.icon).toLowerCase()}</div>}
      <div style={{fontFamily: DISPLAY, fontWeight: 700, fontSize: n.big ? 40 : 32, letterSpacing: -0.6, color: n.dark ? P.paper : P.ink, lineHeight: 1.08}}>{clean(st?.title ?? n.title)}</div>
      {(st?.sub ?? n.sub) && <div style={{fontFamily: SANS, fontSize: 22, color: n.dark ? 'rgba(246,243,236,0.7)' : P.muted, marginTop: 6, lineHeight: 1.25}}>{st?.sub ?? n.sub}</div>}
      {(n.lines ?? []).filter((l: Any) => t >= l.at).map((l: Any, i: number) => <div key={i} style={{fontFamily: MONO, fontSize: 19, color: l.tone === 'warn' ? P.warn : l.tone === 'ok' ? P.accentInk : P.text, marginTop: 6, opacity: k01(t, l.at, 0.2)}}>{l.text}</div>)}
      {st?.badge && <Chip text={st.badge} tone={st.tone ?? 'accent'} style={{position: 'absolute', right: -10, top: -20, transform: 'rotate(2deg)'}} />}
    </div>
  );
};
const Diagram: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const N: Record<string, Any> = Object.fromEntries(s.nodes.map((n: Any) => [n.id, n]));
  return (
    <Stage s={s} t={t}>
      <Heading s={s} t={t} />
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
        {s.edges.map((e: Any, i: number) => {
          const c = curve(N[e.a], N[e.b]);
          const k = easeInOut((t - e.at) / 0.6);
          if (k <= 0) return null;
          const warn = e.warnAt !== undefined && t >= e.warnAt;
          const col = warn ? P.warn : P.ink;
          const flowing = e.flow !== false && k >= 1 && (e.flowTo === undefined || t < e.flowTo);
          const ph = ((t - e.at) / (e.period ?? 1.6)) % 1;
          return <g key={i}>
            <path d={c.d} fill="none" stroke={col} strokeOpacity={0.55} strokeWidth={2.5} strokeDasharray={k < 1 ? `${k} 1` : '0.006 0.012'} strokeLinecap="round" pathLength={1} />
            {flowing && <path d={c.d} fill="none" stroke={warn ? P.warn : '#2F5D8A'} strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray="0.09 1" strokeDashoffset={-ph * 1.09 + 0.09} />}
            {k >= 1 && <circle cx={c.x2} cy={c.y2} r={6} fill={col} />}
            {e.label && k >= 1 && <text x={(c.x1 + c.x2) / 2} y={(c.y1 + c.y2) / 2 - 16} textAnchor="middle" fontFamily={MONO} fontSize={20} fill={P.muted}>{e.label}</text>}
          </g>;
        })}
      </svg>
      {s.nodes.map((n: Any) => <Node key={n.id} n={n} s={s} t={t} />)}
      {(s.packets ?? []).map((pk: Any, i: number) => {
        if (t < pk.s || t > pk.e) return null;
        const c = curve(N[pk.a], N[pk.b]);
        const [x, y] = bez(c, easeInOut((t - pk.s) / (pk.e - pk.s)));
        const o = interpolate(t, [pk.s, pk.s + 0.12, pk.e - 0.12, pk.e], [0, 1, 1, 0], clamp);
        return <div key={i} style={{position: 'absolute', left: x, top: y, transform: 'translate(-50%,-50%)', opacity: o}}><Chip text={pk.label} tone={pk.tone ?? 'ink'} style={{fontSize: 21}} /></div>;
      })}
      {(s.counters ?? []).filter((c: Any) => t >= c.at).map((c: Any, i: number) => {
        const v = Math.round(interpolate(t, [c.at, c.at + c.dur], [c.from, c.to], clamp));
        return <div key={i} style={{position: 'absolute', left: c.x, top: c.y, fontFamily: MONO, fontSize: 26, color: P.ink, background: P.sheet, padding: '10px 18px', borderTop: `3px solid ${P.ink}`}}>{c.label} <b>{v.toLocaleString('en-GB')}{c.suffix ?? ''}</b></div>;
      })}
      <Notes s={s} t={t} />
    </Stage>
  );
};
const Notes: React.FC<{s: Any; t: number}> = ({s, t}) => <>{(s.notes ?? []).filter((n: Any) => t >= n.at && t < (n.to ?? 1e9)).map((n: Any, i: number) => (
  <div key={i} style={{position: 'absolute', left: n.x ?? 110, top: n.y ?? 930, maxWidth: n.w ?? 1250, fontFamily: SANS, fontSize: n.size ?? 32, lineHeight: 1.3, color: P.text, opacity: k01(t, n.at, 0.3), transform: `translateY(${(1 - k01(t, n.at, 0.3)) * 10}px)`, paddingLeft: 46, textIndent: -46}}><span style={{display: 'inline-block', width: 46, textIndent: 0, fontFamily: HAND, fontWeight: 700, color: n.tone === 'warn' ? P.pen : n.tone === 'ok' ? P.accentInk : P.ink}}>→</span><Rich text={n.text} /></div>
))}</>;

// ---------- code, dark mode, typing itself in ----------
const KW = /^(from|import|def|with|as|for|in|if|elif|else|return|range|not|and|or|True|False|None|class|await|async|try|except|raise)$/;
const tokens = (line: string) => {
  const out: [string, string][] = [];
  const re = /(#.*$)|(f?"[^"]*"?|'[^']*'?)|(\b\d[\d_.]*\b)|([A-Za-z_][A-Za-z0-9_]*)|(\s+)|(.)/g;
  let m;
  while ((m = re.exec(line))) {
    if (m[1]) out.push([m[1], 'c']); else if (m[2]) out.push([m[2], 's']); else if (m[3]) out.push([m[3], 'n']);
    else if (m[4]) out.push([m[4], KW.test(m[4]) ? 'k' : line.slice(re.lastIndex).startsWith('(') ? 'f' : 'v']); else out.push([m[0], 'v']);
  }
  return out;
};
const COL: Record<string, React.CSSProperties> = {c: {color: DK.com, fontStyle: 'italic'}, s: {color: DK.str}, n: {color: DK.num}, k: {color: DK.kw, fontWeight: 500}, f: {color: DK.fn}, v: {color: DK.text}};
const Pane: React.FC<{p: Any; t: number}> = ({p, t}) => {
  const fs = p.fontSize ?? 27, lh = fs * 1.6;
  const k = k01(t, p.at ?? 0, 0.4);
  return (
    <div style={{position: 'absolute', left: p.x, top: p.y ?? 210, width: p.w, height: p.h ?? 700, background: DK.bg, borderRadius: 6, overflow: 'hidden', boxShadow: '0 30px 60px -30px rgba(14,26,21,0.6)', opacity: k, transform: `translateY(${(1 - k) * 18}px)`}}>
      <div style={{height: 54, background: DK.bar, display: 'flex', alignItems: 'stretch', fontFamily: MONO, fontSize: 20, color: DK.dim}}>
        <span style={{display: 'flex', alignItems: 'center', padding: '0 24px', background: DK.bg, color: DK.text, fontWeight: 500, borderTop: `2px solid ${DK.kw}`}}>{p.file}</span>
        {p.tag && <span style={{display: 'flex', alignItems: 'center', padding: '0 20px'}}>{p.tag}</span>}
      </div>
      <div style={{padding: '18px 0', position: 'relative'}}>
        {(p.hl ?? []).filter((h: Any) => t >= h.at && t < (h.to ?? 1e9)).map((h: Any, i: number) => (
          <div key={i} style={{position: 'absolute', left: 0, top: 18 + h.from * lh, height: (h.until - h.from + 1) * lh, width: `${100 * easeOut((t - h.at) / 0.35)}%`, background: h.tone === 'warn' ? 'rgba(240,154,122,0.18)' : 'rgba(185,213,142,0.16)', borderLeft: `4px solid ${h.tone === 'warn' ? DK.num : DK.kw}`}} />
        ))}
        {p.lines.map((ln: Any, i: number) => {
          const n = Math.floor(Math.max(0, (t - ln.at) * (p.cps ?? 40)));
          if (t < ln.at) return <div key={i} style={{height: lh}} />;
          const shown = ln.text.slice(0, n);
          const typing = n < ln.text.length;
          return (
            <div key={i} style={{display: 'flex', height: lh, alignItems: 'center', fontFamily: MONO, fontSize: fs, whiteSpace: 'pre', position: 'relative'}}>
              <span style={{width: 62, textAlign: 'right', paddingRight: 22, color: DK.dim, fontSize: fs * 0.78}}>{i + 1}</span>
              {tokens(shown).map(([tx, kk], j) => <span key={j} style={COL[kk]}>{tx}</span>)}
              {typing && <span style={{display: 'inline-block', width: 3, height: fs * 1.15, background: DK.kw, marginLeft: 2}} />}
            </div>
          );
        })}
      </div>
      {(p.outputs ?? []).filter((o: Any) => t >= o.at).length > 0 && (
        <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, borderTop: `1px solid ${DK.line}`, background: DK.bar, padding: '14px 24px', fontFamily: MONO, fontSize: 23, lineHeight: 1.6}}>
          {(p.outputs ?? []).filter((o: Any) => t >= o.at).map((o: Any, i: number) => (
            <div key={i} style={{color: o.tone === 'warn' ? DK.num : o.tone === 'ok' ? DK.kw : DK.text, opacity: k01(t, o.at, 0.2)}}>{o.text}</div>
          ))}
        </div>
      )}
    </div>
  );
};
const Code: React.FC<{s: Any; t: number}> = ({s, t}) => (
  <Stage s={s} t={t}>
    <Heading s={s} t={t} />
    {s.panes.map((p: Any, i: number) => <Pane key={i} p={p} t={t} />)}
    {(s.side ?? []).filter((n: Any) => t >= n.at && t < (n.to ?? 1e9)).map((n: Any, i: number) => (
      <div key={i} style={{position: 'absolute', left: s.sideX ?? 1300, top: n.y, width: 1810 - (s.sideX ?? 1300), fontFamily: SANS, fontSize: 30, lineHeight: 1.3, color: P.text, opacity: k01(t, n.at, 0.3), transform: `translateY(${(1 - k01(t, n.at, 0.3)) * 10}px)`, paddingLeft: 44, textIndent: -44}}><span style={{display: 'inline-block', width: 44, textIndent: 0, fontFamily: HAND, fontWeight: 700, color: n.tone === 'warn' ? P.pen : n.tone === 'ok' ? P.accentInk : P.ink}}>→</span><Rich text={n.text} /></div>
    ))}
    {s.caption && <div style={{position: 'absolute', left: 110, top: 1020, fontFamily: MONO, fontSize: 19, color: P.muted}}>{s.caption}</div>}
  </Stage>
);

// ---------- trace waterfall ----------
const Trace: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const X0 = 700, X1 = 1810, Y0 = 330, RH = 88, ms = (v: number) => X0 + (v / s.totalMs) * (X1 - X0);
  const locked = s.lockAt !== undefined && t >= s.lockAt;
  const lockK = s.lockAt !== undefined ? k01(t, s.lockAt, 0.35) : 0;
  const found = s.findAt !== undefined && t >= s.findAt;
  return (
    <Stage s={s} t={t}>
      <Heading s={s} t={t} />
      <div style={{position: 'absolute', left: 110, top: 240, fontFamily: MONO, fontSize: 23, color: P.muted, opacity: k01(t, s.from)}}>{s.header}</div>
      {s.search && t >= s.search.at && <div style={{position: 'absolute', left: 1100, top: 228, width: 710, height: 52, background: P.sheet, border: `2px solid ${P.ink}`, borderRadius: 2, display: 'flex', alignItems: 'center', padding: '0 18px', fontFamily: MONO, fontSize: 22, color: P.text, opacity: k01(t, s.search.at)}}><span style={{color: P.muted}}>search</span>&nbsp;&nbsp;{s.search.q.slice(0, Math.floor((t - s.search.at) * 22))}</div>}
      {[0, 0.25, 0.5, 0.75, 1].map((f, i) => (
        <div key={i} style={{position: 'absolute', left: ms(f * s.totalMs), top: Y0 - 18, height: s.rows.length * RH + 18, width: 1, background: P.rule}}>
          <div style={{position: 'absolute', top: -30, left: -40, width: 80, textAlign: 'center', fontFamily: MONO, fontSize: 17, color: P.muted}}>{Math.round(f * s.totalMs)}ms</div>
        </div>
      ))}
      {s.rows.map((r: Any, i: number) => {
        const k = k01(t, r.at, 0.3);
        if (k <= 0) return null;
        const grow = easeOut((t - r.at) / 0.5);
        const fail = r.failAt !== undefined && t >= r.failAt;
        const tam = s.tamper && s.tamper.row === i && t >= s.tamper.at;
        const rej = tam && t >= s.tamper.at + 0.9;
        const shake = tam && !rej ? Math.sin((t - s.tamper.at) * 50) * 6 : 0;
        const bg = fail ? P.warn : r.depth === 0 ? P.ink : locked ? '#2E5A4C' : P.accentInk;
        return (
          <div key={i} style={{position: 'absolute', left: 0, top: Y0 + i * RH, width: 1920, height: RH, opacity: k}}>
            <div style={{position: 'absolute', left: 110 + r.depth * 40, top: 24, fontFamily: MONO, fontSize: 25, color: P.ink}}>{r.depth > 0 ? '└ ' : ''}{r.name}</div>
            <div style={{position: 'absolute', left: ms(r.start) + shake, top: 20, height: 46, width: Math.max(4, ((ms(r.start + r.dur) - ms(r.start)) * grow)), background: bg, borderRadius: 2, display: 'flex', alignItems: 'center', paddingLeft: 14, boxSizing: 'border-box', overflow: 'hidden', outline: found && r.depth === 0 ? `4px solid ${P.hl}` : undefined}}>
              <span style={{fontFamily: MONO, fontSize: 19, color: '#fff', whiteSpace: 'nowrap', opacity: grow}}>{fail ? r.failLabel : tam && !rej ? s.tamper.label : r.label}</span>
            </div>
            {rej && <Chip text={s.tamper.rejected} tone="warn" style={{position: 'absolute', left: ms(r.start + r.dur) + 20, top: 30}} />}
          </div>
        );
      })}
      {s.groupAt !== undefined && t >= s.groupAt && (
        <div style={{position: 'absolute', left: 84, top: Y0 - 8, width: 1750, height: s.rows.filter((r: Any) => t >= r.at).length * RH + 10, border: `3px solid ${locked ? P.ink : P.accentInk}`, borderRadius: 3, opacity: k01(t, s.groupAt, 0.3), background: locked ? 'repeating-linear-gradient(135deg, rgba(23,62,52,0.04) 0 14px, transparent 14px 28px)' : 'transparent'}} />
      )}
      {lockK > 0 && (
        <div style={{position: 'absolute', right: 110, top: 160, display: 'flex', alignItems: 'center', gap: 14, opacity: lockK, transform: `scale(${1 + 0.25 * (1 - lockK)})`}}>
          <svg width={40} height={50} viewBox="0 0 34 42"><rect x={3} y={18} width={28} height={22} rx={4} fill={P.ink} /><path d={`M9 18 V12 a8 8 0 0 1 16 0 V${18 - 6 * (1 - lockK)}`} stroke={P.ink} strokeWidth={4} fill="none" /></svg>
          <Chip text={s.lockLabel ?? 'write once · read many'} tone="ink" />
        </div>
      )}
      <Notes s={s} t={t} />
    </Stage>
  );
};

// ---------- drift chart ----------
const Chart: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const X0 = 230, X1 = 1650, Y0 = 860, Y1 = 330;
  const x = (v: number) => X0 + ((v - s.xMin) / (s.xMax - s.xMin)) * (X1 - X0);
  const y = (v: number) => Y0 - ((v - s.yMin) / (s.yMax - s.yMin)) * (Y0 - Y1);
  const pts = s.points.filter((p: Any) => t >= p.at);
  const last = pts[pts.length - 1], nxt = s.points[pts.length];
  const lead = last && nxt ? c01((t - last.at) / (nxt.at - last.at)) : 0;
  const line = pts.map((p: Any) => `${x(p.x)},${y(p.y)}`);
  if (last && nxt) line.push(`${x(last.x + (nxt.x - last.x) * lead)},${y(last.y + (nxt.y - last.y) * lead)}`);
  return (
    <Stage s={s} t={t}>
      <Heading s={s} t={t} />
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        <line x1={X0} y1={Y0} x2={X1} y2={Y0} stroke={P.rule} strokeWidth={2} />
        {s.band && t >= s.band.at && <rect x={X0} y={y(s.band.hi)} width={(X1 - X0) * easeOut((t - s.band.at) / 0.8)} height={y(s.band.lo) - y(s.band.hi)} fill={P.accent} opacity={0.4} />}
        {s.band && t >= s.band.at && <text x={X0 + 16} y={y(s.band.hi) + 30} fontFamily={MONO} fontSize={21} fill={P.accentInk} opacity={k01(t, s.band.at + 0.4)}>{s.band.label}</text>}
        {s.xTicks.map((v: number) => <text key={v} x={x(v)} y={Y0 + 38} textAnchor="middle" fontFamily={MONO} fontSize={20} fill={P.muted}>{s.xFmt.replace('{}', String(v))}</text>)}
        {line.length > 1 && <polyline points={line.join(' ')} fill="none" stroke={P.ink} strokeWidth={4} strokeLinejoin="round" />}
        {pts.map((p: Any, i: number) => <circle key={i} cx={x(p.x)} cy={y(p.y)} r={9 * k01(t, p.at, 0.25)} fill={p.tone === 'warn' ? P.warn : P.ink} />)}
        {s.flag && t >= s.flag.at && <line x1={x(s.flag.x)} y1={Y1 - 20} x2={x(s.flag.x)} y2={Y0} stroke={P.warn} strokeWidth={3} strokeDasharray="8 6" opacity={k01(t, s.flag.at)} />}
      </svg>
      <div style={{position: 'absolute', left: 110, top: 250, fontFamily: MONO, fontSize: 21, color: P.muted}}>{s.yLabel}</div>
      {s.flag && t >= s.flag.at && <div style={{position: 'absolute', left: x(s.flag.x) - 460, top: Y1 - 84, width: 440, display: 'flex', justifyContent: 'flex-end'}}><Hand k={(t - s.flag.at) / 0.5} size={50} rot={-3}>{clean(s.flag.text)}</Hand></div>}
      <Notes s={s} t={t} />
    </Stage>
  );
};

// ---------- steps / ledger / alert / receipt ----------
const Steps: React.FC<{s: Any; t: number}> = ({s, t}) => (
  <Stage s={s} t={t}>
    <Heading s={s} t={t} />
    <div style={{position: 'absolute', left: 110, right: 520, top: 290}}>
      {s.rows.map((r: Any, i: number) => { const k = k01(t, r.at, 0.3); return (
        <div key={i} style={{display: 'flex', alignItems: 'baseline', gap: 40, padding: '22px 0', borderTop: `${i === 0 ? 3 : 1.5}px solid ${i === 0 ? P.ink : P.rule}`, opacity: k, transform: `translateX(${(1 - k) * -16}px)`}}>
          <div style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 58, letterSpacing: -2, color: P.accentInk, width: 44, lineHeight: 1}}>{r.n ?? i + 1}</div>
          <div style={{fontFamily: SANS, fontWeight: 500, fontSize: 48, lineHeight: 1.2, color: P.text}}><Rich text={r.text} /></div>
        </div>
      ); })}
    </div>
    <Notes s={s} t={t} />
  </Stage>
);
const Ledger: React.FC<{s: Any; t: number}> = ({s, t}) => (
  <Stage s={s} t={t}>
    <Heading s={s} t={t} />
    <div style={{position: 'absolute', left: 110, top: 270, width: 1150, borderTop: `3px solid ${P.ink}`}}>
      <div style={{display: 'flex', fontFamily: MONO, fontSize: 20, color: P.muted, padding: '12px 0 14px', borderBottom: `1.5px solid ${P.ink}`}}><span style={{width: 200}}>{s.cols[0]}</span><span style={{width: 260}}>{s.cols[1]}</span><span>{s.cols[2]}</span></div>
      {s.rows.map((r: Any, i: number) => { const k = k01(t, r.at, 0.25); if (k <= 0) return null; return (
        <div key={i} style={{display: 'flex', alignItems: 'center', padding: '18px 0', borderBottom: `1px solid ${P.rule}`, opacity: k}}>
          {r.gap ? <span style={{fontFamily: MONO, fontSize: 20, color: P.muted, width: '100%', textAlign: 'center'}}>{r.gap}</span> : <>
            <span style={{width: 200, fontFamily: MONO, fontSize: 25, color: r.warn ? P.warn : P.text}}>{r.id}</span>
            <span style={{width: 260, fontFamily: DISPLAY, fontWeight: 700, fontSize: 36, letterSpacing: -0.5, color: P.ink}}>{r.amt}</span>
            <span style={{display: 'flex', gap: 14, position: 'relative'}}>{Array.from({length: s.n}).map((_, j) => { const on = j < r.checks; const kj = k01(t, r.at + 0.12 * j, 0.2); return <span key={j} style={{width: 26, height: 26, borderRadius: 13, background: on ? P.ink : 'transparent', border: `3px ${on ? 'solid' : 'dashed'} ${on ? P.ink : P.warn}`, opacity: kj, transform: `scale(${kj})`}} />; })}
              {r.warn && t >= r.at + 0.8 && <svg style={{position: 'absolute', left: -34, top: -26, overflow: 'visible'}} width={s.n * 40 + 60} height={78}><Stroke d={roughEllipse((s.n * 40 + 60) / 2, 39, (s.n * 40) / 2 + 20, 31, i + 3)} k={easeOut((t - r.at - 0.8) / 0.55)} width={4.5} /></svg>}
            </span></>}
        </div>
      ); })}
      <div style={{fontFamily: MONO, fontSize: 19, color: P.muted, paddingTop: 14}}>{s.foot}</div>
    </div>
    <Notes s={s} t={t} />
  </Stage>
);
// the scanner's alert, printed like a ticket: it feeds down, gets stamped, the key line gets circled in red pen
const Alert: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const at = s.cardAt ?? s.from + 0.3;
  const k = easeOut((t - at) / 0.75);
  const [agent, to] = clean(s.meta ?? '').split(' · ');
  const rows: [string, React.ReactNode, number][] = [['route', (to ?? '').replace(/^to:\s*/, ''), at]];
  (s.lines ?? []).forEach((l: Any) => { const m = clean(l.text).match(/^(\S+)\s+(.*)$/); if (m) rows.push([m[1].toLowerCase(), <Rich key={l.at} text={m[2].replace(/\*\*/g, '')} />, l.at]); });
  const last = (s.lines ?? []).at(-1);
  const lastW = last ? clean(last.text).replace(/\*\*/g, '').replace(/^\S+\s+/, '').length * 15.6 : 0;
  const sk = k01(t, at + 0.55, 0.16);
  const W = 1040, teeth = 26;
  const zig = Array.from({length: teeth + 1}).map((_, i) => `${(i * W) / teeth},${i % 2 ? 0 : 16}`).join(' ');
  return (
    <Stage s={s} t={t}>
      <Heading s={s} t={t} />
      <div style={{position: 'absolute', left: 440, top: 236, width: W, clipPath: `inset(-40px -60px ${(1 - k) * 100}% -60px)`, transform: `translateY(${(1 - k) * -50}px)`, filter: 'drop-shadow(0 20px 22px rgba(23,62,52,0.14))'}}>
        <div style={{background: P.sheet, padding: '30px 54px 30px', position: 'relative'}}>
          <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 22, color: P.muted, paddingBottom: 16, borderBottom: `2px dashed ${P.rule}`}}><span>drift-scanner</span><span>{agent}</span></div>
          <div style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 62, lineHeight: 1.0, letterSpacing: -2.2, color: P.ink, marginTop: 24, maxWidth: 760}}>{clean(s.head)}</div>
          <div style={{marginTop: 22, fontFamily: MONO, fontSize: 26, color: P.text}}>
            {rows.map(([a, b, ra], i) => (
              <div key={i} style={{display: 'flex', padding: '7px 0', opacity: k01(t, ra, 0.25), position: 'relative'}}>
                <span style={{width: 170, color: P.muted}}>{a}</span><span style={{fontWeight: 500}}>{b}</span>
                {i === rows.length - 1 && last && <svg style={{position: 'absolute', left: 170 - 26, top: -14, overflow: 'visible'}} width={lastW + 52} height={70}><Stroke d={roughEllipse(lastW / 2 + 26, 33, lastW / 2 + 26, 28, 11)} k={easeOut((t - last.at - 0.45) / 0.5)} width={4.5} /></svg>}
              </div>
            ))}
          </div>
          {s.actions && <div style={{display: 'flex', gap: 14, marginTop: 26, opacity: k01(t, s.actionsAt ?? s.from + 1.5)}}>{s.actions.map((a: string, i: number) => (
            <span key={i} style={{fontFamily: SANS, fontWeight: 600, fontSize: 24, padding: '11px 20px', background: i === 0 ? P.ink : 'transparent', color: i === 0 ? P.paper : P.ink, border: `2px solid ${P.ink}`, borderRadius: 2}}>{a}</span>
          ))}</div>}
          <div style={{position: 'absolute', right: 64, bottom: 40, transform: `rotate(-9deg) scale(${1 + 0.5 * (1 - sk)})`, opacity: sk * 0.86, border: `5px solid ${P.pen}`, borderRadius: 6, padding: '4px 18px 2px', fontFamily: DISPLAY, fontWeight: 800, fontSize: 54, letterSpacing: 3, color: P.pen, mixBlendMode: 'multiply'}}>{clean(s.tag).toUpperCase()}</div>
        </div>
        <svg width={W} height={16} style={{display: 'block'}}><polygon points={`0,0 ${zig} ${W},0`} fill={P.sheet} /></svg>
      </div>
      <Notes s={s} t={t} />
    </Stage>
  );
};

// ---------- side panel next to the speaker (face on the left, words on the right) ----------
const Side: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const k = easeInOut((t - s.from) / 0.45), out = easeInOut((t - (s.to - 0.35)) / 0.35);
  return (
    <div style={{position: 'absolute', left: 1040 + 880 * (1 - k) + 880 * out, top: 0, width: 880, height: 1080, overflow: 'hidden', boxShadow: '-1px 0 0 rgba(23,62,52,0.5)'}}>
      <div style={{position: 'absolute', left: -1040, top: 0, width: 1920, height: 1080}}><Grid /></div>
      <div style={{position: 'absolute', left: 80, right: 70, top: s.top ?? 300}}>
        {s.kicker && <Kicker text={s.kicker} />}
        {(s.lines ?? []).map((l: Any, i: number) => { const kk = k01(t, l.at, 0.35); return (
          <div key={i} style={{fontFamily: l.big ? DISPLAY : SANS, fontWeight: l.big ? 800 : 500, fontSize: l.size ?? (l.big ? 80 : 44), letterSpacing: l.big ? -2.6 : -0.4, lineHeight: l.big ? 1.0 : 1.14, color: l.tone === 'warn' ? P.warn : P.ink, marginTop: i === 0 ? 16 : 26, opacity: l.chip ? 1 : kk, transform: l.chip ? undefined : `translateY(${(1 - kk) * 16}px)`}}>
            {l.chip ? <div style={{position: 'relative', display: 'inline-block', marginTop: 8}}>
              <Hand k={(t - l.at) / 0.5} color={l.tone === 'accent' || l.tone === 'ok' ? P.accentInk : P.pen} size={48} rot={-2}>{clean(l.chip)}</Hand>
              <svg viewBox="0 0 100 10" preserveAspectRatio="none" style={{position: 'absolute', left: 0, right: 0, bottom: -12, width: '100%', height: 14, overflow: 'visible'}}><Stroke d="M1,6 Q50,2 99,5" k={(t - l.at - 0.45) / 0.3} color={l.tone === 'accent' || l.tone === 'ok' ? P.accentInk : P.pen} width={4} /></svg>
            </div> : <Rich text={l.text} />}
          </div>
        ); })}
      </div>
    </div>
  );
};
// asides while full-face: handwritten straight onto the footage (marker), key ones in highlighter with a loop round them
const HandRich: React.FC<{text: string}> = ({text}) => {
  const parts = clean(text).split(/(\*\*[^*]+\*\*|==[^=]+==|\^\^[^^]+\^\^)/g).filter(Boolean);
  return <>{parts.map((p, i) => {
    if (p.startsWith('==')) return <span key={i} style={{color: P.penOnDark}}>{p.slice(2, -2)}</span>;
    if (p.startsWith('^^')) return <span key={i} style={{color: P.hl}}>{p.slice(2, -2)}</span>;
    if (p.startsWith('**')) return <span key={i}>{p.slice(2, -2)}</span>;
    return <React.Fragment key={i}>{p}</React.Fragment>;
  })}</>;
};
const Pops: React.FC<{t: number}> = ({t}) => <>{(D.pops ?? []).filter((p: Any) => t >= p.at && t < p.to).map((p: Any, i: number) => {
  const out = 1 - easeInOut((t - (p.to - 0.25)) / 0.25);
  const kw = (t - p.at) / 0.5;
  const name = !!p.lowerThird;  // pop(..., lowerThird=True): "**Name** · channel" as a lower third
  if (name) { // lower third
    const [who, what] = clean(p.text).replace(/\*\*/g, '').split(' · ');
    return <div key={i} style={{position: 'absolute', left: 90, top: 880, opacity: out}}>
      <div style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 56, letterSpacing: -1.6, color: P.marker, textShadow: '0 2px 18px rgba(0,0,0,0.5)', clipPath: `inset(-20% ${(1 - easeOut(kw)) * 100}% -20% 0)`}}>{who}</div>
      <div style={{fontFamily: MONO, fontSize: 26, color: P.hl, marginTop: 4, textShadow: '0 1px 10px rgba(0,0,0,0.6)', opacity: k01(t, p.at + 0.3)}}>{what}</div>
    </div>;
  }
  const size = (p.size ?? 52) * 1.2;
  return <div key={i} style={{position: 'absolute', left: p.x ?? 1240, top: p.y ?? 760, transform: 'translate(-50%,-50%)', opacity: out}}>
    <div style={{position: 'relative'}}>
      <Hand k={kw} color={p.dark ? P.hl : P.marker} size={size} rot={(p.rot ?? -2) * 0.8} shadow><HandRich text={p.text} /></Hand>
      <svg viewBox="0 0 100 40" preserveAspectRatio="none" style={{position: 'absolute', left: p.dark ? '-9%' : '2%', width: p.dark ? '118%' : '96%', top: p.dark ? '-30%' : '88%', height: p.dark ? '160%' : '26%', overflow: 'visible', filter: 'drop-shadow(0 2px 4px rgba(0,0,0,0.35))'}}>
        {p.dark ? <Stroke d={roughEllipse(50, 20, 50, 20, i + 5)} k={(t - p.at - 0.4) / 0.45} color={P.hl} width={5} opacity={1} />
          : <Stroke d={roughLine(2, 22, 98, 18, i + 2, 0.02)} k={(t - p.at - 0.42) / 0.25} color={P.hl} width={6} opacity={1} />}
      </svg>
    </div>
  </div>;
})}</>;

// chapter card: a big numeral, the move, and where we are among the three (underlined by hand)
const Card: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const exit = easeInOut((t - (s.to - 0.4)) / 0.4);
  const k = k01(t, s.from + 0.1, 0.4);
  const gem = /gem/.test(s.kicker ?? '');
  return (
    <AbsoluteFill style={{background: P.ink, transform: `translateY(${-1080 * exit}px)`}}>
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, backgroundSize: '384px 384px', opacity: 0.35, mixBlendMode: 'screen'}} />
      <div style={{position: 'absolute', left: 110, top: 170, fontFamily: DISPLAY, fontWeight: 800, fontSize: 620, lineHeight: 0.78, letterSpacing: -30, color: P.accent, opacity: k, transform: `translateY(${(1 - k) * 40}px)`}}>{s.act}</div>
      <div style={{position: 'absolute', left: 600, top: 330, opacity: k}}><Kicker text={(s.kicker ?? '').replace(/\s*·\s*the gem/, '')} color={P.accent} size={28} /></div>
      <div style={{position: 'absolute', left: 600, right: 120, top: 380, fontFamily: DISPLAY, fontWeight: 800, fontSize: 116, lineHeight: 0.98, letterSpacing: -4.5, color: P.paper, opacity: k, transform: `translateY(${(1 - k) * 20}px)`}}>{s.title}</div>
      {gem && <div style={{position: 'absolute', left: 1380, top: 250}}><Hand k={(t - s.from - 0.7) / 0.5} color={P.hl} size={64} rot={-8}>the gem</Hand></div>}
      <div style={{position: 'absolute', left: 600, top: 800, display: 'flex', gap: 64}}>
        {D.acts.map((a: string, j: number) => { const cur = j === s.act - 1; return (
          <div key={j} style={{position: 'relative', fontFamily: SANS, fontWeight: cur ? 600 : 500, fontSize: 30, color: cur ? P.paper : 'rgba(246,243,236,0.42)'}}>
            <span style={{fontFamily: MONO, fontSize: 22, marginRight: 12, color: cur ? P.accent : 'rgba(246,243,236,0.35)'}}>{j + 1}</span>{a}
            {cur && <svg viewBox="0 0 100 10" preserveAspectRatio="none" style={{position: 'absolute', left: -6, right: -6, bottom: -18, width: 'calc(100% + 12px)', height: 14, overflow: 'visible'}}><Stroke d="M1,6 Q40,2 99,5" k={(t - s.from - 0.4) / 0.35} color={P.accent} width={5} opacity={1} /></svg>}
          </div>
        ); })}
      </div>
    </AbsoluteFill>
  );
};
const Contents: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const lastIt = s.items[s.items.length - 1];
  const arr = roughArrow(1330, 470, 1252, 556, 4, 0.3);
  return (
  <Stage s={s} t={t}>
    <div style={{position: 'absolute', left: 140, top: 190}}><Kicker text={s.kicker ?? 'In this video'} /></div>
    <div style={{position: 'absolute', left: 140, right: 140, top: 232, fontFamily: DISPLAY, fontWeight: 800, fontSize: 92, letterSpacing: -3.4, color: P.ink, lineHeight: 1.0}}><Rich text={s.title} /></div>
    <div style={{position: 'absolute', left: 140, right: 470, top: 560, display: 'flex', gap: 48}}>
      {s.items.map((it: Any, i: number) => { const k = k01(t, it.at, 0.35); return (
        <div key={i} style={{flex: 1, borderTop: `3px solid ${P.ink}`, paddingTop: 18, opacity: k, transform: `translateY(${(1 - k) * 14}px)`}}>
          <div style={{fontFamily: DISPLAY, fontWeight: 800, fontSize: 64, letterSpacing: -2, lineHeight: 1, color: i === s.items.length - 1 ? P.pen : P.accentInk}}>{i + 1}</div>
          <div style={{fontFamily: DISPLAY, fontWeight: 700, fontSize: 48, letterSpacing: -1.2, color: P.ink, marginTop: 14}}>{it.title}</div>
          <div style={{fontFamily: SANS, fontSize: 28, color: P.muted, marginTop: 8, lineHeight: 1.3}}>{it.sub}</div>
        </div>
      ); })}
    </div>
    <div style={{position: 'absolute', left: 1350, top: 430}}><Hand k={(t - lastIt.at - 0.5) / 0.45} size={52} rot={-6}>the gem</Hand></div>
    <Ink><Stroke d={arr.shaft} k={(t - lastIt.at - 0.95) / 0.3} width={4.5} /><Stroke d={arr.head} k={(t - lastIt.at - 1.25) / 0.15} width={4.5} /></Ink>
    {s.chain && (() => { const a = roughArrow(0, 22, 92, 20, 9, 0.12); return <div style={{position: 'absolute', left: 140, top: 880, display: 'flex', gap: 22, alignItems: 'center', opacity: k01(t, s.chainAt ?? 1e9)}}>
      <Chip text={s.chain[0]} tone="ghost" style={{border: `2px solid ${P.ink}`, fontSize: 24}} />
      <svg width={100} height={44} style={{overflow: 'visible'}}><Stroke d={a.shaft} k={(t - (s.chainAt ?? 1e9) - 0.2) / 0.3} color={P.ink} width={4} /><Stroke d={a.head} k={(t - (s.chainAt ?? 1e9) - 0.5) / 0.15} color={P.ink} width={4} /></svg>
      <Chip text={s.chain[1]} tone="ink" style={{fontSize: 24}} /></div>; })()}
  </Stage>
  );
};
const Sting: React.FC<{s: Any; t: number}> = ({s, t}) => {
  const k = k01(t, s.from, 0.4), k2 = k01(t, s.from + 0.6, 0.4);
  return (
    <Stage s={s} t={t}>
      <div style={{position: 'absolute', left: 140, top: 330, opacity: k}}><Kicker text={s.kicker} /></div>
      <div style={{position: 'absolute', left: 132, top: 360, fontFamily: DISPLAY, fontWeight: 800, fontSize: 210, letterSpacing: -9, lineHeight: 1, color: P.ink, opacity: k, transform: `translateY(${(1 - k) * 16}px)`}}><Rich text={s.title} /></div>
      <div style={{position: 'absolute', left: 140, right: 420, top: 640, fontFamily: SANS, fontSize: 50, lineHeight: 1.25, color: P.text, opacity: k2}}><Rich text={s.line} /></div>
    </Stage>
  );
};
const Cta: React.FC<{s: Any; t: number}> = ({s, t}) => (
  <Stage s={s} t={t}>
    <div style={{position: 'absolute', left: 140, top: 230, opacity: k01(t, s.from)}}><Kicker text={s.kicker ?? 'Over to you'} /></div>
    <div style={{position: 'absolute', left: 140, top: 272, fontFamily: DISPLAY, fontWeight: 800, fontSize: 128, letterSpacing: -5, color: P.ink, opacity: k01(t, s.from + 0.15), lineHeight: 0.98}}><Rich text={s.big} /></div>
    {(s.lines ?? []).map((l: Any, i: number) => <div key={i} style={{position: 'absolute', left: 140, right: 520, top: 560 + i * 78, fontFamily: SANS, fontSize: 46, lineHeight: 1.3, color: P.text, opacity: k01(t, l.at)}}><Rich text={l.text} /></div>)}
    <div style={{position: 'absolute', left: 140, top: 900, fontFamily: DISPLAY, fontWeight: 700, fontSize: 38, letterSpacing: -0.6, color: P.ink, opacity: k01(t, s.from + 0.8)}}>liwu codes <span style={{fontFamily: MONO, fontWeight: 400, fontSize: 28, color: P.muted, letterSpacing: 0}}>chienda.com</span></div>
  </Stage>
);
export const Cover: React.FC<{t: number}> = ({t}) => {
  const c = D.cover; if (t > c.until) return null;
  const out = interpolate(t, [c.until - 0.25, c.until], [1, 0], clamp);
  const arr = roughArrow(860, 800, 1050, 700, 6, -0.3);
  return (
    <AbsoluteFill style={{opacity: out}}>
      <Grid />
      <div style={{position: 'absolute', left: 120, top: 150}}><Kicker text={c.kicker} size={26} /></div>
      <div style={{position: 'absolute', left: 112, top: 192, width: 920, fontFamily: DISPLAY, fontWeight: 800, fontSize: 138, lineHeight: 0.95, letterSpacing: -6, color: P.ink}}>{c.lines.map((l: string, i: number) => <div key={i}><Rich text={l} /></div>)}</div>
      <div style={{position: 'absolute', left: 124, top: 740}}><Hand k={1} size={82} rot={-4}>{c.question}</Hand></div>
      <div style={{position: 'absolute', left: 1080, top: 120, width: 720, height: 780, overflow: 'hidden', border: `1.5px solid ${P.rule}`}}><Img src={staticFile(`logos/${c.img}.png`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></div>
      <div style={{position: 'absolute', left: 1080, top: 920, width: 720, fontFamily: MONO, fontSize: 20, color: P.muted}}>{c.caption}</div>
      <Ink><Stroke d={arr.shaft} k={1} width={5} /><Stroke d={arr.head} k={1} width={5} /></Ink>
    </AbsoluteFill>
  );
};
// red-pen (or green-ink) margin note with a drawn cross / tick
const Moments: React.FC<{t: number}> = ({t}) => <>{(D.moments ?? []).filter((m: Any) => t >= m.at && t < m.at + 1.8).map((m: Any, i: number) => {
  const out = interpolate(t, [m.at + 1.5, m.at + 1.8], [1, 0], clamp);
  const col = m.ok ? P.accentInk : P.pen, kd = (t - m.at) / 0.22;
  const kin = easeOut((t - m.at) / 0.18);
  return <div key={i} style={{position: 'absolute', right: 250, bottom: 1080 - 690, transform: `rotate(-3deg) translateY(${(1 - kin) * -10}px)`, opacity: Math.min(out, kin), display: 'flex', alignItems: 'center', gap: 16, background: P.sheet, padding: '12px 26px 14px 20px', boxShadow: '0 1px 0 rgba(23,62,52,0.08), 0 14px 26px -12px rgba(23,62,52,0.35)'}}>
    <svg width={48} height={48} style={{overflow: 'visible'}}>{m.ok
      ? <Stroke d="M4,26 L18,40 L46,6" k={kd} color={col} width={7} opacity={1} />
      : <><Stroke d="M6,6 L42,44" k={kd * 2} color={col} width={7} opacity={1} /><Stroke d="M42,6 L8,42" k={kd * 2 - 1} color={col} width={7} opacity={1} /></>}</svg>
    <Hand k={(t - m.at - 0.15) / 0.45} color={col} size={52} rot={0}>{clean(m.text)}</Hand>
  </div>;
})}</>;
const Section: React.FC<{t: number; dim: boolean}> = ({t, dim}) => {
  const s = (D.sections ?? []).find((x: Any) => t >= x.from && t < x.to);
  return <>
    {s && !dim && <div style={{position: 'absolute', right: 56, top: 38, fontFamily: MONO, fontSize: 20, color: P.ink, background: 'rgba(246,243,236,0.92)', padding: '4px 10px 5px'}}>{s.label.toLowerCase()}</div>}
    <div style={{position: 'absolute', left: 0, top: 0, height: 4, width: `${(t / TOTAL) * 100}%`, background: P.accentInk, opacity: 0.8}} />
  </>;
};

// ---------- the camera: full frame / circle inset / side split, morphing between them ----------
type Box = {x: number; y: number; w: number; h: number; r: number; k: number; fx: number; fy: number};
const FACE = {x: 968, y: 470};
const CIRC = 370;
const MODE: Record<string, Box> = {
  full: {x: 0, y: 0, w: 1920, h: 1080, r: 0, k: 1, fx: 960, fy: 540},
  fullc: {x: 0, y: 0, w: 1920, h: 1080, r: 0, k: 1, fx: 960, fy: 540},
  side: {x: 0, y: 0, w: 1040, h: 1080, r: 0, k: 1.02, fx: FACE.x, fy: 540},
  circle: {x: 1920 - 56 - CIRC, y: 1080 - 48 - CIRC, w: CIRC, h: CIRC, r: CIRC / 2, k: 0.56, fx: FACE.x, fy: FACE.y},
  circleL: {x: 56, y: 1080 - 48 - CIRC, w: CIRC, h: CIRC, r: CIRC / 2, k: 0.56, fx: FACE.x, fy: FACE.y},
  hide: {x: 1920 - 56 - CIRC / 2, y: 1080 - 48 - CIRC / 2, w: 0, h: 0, r: 0, k: 0.56, fx: FACE.x, fy: FACE.y},
};
const lerpBox = (a: Box, b: Box, k: number): Box => ({x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k, w: a.w + (b.w - a.w) * k, h: a.h + (b.h - a.h) * k, r: a.r + (b.r - a.r) * k, k: a.k + (b.k - a.k) * k, fx: a.fx + (b.fx - a.fx) * k, fy: a.fy + (b.fy - a.fy) * k});
const camBox = (t: number): Box => {
  const tr = D.camTrack as [number, string][];
  let i = 0; while (i + 1 < tr.length && tr[i + 1][0] <= t) i++;
  const cur = MODE[tr[i][1]];
  const prev = i > 0 ? MODE[tr[i - 1][1]] : cur;
  const m = 0.5;
  const k = i > 0 ? easeInOut((t - tr[i][0]) / m) : 1;
  return lerpBox(prev, cur, k);
};
const Camera: React.FC<{t: number}> = ({t}) => {
  const b = camBox(t);
  if (b.w < 4) return null;
  // jump-cut cover: alternate a gentle punch-in on every edit while the face is big
  const cuts = D.cuts as number[];
  let lo = 0, hi = cuts.length; while (lo < hi) { const mid = (lo + hi) >> 1; if (cuts[mid] <= t) lo = mid + 1; else hi = mid; }
  const punch = b.w > 900 ? (D.punch?.[lo] ?? 0) * 0.07 : 0;
  const kk = b.k * (1 + punch);
  const vw = 1920 * kk, vh = 1080 * kk;
  let left = b.w / 2 - b.fx * kk, top = b.h / 2 - b.fy * kk;
  left = Math.min(0, Math.max(b.w - vw, left)); top = Math.min(0, Math.max(b.h - vh, top));
  const ring = b.r > 20;
  return (
    <div style={{position: 'absolute', left: b.x, top: b.y, width: b.w, height: b.h, borderRadius: b.r, overflow: 'hidden', boxShadow: ring ? `0 0 0 4px ${P.paper}, 0 16px 34px -8px rgba(0,0,0,0.35)` : undefined, background: '#222'}}>
      <OffthreadVideo src={staticFile('camera_plate.mp4')} muted style={{position: 'absolute', left, top, width: vw, height: vh, maxWidth: 'none'}} />
    </div>
  );
};

const KIND: Record<string, React.FC<{s: Any; t: number}>> = {evidence: Evidence, diagram: Diagram, code: Code, trace: Trace, chart: Chart, steps: Steps, ledger: Ledger, alert: Alert, card: Card, contents: Contents, sting: Sting, cta: Cta};
export const LF3: React.FC<{mute?: boolean; noCover?: boolean}> = ({mute, noCover}) => {
  const t = useCurrentFrame() / FPS;
  const vis = D.scenes.filter((s: Any) => t >= s.from && t < s.to);
  const sides = (D.sides ?? []).filter((s: Any) => t >= s.from && t < s.to);
  const camTop = vis.some((s: Any) => s.kind === 'card' || s.kind === 'evidence');
  return (
    <AbsoluteFill style={{background: '#111'}}>
      {!mute && <Audio src={staticFile('audio/mix.wav')} />}
      {vis.filter((s: Any) => s.kind !== 'card').map((s: Any, i: number) => { const C = KIND[s.kind]; return <C key={i} s={s} t={t} />; })}
      <Camera t={t} />
      {sides.map((s: Any, i: number) => <Side key={`side${i}`} s={s} t={t} />)}
      <Pops t={t} />
      <Moments t={t} />
      {vis.filter((s: Any) => s.kind === 'card').map((s: Any, i: number) => <Card key={`c${i}`} s={s} t={t} />)}
      <Section t={t} dim={camTop} />
      {!noCover && <Cover t={t} />}
    </AbsoluteFill>
  );
};
