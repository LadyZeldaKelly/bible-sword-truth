import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, fadeAt, SERIF, DISPLAY, SANS, WORD } from "./ui";

// Bible, Sword & Truth — Christmas Special graphics in the LIGHT palette (ivory, champagne gold, soft blue, sage, cream, linen,
// sunlight). Built new for Episode 006; the darker Enoch graphics (DarkerGfx.tsx) are not changed.
// Colour code (as in the series): gold = Scripture, slate-blue = interpretation / reconstruction.
export const L = {
  cream: "#FBF6EA", ivory: "#F6EFDF", linen: "#EDE3CF", gold: "#B9954A", champagne: "#D9BE7E", goldL: "#E8D3A0",
  blue: "#8FAFC9", blueD: "#3E5C78", sage: "#8FA586", sageD: "#5C7355", ink: "#2E2B28", slate: "#5E6B78", rose: "#9C5A4E", white: "#FFFDF7",
};
export const FPSX = 24;
export const kindColorL = (k?: string) => (k === "scripture" ? L.gold : k === "interp" ? L.blue : L.sage);
export const at = (sec: number) => Math.max(4, Math.round(sec * FPSX));
export const rise = (f: number, a: number) => ({ opacity: fadeAt(f, a, 14), transform: `translateY(${interpolate(f, [a, a + 16], [22, 0], { ...clamp, easing: Easing.out(Easing.cubic) })}px)` });

export type ShotX = {
  i: number; kind: string; ch: number; start: number; end: number; src?: string; zoom?: number[]; focus?: number[]; pan?: number[];
  chapter?: string; chapterTitle?: string; tag?: string; tagKind?: string; side?: "left" | "right";
  ref?: string; verses?: [string, string][]; bg?: string; highlight?: string; lines?: string[]; look?: string; label?: string; title?: string;
  items?: [string, number][]; cols?: { head: string; label: string; lines: string[]; at: number; kind?: string }[]; foot?: [string, number];
  words?: string[]; at?: number[]; gold?: boolean; rv?: number[]; upto?: number; second?: boolean; plate?: string; starLen?: number;
  word?: string; translit?: string; num?: string; meaning?: string;
};
export const imgPath = (s: string) => `${s}.png`;

// soft, light blurred background still behind every card (cream wash, no dark vignette)
export const LBg: React.FC<{ src?: string; blur?: number; wash?: number; zoom?: number[] }> = ({ src, blur = 10, wash = 0.42, zoom = [1.06, 1.12] }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], zoom, clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: L.cream, overflow: "hidden" }}>
      {src ? <AbsoluteFill style={{ scale: String(z), filter: `blur(${blur}px)` }}><Img src={staticFile(imgPath(src))} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></AbsoluteFill> : null}
      <AbsoluteFill style={{ background: `rgba(251,246,234,${wash})` }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, rgba(255,250,235,0.35) 0%, rgba(0,0,0,0) 60%)" }} />
    </AbsoluteFill>
  );
};

// ivory card stock with a champagne-gold sheet and a soft linen sheet behind (paper-cut look, restrained shadow)
export const LSheet: React.FC<{ children: React.ReactNode; width?: number; pad?: string; tint?: string; style?: React.CSSProperties }> = ({ children, width, pad = "44px 60px 50px", tint, style }) => (
  <div style={{ position: "relative", width, ...style }}>
    <div style={{ position: "absolute", inset: 0, transform: "translate(13px, 13px) rotate(0.5deg)", background: L.linen, borderRadius: 8, boxShadow: "0 8px 18px rgba(90,70,40,0.18)" }} />
    <div style={{ position: "absolute", inset: 0, transform: "translate(6px, 6px) rotate(-0.4deg)", background: L.champagne, borderRadius: 8 }} />
    <div style={{ position: "relative", background: tint ?? L.white, borderRadius: 8, padding: pad, boxShadow: "0 10px 22px rgba(90,70,40,0.20)" }}>{children}</div>
  </div>
);

