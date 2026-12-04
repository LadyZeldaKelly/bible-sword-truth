import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, fadeAt, SERIF, DISPLAY, SANS } from "./ui";

// Bible, Sword & Truth — Episode 002 code graphics. Branding: black, antique gold, ivory (production order §11).
// Scripture / ancient writing / interpretation always labelled and colour-coded.
export const D = {
  black: "#0E1118", night: "#141A26", ivory: "#F3EBDA", ivory2: "#E4D8C0", ink: "#1C1C22", gold: "#B8913F", goldL: "#D8B76E",
  burgundy: "#7C2436", slate: "#4D5B6B", navy: "#1C2A40", sea: "#2E4A63", land: "#D9CBA8", land2: "#C6B48B",
};
export const FPS2 = 24;
export const kindColor = (k?: string) => (k === "scripture" ? D.gold : k === "interp" ? D.slate : D.burgundy);

export type Shot2 = {
  i: number; kind: string; ch: number; start: number; end: number; src?: string; zoom?: number[]; focus?: number[]; pan?: number[];
  chapter?: string; chapterTitle?: string; tag?: string; tagKind?: string; side?: "left" | "right"; final?: boolean; subscribe?: boolean;
  ref?: string; verses?: [string, string][]; bg?: string; highlight?: string; strongs?: string[]; lines?: string[]; reveal?: number[];
  word?: string; translit?: string; num?: string; meaning?: string; look?: string; label?: string; title?: string;
  items?: [string, number][]; cols?: { head: string; label: string; lines: string[]; at: number }[]; foot?: [string, number];
  words?: string[]; line?: string; m?: string;
};

export const imgPath = (s: string) => (s.startsWith("../popup/") ? `ep002/popup/${s.slice(9)}.png` : `ep002/img/${s}.png`);

// dark, softly blurred background still behind every card
export const BgStill: React.FC<{ src?: string; blur?: number; dim?: number; zoom?: number[] }> = ({ src, blur = 12, dim = 0.5, zoom = [1.06, 1.12] }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], zoom, clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: D.black, overflow: "hidden" }}>
      {src ? <AbsoluteFill style={{ scale: String(z), filter: `blur(${blur}px)` }}><Img src={staticFile(imgPath(src))} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></AbsoluteFill> : null}
      <AbsoluteFill style={{ background: `rgba(10,12,18,${dim})` }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(5,6,10,0.55) 100%)" }} />
    </AbsoluteFill>
  );
};

// ivory card stock with a gold rule; `stack` adds offset sheets behind it (paper-cut look)
export const Sheet: React.FC<{ children: React.ReactNode; width?: number; pad?: string; tint?: string; style?: React.CSSProperties }> = ({ children, width, pad = "44px 60px 50px", tint, style }) => (
  <div style={{ position: "relative", width, ...style }}>
    <div style={{ position: "absolute", inset: 0, transform: "translate(14px, 14px) rotate(0.5deg)", background: "#2A2C33", borderRadius: 6 }} />
    <div style={{ position: "absolute", inset: 0, transform: "translate(7px, 7px) rotate(-0.4deg)", background: D.gold, borderRadius: 6 }} />
    <div style={{ position: "relative", background: tint ?? D.ivory, borderRadius: 6, padding: pad, boxShadow: "0 12px 26px rgba(0,0,0,0.45)" }}>{children}</div>
  </div>
);

const Label: React.FC<{ text: string; color?: string }> = ({ text, color = D.burgundy }) =>
  text ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color, marginBottom: 12 }}>{text}</div> : null;

const rise = (f: number, at: number) => ({ opacity: fadeAt(f, at, 14), transform: `translateY(${interpolate(f, [at, at + 16], [24, 0], { ...clamp, easing: Easing.out(Easing.cubic) })}px)` });