const Label: React.FC<{ text: string; color?: string }> = ({ text, color = L.gold }) =>
  text ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color, marginBottom: 12 }}>{text}</div> : null;

// ---------- generic cards (list / interp / question / compare) ----------
export const CardL: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const look = s.look ?? "list";
  const labelColor = look === "interp" ? L.blueD : L.gold;
  let body: React.ReactNode = null;
  if (look === "question") {
    body = (
      <LSheet width={1420} pad="60px 90px 66px">
        {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SERIF, fontWeight: 600, fontStyle: "italic", fontSize: 66, lineHeight: 1.28, color: L.ink, textAlign: "center" }}>{l}</div>)}
        {s.foot ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 34, color: L.slate, marginTop: 28, textAlign: "center", ...rise(f, at(s.foot[1])) }}>{s.foot[0]}</div> : null}
      </LSheet>);
  } else if (look === "compare") {
    const cols = s.cols ?? [];
    body = (
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ display: "flex", gap: 56, alignItems: "stretch" }}>
          {cols.map((c, k) => {
            const kind = c.kind ?? "scripture";
            const head = kind === "scripture" ? L.ink : L.blueD;
            return (
              <div key={k} style={rise(f, at(c.at))}>
                <LSheet width={760} pad="42px 54px 50px" tint={kind === "interp" ? "#F1F4F6" : L.white}>
                  <div style={{ height: 8, width: 90, background: kindColorL(kind), borderRadius: 4, marginBottom: 18 }} />
                  <Label text={c.label} color={kind === "interp" ? L.blueD : L.gold} />
                  <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 66, color: head, borderBottom: `2px solid ${L.champagne}`, paddingBottom: 10, marginBottom: 18 }}>{c.head}</div>
                  {c.lines.map((l, j) => <div key={j} style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, lineHeight: 1.22, color: L.ink }}>{l}</div>)}
                </LSheet>
              </div>);
          })}
        </div>
        {s.foot ? <div style={{ marginTop: 48, ...rise(f, at(s.foot[1])) }}><LSheet pad="20px 44px 24px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: L.blueD }}>{s.foot[0]}</div></LSheet></div> : null}
      </div>);
  } else {
    const n = (s.items ?? []).length;
    body = (
      <LSheet width={1460} pad="48px 74px 56px" tint={look === "interp" ? "#F4F6F7" : L.white}>
        <Label text={s.label ?? ""} color={labelColor} />
        {s.title ? <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: look === "interp" ? L.blueD : L.ink, borderBottom: `2px solid ${L.champagne}`, paddingBottom: 12, marginBottom: 20 }}>{s.title}</div> : null}
        {(s.items ?? []).map(([t, a], k) => (
          <div key={k} style={{ display: "flex", alignItems: "baseline", gap: 26, marginTop: 14, ...rise(f, at(a)) }}>
            <div style={{ width: 18, height: 18, background: look === "interp" ? L.blue : L.gold, transform: "rotate(45deg) translateY(-6px)", flex: "none" }} />
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: n > 4 ? 48 : 54, lineHeight: 1.18, color: L.ink }}>{t}</div>
          </div>))}
        {s.foot ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: L.slate, marginTop: 28, ...rise(f, at(s.foot[1])) }}>{s.foot[0]}</div> : null}
      </LSheet>);
  }
  return (
    <AbsoluteFill>
      <LBg src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14) }}>{body}</AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- KJV text: [brackets] = translators' italics; `hi` highlighted in soft champagne gold ----------
const KjvL: React.FC<{ t: string; hi?: string; hiOn?: number }> = ({ t, hi, hiOn = 1 }) => {
  const chars: { c: string; it: boolean }[] = [];
  let it = false;
  for (const c of t) { if (c === "[") it = true; else if (c === "]") it = false; else chars.push({ c, it }); }
  const plain = chars.map((x) => x.c).join("");
  const h = hi ?? "";
  const a = h ? plain.indexOf(h) : -1;
  const runs: { s: string; it: boolean; g: boolean }[] = [];
  chars.forEach((x, k) => {
    const g = a >= 0 && k >= a && k < a + h.length;
    const last = runs[runs.length - 1];
    if (last && last.it === x.it && last.g === g) last.s += x.c; else runs.push({ s: x.c, it: x.it, g });
  });
  return <>{runs.map((r, k) => <span key={k} style={{ fontStyle: r.it ? "italic" : "normal", fontWeight: r.it ? 500 : undefined,
    background: r.g ? `rgba(232,211,160,${0.75 * hiOn})` : undefined, boxShadow: r.g ? `0 0 0 4px rgba(232,211,160,${0.75 * hiOn})` : undefined, borderRadius: 4 }}>{r.s}</span>)}</>;
};

export const ScriptureCardL: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const chars = (s.verses ?? []).reduce((a, v) => a + v[1].length, 0);
  const size = chars > 230 ? 46 : chars > 170 ? 52 : chars > 110 ? 58 : 66;
  const up = interpolate(f, [0, 16], [36, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill>
      <LBg src={s.bg} wash={0.5} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14), transform: `translateY(${up}px)` }}>
        <LSheet width={1500} pad="50px 84px 60px">
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", borderBottom: `2px solid ${L.champagne}`, paddingBottom: 14, marginBottom: 26 }}>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, color: L.blueD }}>{s.ref}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: L.gold }}>SCRIPTURE · KING JAMES VERSION</div>
          </div>
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.34, color: L.ink }}>
            {(s.verses ?? []).map(([n, t]) => <span key={n}><sup style={{ fontFamily: SANS, fontSize: size * 0.45, color: L.gold, marginRight: 6 }}>{n}</sup><KjvL t={t} hi={s.highlight} hiOn={fadeAt(f, 30, 16)} />{" "}</span>)}
          </div>
        </LSheet>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- big words (ABIJAH, IMMANUEL, DWELT AMONG US …) ----------
export const WordsL: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.at ?? []).map((x) => Math.max(2, Math.round(x * FPSX)));
  return (
    <AbsoluteFill>
      <LBg src={s.bg} blur={4} wash={0.36} zoom={[1.0, 1.07]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 22 }}>
        {(s.words ?? []).map((w, k) => (
          <div key={w} style={{ ...rise(f, rv[k] ?? k * 30) }}>
            {k === 0 || s.gold ? (
              <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: s.gold ? 112 : 124, letterSpacing: 8, color: s.gold ? L.gold : L.blueD,
                textShadow: "0 2px 0 #fffaf0, 0 6px 22px rgba(255,250,235,0.95)", WebkitTextStroke: s.gold ? "1px #8C6E2E" : undefined }}>{w.toUpperCase()}</div>
            ) : (
              <LSheet pad="14px 40px 18px"><div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 600, fontSize: 60, color: L.ink }}>{w}</div></LSheet>
            )}
          </div>))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- Greek word card (Strong's) ----------
export const GreekCardL: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <LBg src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14) }}>
        <LSheet width={1400} pad="46px 70px 54px">
          <Label text="GREEK · STRONG'S CONCORDANCE" />
          <div style={{ display: "flex", alignItems: "baseline", gap: 34, borderTop: `2px solid ${L.champagne}`, paddingTop: 18, flexWrap: "wrap" }}>
            <div style={{ fontFamily: WORD, fontSize: 104, color: L.blueD, lineHeight: 1.1 }}>{s.word}</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 60, color: L.ink }}>{s.translit}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: L.gold, letterSpacing: 2 }}>STRONG'S {s.num}</div>
          </div>
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 54, color: L.ink, marginTop: 12, lineHeight: 1.2 }}>{s.meaning}</div>
          {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SANS, fontSize: 34, color: L.slate, marginTop: 20, ...rise(f, 36 + k * 30) }}>{l}</div>)}
        </LSheet>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// small paper calendar page