// ---------- generic cards ----------
export const Card: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const at = (sec: number) => Math.max(4, Math.round(sec * FPS2));
  const look = s.look ?? "list";
  const labelColor = look === "interp" ? D.slate : s.label?.startsWith("1 ENOCH") || s.label?.startsWith("ANCIENT") ? D.burgundy : D.gold;
  let body: React.ReactNode = null;

  if (look === "section") {
    body = (
      <Sheet width={1100} pad="56px 80px 64px">
        <Label text={s.label ?? ""} color={D.burgundy} />
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 120, color: D.ink, lineHeight: 1 }}>{s.title}</div>
        {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SERIF, fontWeight: 600, fontSize: k === 0 ? 64 : 46, color: k === 0 ? D.navy : D.slate, marginTop: 14, ...rise(f, 18 + k * 20) }}>{l}</div>)}
      </Sheet>);
  } else if (look === "quote" || look === "question") {
    const q = look === "question";
    body = (
      <Sheet width={1420} pad="56px 84px 62px" tint={q ? D.ivory : "#F1E6DC"}>
        {!q ? <><Label text={s.label ?? ""} /><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 58, color: D.burgundy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 24 }}>{s.title}</div></> : null}
        {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SERIF, fontWeight: 600, fontStyle: q ? "italic" : "normal", fontSize: q ? 66 : 56, lineHeight: 1.28, color: D.ink, textAlign: q ? "center" : "left" }}>{l}</div>)}
        {s.foot ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 34, color: D.slate, marginTop: 28, ...rise(f, at(s.foot[1])) }}>{s.foot[0]}</div> : null}
      </Sheet>);
  } else if (look === "compare") {
    body = (
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ display: "flex", gap: 56 }}>
          {(s.cols ?? []).map((c, k) => (
            <div key={k} style={rise(f, at(c.at))}>
              <Sheet width={760} pad="42px 54px 50px" tint={k === 1 ? "#F1E6DC" : D.ivory}>
                <Label text={c.label} color={k === 0 ? D.gold : D.burgundy} />
                <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: k === 0 ? D.navy : D.burgundy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 10, marginBottom: 18 }}>{c.head}</div>
                {c.lines.map((l, j) => <div key={j} style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, lineHeight: 1.22, color: D.ink }}>{l}</div>)}
              </Sheet>
            </div>))}
        </div>
        {s.foot ? <div style={{ marginTop: 48, ...rise(f, at(s.foot[1])) }}><Sheet pad="20px 44px 24px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.navy }}>{s.foot[0]}</div></Sheet></div> : null}
      </div>);
  } else if (look === "recap") {
    body = (
      <div style={{ display: "flex", flexDirection: "column", gap: 26, alignItems: "flex-start", width: 1300 }}>
        {(s.items ?? []).map(([t, a], k) => (
          <div key={k} style={{ ...rise(f, at(a)), transform: `${rise(f, at(a)).transform} rotate(${k % 2 ? 0.6 : -0.6}deg)`, marginLeft: k * 70 }}>
            <Sheet pad="20px 46px 24px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 60, color: D.ink }}><span style={{ fontFamily: DISPLAY, color: D.gold, marginRight: 24 }}>{["I", "II", "III", "IV", "V"][k]}</span>{t}</div></Sheet>
          </div>))}
      </div>);
  } else {
    // list / interp / names / questions
    const big = look === "names" && !s.title;
    body = (
      <Sheet width={1400} pad="48px 74px 56px">
        <Label text={s.label ?? ""} color={labelColor} />
        {s.title ? <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: D.navy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 20 }}>{s.title}</div> : null}
        {(s.items ?? []).map(([t, a], k) => (
          <div key={k} style={{ display: "flex", alignItems: "baseline", gap: 26, marginTop: 14, ...rise(f, at(a)) }}>
            <div style={{ width: 18, height: 18, background: look === "questions" ? D.burgundy : D.gold, transform: "rotate(45deg) translateY(-6px)", flex: "none" }} />
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: big ? 84 : look === "questions" ? 60 : 54, lineHeight: 1.18, color: D.ink }}>{t}</div>
          </div>))}
        {s.foot ? <div style={{ fontFamily: SANS, fontSize: 30, color: D.slate, marginTop: 26, ...rise(f, at(s.foot[1])) }}>{s.foot[0]}</div> : null}
      </Sheet>);
  }
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14) }}>{body}</AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- family trees ----------
const TREES: Record<string, { names: string[]; note: string; ref: string; hi: number[] }> = {
  cain: { names: ["Cain", "Enoch (son of Cain)", "Irad", "Mehujael", "Methusael", "Lamech", "Jabal · Jubal · Tubal-cain · Naamah"], note: "Cain builds a city (4:17)", ref: "Genesis 4:17–22", hi: [6] },
  seth: { names: ["Adam", "Seth", "Enos", "Cainan", "Mahalaleel", "Jared", "Enoch", "Methuselah", "Lamech", "Noah"], note: "Enoch: seventh from Adam (Jude 14)", ref: "Genesis 5", hi: [6, 9] },
};
export const Tree: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const t = TREES[s.line ?? "seth"];
  const rv = (s.reveal ?? []).map((x) => Math.max(4, Math.round(x * FPS2)));
  const n = t.names.length;
  const step = (k: number) => (rv.length ? (k < n - 3 ? rv[0] + k * 5 : rv[1] ?? rv[0] + k * 5) : k * 6);
  return (
    <AbsoluteFill>
      <BgStill src={s.line === "cain" ? "A07-cain-city-built" : "A10-enoch-ridge"} dim={0.6} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <Sheet width={1640} pad="40px 56px 48px">
          <div style={{ display: "flex", justifyContent: "space-between", borderBottom: `2px solid ${D.gold}`, paddingBottom: 10, marginBottom: 26 }}>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 56, color: D.navy }}>{s.line === "cain" ? "The line of Cain" : "From Adam to Noah"}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: D.gold, alignSelf: "flex-end" }}>SCRIPTURE · {t.ref.toUpperCase()}</div>
          </div>
          <div style={{ display: "flex", flexWrap: "wrap", gap: "18px 12px", alignItems: "center" }}>
            {t.names.map((nm, k) => (
              <div key={nm} style={{ display: "flex", alignItems: "center", gap: 12, opacity: fadeAt(f, step(k), 10) }}>
                <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: t.hi.includes(k) ? 50 : 44, padding: "6px 20px", borderRadius: 6,
                  background: t.hi.includes(k) ? D.navy : "transparent", color: t.hi.includes(k) ? D.ivory : D.ink, border: `2px solid ${t.hi.includes(k) ? D.navy : D.ivory2}` }}>{nm}</div>
                {k < n - 1 ? <div style={{ fontFamily: SANS, fontSize: 34, color: D.gold }}>→</div> : null}
              </div>))}
          </div>
          <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: D.burgundy, marginTop: 28, opacity: fadeAt(f, rv[1] ?? 60, 14) }}>{t.note}</div>
        </Sheet>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- paper maps (schematic; real coordinates, simple projection) ----------
const P = (lat: number, lon: number) => [(lon - 34.15) * 330 + 360, (34.25 - lat) * 330 + 60];
const COAST: [number, number][] = [[34.3, 35.64], [33.9, 35.48], [33.56, 35.37], [33.27, 35.19], [33.09, 35.1], [32.82, 34.96], [32.5, 34.89], [32.08, 34.77], [31.75, 34.6], [31.52, 34.45], [31.2, 34.25], [30.9, 34.1]];
const GALILEE: [number, number][] = [[32.9, 35.6], [32.85, 35.65], [32.75, 35.64], [32.7, 35.58], [32.78, 35.53], [32.87, 35.54]];
const DEADSEA: [number, number][] = [[31.78, 35.5], [31.7, 35.58], [31.45, 35.58], [31.1, 35.47], [31.15, 35.4], [31.5, 35.45]];
const JORDAN: [number, number][] = [[33.25, 35.62], [32.9, 35.6], [32.7, 35.58], [32.3, 35.56], [32.0, 35.53], [31.78, 35.55]];
const path = (pts: [number, number][], close = false) => pts.map(([la, lo], k) => `${k ? "L" : "M"}${P(la, lo)[0].toFixed(0)},${P(la, lo)[1].toFixed(0)}`).join(" ") + (close ? " Z" : "");