const Page: React.FC<{ top: string; big: string; sub?: string; w?: number; gold?: boolean; dim?: boolean; style?: React.CSSProperties }> = ({ top, big, sub, w = 190, gold, dim, style }) => (
  <div style={{ width: w, background: L.white, borderRadius: 8, boxShadow: "6px 8px 0 " + (gold ? L.champagne : L.linen) + ", 0 10px 20px rgba(90,70,40,0.18)", overflow: "hidden", opacity: dim ? 0.55 : 1, ...style }}>
    <div style={{ background: gold ? L.gold : L.blue, color: L.white, fontFamily: SANS, fontWeight: 600, fontSize: w * 0.13, letterSpacing: 3, textAlign: "center", padding: "8px 0" }}>{top}</div>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: w * 0.34, color: gold ? L.gold : L.ink, textAlign: "center", padding: "10px 4px 4px", lineHeight: 1.05 }}>{big}</div>
    <div style={{ fontFamily: SANS, fontSize: w * 0.1, color: L.slate, textAlign: "center", padding: "0 8px 14px", minHeight: w * 0.1 }}>{sub ?? ""}</div>
  </div>
);
const Header: React.FC<{ title: string; label: string; f: number; kind?: string }> = ({ title, label, f, kind }) => (
  <div style={{ position: "absolute", top: 60, left: 0, right: 0, display: "flex", justifyContent: "center", ...rise(f, 2) }}>
    <LSheet pad="16px 40px 20px"><div style={{ textAlign: "center" }}>
      <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 54, color: L.ink }}>{title}</div>
      <div style={{ fontFamily: SANS, fontSize: 22, letterSpacing: 3, color: kind === "interp" ? L.blueD : L.gold, fontWeight: 600 }}>{label}</div>
    </div></LSheet>
  </div>
);
const Note: React.FC<{ text: string; a: number; f: number; kind?: string; bottom?: number }> = ({ text, a, f, kind, bottom = 70 }) => (
  <div style={{ position: "absolute", bottom, left: 0, right: 0, display: "flex", justifyContent: "center", ...rise(f, a) }}>
    <div style={{ background: L.white, borderLeft: `10px solid ${kindColorL(kind)}`, borderRadius: 6, padding: "14px 34px", boxShadow: "0 8px 18px rgba(90,70,40,0.18)",
      fontFamily: SANS, fontWeight: 600, fontSize: 34, color: L.ink }}>{text}</div>
  </div>
);
const Plain: React.FC<{ plate?: string }> = ({ plate }) => (
  <AbsoluteFill style={{ backgroundColor: L.cream }}>
    {plate ? <Img src={staticFile(plate)} style={{ width: "100%", height: "100%", objectFit: "cover" }} /> : null}
  </AbsoluteFill>
);