type Pin = { lat: number; lon: number; name: string; sub?: string; big?: boolean; left?: boolean; step: number };
const MAPS: Record<string, { title: string; ref: string; pins: Pin[]; regions: { lat: number; lon: number; t: string }[] }> = {
  hermon: { title: "Mount Hermon", ref: "Deuteronomy 3:8–9 · 1 Enoch 6:6", regions: [{ lat: 34.05, lon: 35.75, t: "LEBANON" }, { lat: 33.75, lon: 36.55, t: "SYRIA" }, { lat: 32.98, lon: 36.3, t: "Golan Heights" }],
    pins: [{ lat: 33.42, lon: 35.86, name: "Mount Hermon", big: true, left: true, step: 0 }, { lat: 33.51, lon: 36.29, name: "Damascus", step: 1 }, { lat: 32.82, lon: 35.59, name: "Sea of Galilee", left: true, step: 1 }] },
  giants: { title: "Giants in later Scripture", ref: "Numbers 13 · Deuteronomy 3 · Joshua 11 · 2 Samuel 21", regions: [{ lat: 32.75, lon: 36.35, t: "BASHAN" }, { lat: 31.95, lon: 34.4, t: "Philistia" }],
    pins: [{ lat: 32.62, lon: 36.1, name: "Og, king of Bashan", sub: "Deuteronomy 3:11", step: -1 }, { lat: 31.53, lon: 35.1, name: "Hebron · the Anakim", sub: "Numbers 13 · Joshua 11", step: 0 }, { lat: 31.7, lon: 34.85, name: "Gath · Goliath", sub: "2 Samuel 21 · 1 Chronicles 20", step: 1 }] },
};
export const MapView: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const m = MAPS[s.m ?? "hermon"];
  const rv = [0, ...(s.reveal ?? [])].map((x) => Math.round(x * FPS2) + 6);
  const zoom = interpolate(f, [0, 30 * FPS2], [1.0, 1.08], clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: D.black, alignItems: "center", justifyContent: "center" }}>
      <div style={{ scale: String(zoom) }}>
        <Sheet width={1500} pad="0" tint={D.sea}>
          <svg width={1500} height={980} viewBox="0 0 1500 980">
            <path d={`${path(COAST)} L ${P(30.9, 37.5)[0]},${P(30.9, 37.5)[1]} L ${P(34.4, 37.5)[0]},${P(34.4, 37.5)[1]} Z`} fill={D.land} stroke="#8B7B57" strokeWidth={3} />
            <path d={path(GALILEE, true)} fill={D.sea} stroke="#8B7B57" strokeWidth={2} />
            <path d={path(DEADSEA, true)} fill={D.sea} stroke="#8B7B57" strokeWidth={2} />
            <path d={path(JORDAN)} fill="none" stroke={D.sea} strokeWidth={5} />
            <text x={140} y={520} fill={D.ivory} fontFamily={SERIF} fontStyle="italic" fontSize={46} opacity={0.85}>Mediterranean Sea</text>
            {m.regions.map((r) => <text key={r.t} x={P(r.lat, r.lon)[0]} y={P(r.lat, r.lon)[1]} fill="#7A6A48" fontFamily={SANS} fontWeight={600} fontSize={34} letterSpacing={6} textAnchor="middle" opacity={fadeAt(f, rv[1] ?? 20, 14)}>{r.t}</text>)}
            {m.pins.map((p) => {
              const [x, y] = P(p.lat, p.lon);
              const o = p.step < 0 ? 1 : fadeAt(f, rv[p.step] ?? 6, 12);
              return (
                <g key={p.name} opacity={o}>
                  {p.big ? <path d={`M${x - 46},${y + 26} L${x},${y - 40} L${x + 46},${y + 26} Z`} fill="#6B6F78" stroke={D.ivory} strokeWidth={3} /> : <circle cx={x} cy={y} r={13} fill={D.burgundy} stroke={D.ivory} strokeWidth={4} />}
                  <text x={p.left ? x - (p.big ? 60 : 26) : x + (p.big ? 60 : 26)} y={y + 4} textAnchor={p.left ? "end" : "start"} fill={D.ink} fontFamily={SERIF} fontWeight={600} fontSize={p.big ? 52 : 42}>{p.name}</text>
                  {p.sub ? <text x={x + (p.big ? 60 : 26)} y={y + 44} fill={D.burgundy} fontFamily={SANS} fontWeight={600} fontSize={26}>{p.sub}</text> : null}
                </g>);
            })}
          </svg>
        </Sheet>
      </div>
      <div style={{ position: "absolute", top: 56, left: 70 }}>
        <Sheet pad="16px 34px 20px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: D.navy }}>{m.title}</div><div style={{ fontFamily: SANS, fontSize: 22, letterSpacing: 2, color: D.gold, fontWeight: 600 }}>{m.ref.toUpperCase()}</div></Sheet>
      </div>
      <div style={{ position: "absolute", bottom: 40, right: 70, fontFamily: SANS, fontSize: 22, color: D.ivory2, opacity: 0.8 }}>Schematic map · modern names for orientation</div>
    </AbsoluteFill>
  );
};

// ---------- opening words / title / end cards ----------
export const Words: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.reveal ?? []).map((x) => Math.max(2, Math.round(x * FPS2)));
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} blur={3} dim={0.45} zoom={[1.0, 1.08]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 18 }}>
        {(s.words ?? []).map((w, k) => (
          <div key={w} style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 92, letterSpacing: 6, color: k === 3 ? D.goldL : D.ivory, textShadow: "0 4px 18px rgba(0,0,0,0.8)", ...rise(f, rv[k] ?? k * 30) }}>{w.toUpperCase()}</div>))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const TitleCard: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} blur={2} dim={0.35} zoom={[1.0, 1.05]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 124, letterSpacing: 8, color: D.ivory, textShadow: "0 6px 22px rgba(0,0,0,0.85)", ...rise(f, 4) }}>THE DARK SIDE OF ENOCH</div>
        <div style={{ width: 900, height: 3, background: D.gold, margin: "22px 0 26px", opacity: fadeAt(f, 14, 12) }} />
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, color: D.goldL, textShadow: "0 4px 14px rgba(0,0,0,0.85)", ...rise(f, 20) }}>Part One: The Watchers</div>
        <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 46, color: D.ivory, marginTop: 10, textShadow: "0 4px 14px rgba(0,0,0,0.85)", ...rise(f, 30) }}>The Rebellion That Corrupted the Earth</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const EndCards: React.FC<{ lib: string }> = ({ lib }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const half = Math.round(durationInFrames / 2);
  const a = Math.min(fadeAt(f, 6, 18), interpolate(f, [half - 14, half], [1, 0], clamp));
  const b = Math.min(fadeAt(f, half + 4, 18), interpolate(f, [durationInFrames - 18, durationInFrames], [1, 0], clamp));
  return (
    <AbsoluteFill style={{ backgroundColor: D.black }}>
      <AbsoluteFill style={{ filter: "blur(8px) brightness(0.45) saturate(0.8)", scale: "1.1" }}><Img src={staticFile(lib)} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></AbsoluteFill>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", opacity: a }}>
        <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 34, letterSpacing: 10, color: D.goldL }}>NEXT</div>
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 96, letterSpacing: 6, color: D.ivory, marginTop: 18 }}>THE DARK SIDE OF ENOCH</div>
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: D.goldL, marginTop: 14 }}>Part Two: The Nephilim</div>
        <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 52, color: D.ivory, marginTop: 6 }}>Before the Flood and Afterward</div>
      </AbsoluteFill>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", opacity: b }}>
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 104, letterSpacing: 8, color: D.ivory }}>BIBLE, SWORD &amp; TRUTH</div>
        <div style={{ width: 760, height: 3, background: D.gold, margin: "20px 0 24px" }} />
        <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 56, color: D.goldL }}>We're here to teach the truth.</div>
        <div style={{ fontFamily: SANS, fontSize: 30, color: D.ivory2, marginTop: 40, letterSpacing: 2 }}>© 2026 Vale Haven Productions</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