// ---------- Chapter One: the B.C./A.D. timeline (no year zero) ----------
const YEARS = ["6 B.C.", "5 B.C.", "4 B.C.", "3 B.C.", "2 B.C.", "1 B.C.", "A.D. 1", "A.D. 2"];
export const Timeline: React.FC<{ s: ShotX; plate: string }> = ({ s, plate }) => {
  const f = useCurrentFrame();
  const rv = (s.rv ?? [0, 6, 10]).map(at);
  const x0 = 170, dx = 226, y = 560;
  return (
    <AbsoluteFill>
      <Plain plate={plate} />
      <Header f={f} title="Counting the years" label="THE TRADITIONAL DATING SYSTEM" />
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <line x1={110} x2={1810} y1={y + 150} y2={y + 150} stroke={L.gold} strokeWidth={5} strokeLinecap="round" opacity={fadeAt(f, 4, 14)} />
        <g opacity={fadeAt(f, rv[0] + 10, 14)}>
          <path d={`M ${x0 + 5 * dx + 40} ${y + 230} L ${x0 + 30} ${y + 230}`} stroke={L.blueD} strokeWidth={5} markerEnd="url(#arr)" />
          <text x={x0 + 2.6 * dx} y={y + 280} textAnchor="middle" fill={L.blueD} fontFamily={SANS} fontWeight={600} fontSize={32}>B.C. — the years count downward</text>
        </g>
        <g opacity={fadeAt(f, rv[1], 14)}>
          <path d={`M ${x0 + 6 * dx - 40} ${y + 230} L ${x0 + 7 * dx + 60} ${y + 230}`} stroke={L.sageD} strokeWidth={5} markerEnd="url(#arr2)" />
          <text x={x0 + 6.5 * dx} y={y + 280} textAnchor="middle" fill={L.sageD} fontFamily={SANS} fontWeight={600} fontSize={32}>A.D. — upward</text>
        </g>
        <defs>
          <marker id="arr" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill={L.blueD} /></marker>
          <marker id="arr2" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill={L.sageD} /></marker>
        </defs>
      </svg>
      {YEARS.map((yr, k) => {
        const a = 8 + k * 6;
        const p = interpolate(f, [a, a + 14], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.5)) });
        const [n, era] = yr.startsWith("A.D.") ? [yr.slice(5), "A.D."] : [yr.split(" ")[0], "B.C."];
        return (
          <div key={yr} style={{ position: "absolute", left: x0 + k * dx - 85, top: y - 120, opacity: p, transformOrigin: "50% 100%", transform: `perspective(800px) rotateX(${(1 - p) * 80}deg)` }}>
            <Page top={era} big={n} w={170} gold={era === "A.D."} />
          </div>);
      })}
      <div style={{ position: "absolute", left: x0 + 5.5 * dx - 130, top: y - 250, width: 260, display: "flex", flexDirection: "column", alignItems: "center", ...rise(f, rv[2]) }}>
        <LSheet pad="12px 24px 16px" tint="#FFF4DA"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 42, color: L.rose, textAlign: "center" }}>No year zero</div></LSheet>
        <div style={{ width: 4, height: 60, background: L.rose, marginTop: 6 }} />
      </div>
    </AbsoluteFill>
  );
};

// ---------- Chapter Two: the 24 priestly courses, the eighth in soft gold ----------
export const Courses: React.FC<{ s: ShotX }> = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Plain />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #FFFFFF 0%, #F6EFDF 70%, #EDE3CF 100%)" }} />
      <Header f={f} title="The twenty-four courses" label="SCRIPTURE · 1 CHRONICLES 24" />
      <div style={{ position: "absolute", top: 270, left: 0, right: 0, display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 22, padding: "0 150px" }}>
        {Array.from({ length: 24 }, (_, k) => {
          const a = 6 + k * 2;
          const p = interpolate(f, [a, a + 12], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
          const g = k === 7;
          const glow = g ? fadeAt(f, 70, 20) : 0;
          return (
            <div key={k} style={{ width: 112, height: 150, borderRadius: 8, background: g ? `rgba(232,211,160,${0.4 + 0.6 * glow})` : L.white, opacity: p,
              transform: `translateY(${(1 - p) * 30}px) scale(${1 + glow * 0.12})`, boxShadow: g ? `0 0 ${30 * glow}px rgba(217,190,126,0.9), 5px 6px 0 ${L.champagne}` : `5px 6px 0 ${L.linen}, 0 8px 14px rgba(90,70,40,0.15)`,
              display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: g ? "#7A5B1E" : L.slate, zIndex: g ? 2 : 1 }}>{k + 1}</div>);
        })}
      </div>
      <Note f={f} a={84} text="The eighth course: Abijah · 1 Chronicles 24:10" kind="scripture" bottom={150} />
    </AbsoluteFill>
  );
};

// ---------- Chapter Four: a paper calendar turning from June to December ----------
const MONTHS = [["JUNE", "24", "proposed"], ["JULY", "1"], ["AUGUST", "2"], ["SEPTEMBER", "3"], ["OCTOBER", "4"], ["NOVEMBER", "5"], ["DECEMBER", "25", "proposed"]];
const TINT = ["#E7F0E2", "#F3EDD6", "#F6E8C9", "#F3E1C4", "#EFD9C2", "#E6E6E6", "#E3ECF3"];
export const Months: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const second = !!s.second;
  const rv = (s.rv ?? []).map(at);
  return (
    <AbsoluteFill>
      <Plain />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #FFFFFF 0%, #F6EFDF 70%, #EDE3CF 100%)" }} />
      <Header f={f} title={second ? "Elisabeth's sixth month" : "Five months"} label="THE PROPOSED JUNE CHRONOLOGY · A RECONSTRUCTION" kind="interp" />
      <div style={{ position: "absolute", top: 360, left: 0, right: 0, display: "flex", justifyContent: "center", gap: 26 }}>
        {MONTHS.map(([m, n, sub], k) => {
          if (!second && k > 5) return null;
          const a = second ? (k < 6 ? 4 + k * 3 : rv[1] ?? 60) : rv[Math.min(k, 5)] ?? k * 24;
          const p = interpolate(f, [a, a + 14], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.4)) });
          const isCount = k >= 1 && k <= 5;
          const gold = (k === 0) || (second && k === 6);
          return (
            <div key={m} style={{ opacity: p, transformOrigin: "50% 0%", transform: `perspective(900px) rotateX(${(1 - p) * -90}deg)` }}>
              <div style={{ background: TINT[k], borderRadius: 10, padding: 8 }}>
                <Page top={m} big={isCount ? n : n} sub={isCount ? "month" : sub} w={222} gold={gold} dim={second && k < 6 && k > 0} />
              </div>
            </div>);
        })}
      </div>
      {!second ? <Note f={f} a={rv[6] ?? 400} text="Five months: Elisabeth “hid herself five months” · Luke 1:24" kind="scripture" bottom={160} /> : (
        <>
          <Note f={f} a={rv[1] ?? 60} text="About six months after the proposed June 24 → late December" kind="interp" bottom={200} />
          <Note f={f} a={rv[2] ?? 120} text="December 25 · proposed — a calculated date, not stated in Scripture" kind="interp" bottom={90} />
        </>)}
    </AbsoluteFill>
  );
};

// ---------- Chapter Six: the fifteenth day of Tishri ----------
export const Tishri: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.rv ?? [0, 8, 14]).map(at);
  const glow = fadeAt(f, 50, 20);
  return (
    <AbsoluteFill>
      <Plain />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #FFFFFF 0%, #F3EDDC 70%, #E8E0C9 100%)" }} />
      <Header f={f} title="The fifteenth day of Tishri" label="LEVITICUS 23:34 · THE FEAST OF TABERNACLES BEGINS" />
      <div style={{ position: "absolute", left: 300, top: 250, width: 820 }}>
        <LSheet pad="26px 30px 30px">
          <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: L.sageD, textAlign: "center", marginBottom: 14 }}>TISHRI</div>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(6, 1fr)", gap: 10 }}>
            {Array.from({ length: 30 }, (_, k) => {
              const d = k + 1, g = d === 15, feast = d > 15 && d <= 21;
              const p = fadeAt(f, 4 + k, 8);
              return (
                <div key={d} style={{ height: 78, borderRadius: 6, opacity: p, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SERIF, fontWeight: 600, fontSize: 40,
                  background: g ? `rgba(232,211,160,${0.35 + 0.65 * glow})` : feast ? `rgba(143,165,134,${0.22 * glow})` : L.ivory,
                  color: g ? "#7A5B1E" : L.ink, boxShadow: g ? `0 0 ${26 * glow}px rgba(217,190,126,0.95)` : "none", transform: `scale(${g ? 1 + 0.15 * glow : 1})`, zIndex: g ? 2 : 1 }}>{d}</div>);
            })}
          </div>
        </LSheet>
      </div>
      {/* moon phases */}
      <div style={{ position: "absolute", right: 250, top: 300, display: "flex", flexDirection: "column", gap: 26, alignItems: "center", ...rise(f, 30) }}>
        {[0.15, 0.5, 1.0, 0.5, 0.15].map((ph, k) => (
          <div key={k} style={{ width: 70, height: 70, borderRadius: "50%", background: `linear-gradient(90deg, #FFF8E4 ${ph * 100}%, #C9D6E2 ${ph * 100}%)`,
            boxShadow: k === 2 ? `0 0 ${24 * glow}px rgba(255,240,200,0.95)` : "0 4px 10px rgba(90,70,40,0.15)", border: `2px solid ${L.linen}` }} />))}
        <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, color: L.slate, letterSpacing: 2 }}>LUNAR MONTH</div>
      </div>
      <Note f={f} a={rv[1]} text="The Julian and Gregorian calendars are not identical" kind="interp" bottom={170} />
      <Note f={f} a={rv[2]} text="Ancient calendar practice cannot always be reconstructed with certainty" kind="interp" bottom={80} />
    </AbsoluteFill>
  );
};

// ---------- Chapter Eight: seven days and the eighth ----------
export const Days: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.rv ?? [0, 5]).map(at);
  const g8 = interpolate(f, [rv[1], rv[1] + 20], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.3)) });
  return (
    <AbsoluteFill>
      <Plain />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #FFFFFF 0%, #F6EFDF 70%, #EDE3CF 100%)" }} />
      <Header f={f} title="Seven days — and the eighth" label="SCRIPTURE · LEVITICUS 23:36" />
      <div style={{ position: "absolute", top: 380, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 20 }}>
        {Array.from({ length: 7 }, (_, k) => (
          <div key={k} style={rise(f, 6 + k * 8)}><Page top="DAY" big={String(k + 1)} sub="the feast" w={170} /></div>))}
        <div style={{ position: "relative", marginLeft: 30, opacity: g8, transform: `scale(${0.8 + 0.2 * g8})` }}>
          <svg width={420} height={420} style={{ position: "absolute", left: -95, top: -110 }}>
            {Array.from({ length: 16 }, (_, k) => {
              const a = (k / 16) * Math.PI * 2;
              return <line key={k} x1={210 + Math.cos(a) * 140} y1={210 + Math.sin(a) * 140} x2={210 + Math.cos(a) * 200} y2={210 + Math.sin(a) * 200} stroke={L.champagne} strokeWidth={6} strokeLinecap="round" opacity={0.8} />;
            })}
          </svg>
          <Page top="DAY" big="8" sub="holy convocation" w={230} gold />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- Chapter Ten: the proposed chronology, step by step ----------
const STEPS: [string, string][] = [["June 13–19", "The course of Abijah serves"], ["About June 24", "Conception of John the Baptist"], ["About December 25", "The Annunciation · conception of Jesus"],
  ["The following spring", "Birth of John the Baptist"], ["September 29", "Proposed birth · Feast of Tabernacles"], ["The eighth day", "Circumcision"]];
export const Summary: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.rv ?? [0, 4, 8, 12, 16, 20]).map(at);
  const cur = rv.filter((a) => f >= a).length - 1;
  return (
    <AbsoluteFill>
      <Plain />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #FFFFFF 0%, #F6EFDF 70%, #EDE3CF 100%)" }} />
      <Header f={f} title="Putting the dates together" label="ONE HISTORICAL RECONSTRUCTION · NOT STATED IN SCRIPTURE" kind="interp" />
      <div style={{ position: "absolute", left: 120, right: 120, top: 560, height: 6, background: L.champagne, borderRadius: 3, opacity: fadeAt(f, 2, 12) }} />
      <div style={{ position: "absolute", left: 110, right: 110, top: 300, display: "flex", justifyContent: "space-between" }}>
        {STEPS.map(([d, t], k) => {
          const on = k === cur;
          return (
            <div key={d} style={{ width: 262, display: "flex", flexDirection: "column", alignItems: "center", ...rise(f, rv[k]) }}>
              <div style={{ height: 200, display: "flex", alignItems: "flex-end" }}>
                <div style={{ background: on ? "#FFF4DA" : L.white, borderRadius: 8, padding: "14px 16px", boxShadow: `5px 6px 0 ${on ? L.champagne : L.linen}, 0 8px 16px rgba(90,70,40,0.15)`, transform: `scale(${on ? 1.06 : 1})` }}>
                  <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 40, color: k === 4 || k === 2 ? "#8C6E2E" : L.blueD, textAlign: "center", lineHeight: 1.05 }}>{d}</div>
                </div>
              </div>
              <div style={{ width: 34, height: 34, borderRadius: "50%", background: on ? L.gold : L.white, border: `5px solid ${L.gold}`, marginTop: 30 }} />
              <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 36, color: L.ink, textAlign: "center", marginTop: 22, lineHeight: 1.15 }}>{t}</div>
            </div>);
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- light end screen: logotype, tagline, ©; fades gently to cream ----------
export const EndScreenL: React.FC<{ lib: string }> = ({ lib }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const toCream = interpolate(f, [durationInFrames - 48, durationInFrames - 6], [0, 1], clamp);
  const frame = (x: number) => (
    <div style={{ position: "absolute", left: x, top: 420, width: 600, height: 338, border: `3px solid ${L.champagne}`, borderRadius: 8, background: "rgba(255,253,247,0.6)",
      display: "flex", alignItems: "flex-end", justifyContent: "center", paddingBottom: 14, ...rise(f, 20) }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 4, color: L.gold }}>WATCH NEXT</div>
    </div>);
  return (
    <AbsoluteFill style={{ backgroundColor: L.cream }}>
      <AbsoluteFill style={{ filter: "blur(8px) brightness(1.08) saturate(0.85)", scale: "1.1" }}><Img src={staticFile(lib)} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></AbsoluteFill>
      <AbsoluteFill style={{ background: "rgba(251,246,234,0.62)" }} />
      <AbsoluteFill style={{ opacity: fadeAt(f, 4, 20) }}>
        <div style={{ position: "absolute", top: 90, left: 0, right: 0, textAlign: "center" }}>
          <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 96, letterSpacing: 8, color: L.ink }}>BIBLE, SWORD &amp; TRUTH</div>
          <div style={{ width: 760, height: 3, background: L.gold, margin: "18px auto 20px" }} />
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 54, color: "#8C6E2E" }}>We're here to teach the truth.</div>
        </div>
        {frame(170)}
        {frame(830)}
        <div style={{ position: "absolute", left: 1520, top: 460, width: 250, height: 250, borderRadius: "50%", border: `3px solid ${L.champagne}`, background: "rgba(255,253,247,0.6)",
          display: "flex", alignItems: "center", justifyContent: "center", ...rise(f, 26) }}>
          <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 26, letterSpacing: 3, color: L.gold }}>SUBSCRIBE</div>
        </div>
        <div style={{ position: "absolute", bottom: 64, left: 0, right: 0, textAlign: "center", fontFamily: SANS, fontSize: 30, color: L.slate, letterSpacing: 2 }}>© 2026 Vale Haven Productions</div>
      </AbsoluteFill>
      <AbsoluteFill style={{ backgroundColor: L.cream, opacity: toCream }} />
    </AbsoluteFill>
  );
};
