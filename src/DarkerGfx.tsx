import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { clamp, fadeAt, SERIF, DISPLAY, SANS, WORD } from "./ui";

// Bible, Sword & Truth — Episode 003 "The Darker Side of Enoch — Part Two" code graphics.
// Same branding as Part One (black, antique gold, ivory). Scripture / ancient writing / interpretation are
// labelled and colour-coded: gold = Scripture, burgundy = Enochic / ancient writing, slate = interpretation.
export const D = {
  black: "#0E1118", night: "#141A26", ivory: "#F3EBDA", ivory2: "#E4D8C0", ink: "#1C1C22", gold: "#B8913F", goldL: "#D8B76E",
  burgundy: "#7C2436", slate: "#4D5B6B", navy: "#1C2A40", sea: "#2E4A63", land: "#D9CBA8", land2: "#C6B48B",
};
export const FPS3 = 24;
export const kindColor = (k?: string) => (k === "scripture" ? D.gold : k === "interp" ? D.slate : D.burgundy);

export type Shot3 = {
  i: number; kind: string; ch: number; start: number; end: number; src?: string; zoom?: number[]; focus?: number[]; pan?: number[];
  chapter?: string; chapterTitle?: string; tag?: string; tagKind?: string; name?: string;
  side?: "left" | "right"; final?: boolean; warm?: boolean; stay?: boolean; promo?: string;
  ref?: string; verses?: [string, string][]; bg?: string; highlight?: string; strongs?: string[]; lines?: string[]; reveal?: number[];
  word?: string; translit?: string; num?: string; meaning?: string; word2?: string[]; look?: string; label?: string; title?: string;
  items?: [string, number][]; cols?: { head: string; label: string; lines: string[]; at: number; kind?: string }[]; foot?: [string, number];
  arrow?: boolean; words?: string[]; m?: string; stage?: number; upto?: number; presenter?: boolean; caption?: string;
};

// shot sources are public paths without extension (ep003/img/…, ep002/img/…, ep003/archive/…)
export const imgPath = (s: string) => `${s}.png`;
const at = (sec: number) => Math.max(4, Math.round(sec * FPS3));
export const rise = (f: number, a: number) => ({ opacity: fadeAt(f, a, 14), transform: `translateY(${interpolate(f, [a, a + 16], [24, 0], { ...clamp, easing: Easing.out(Easing.cubic) })}px)` });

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

// ivory card stock with a gold rule and a charcoal sheet behind (paper-cut look)
export const Sheet: React.FC<{ children: React.ReactNode; width?: number; pad?: string; tint?: string; style?: React.CSSProperties }> = ({ children, width, pad = "44px 60px 50px", tint, style }) => (
  <div style={{ position: "relative", width, ...style }}>
    <div style={{ position: "absolute", inset: 0, transform: "translate(14px, 14px) rotate(0.5deg)", background: "#2A2C33", borderRadius: 6 }} />
    <div style={{ position: "absolute", inset: 0, transform: "translate(7px, 7px) rotate(-0.4deg)", background: D.gold, borderRadius: 6 }} />
    <div style={{ position: "relative", background: tint ?? D.ivory, borderRadius: 6, padding: pad, boxShadow: "0 12px 26px rgba(0,0,0,0.45)" }}>{children}</div>
  </div>
);

const Label: React.FC<{ text: string; color?: string }> = ({ text, color = D.burgundy }) =>
  text ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color, marginBottom: 12 }}>{text}</div> : null;

// ---------- KJV text: [brackets] = translators' italics; `hi` (brackets ignored) is highlighted in gold, also inside italics ----------
export const Kjv: React.FC<{ t: string; hi?: string; hiOn?: number; strong?: boolean }> = ({ t, hi, hiOn = 1, strong }) => {
  const chars: { c: string; it: boolean }[] = [];
  let it = false;
  for (const c of t) {
    if (c === "[") it = true; else if (c === "]") it = false; else chars.push({ c, it });
  }
  const plain = chars.map((x) => x.c).join("");
  const h = hi ? hi.replace(/[[\]]/g, "") : "";
  const a = h ? plain.indexOf(h) : -1;
  const runs: { s: string; it: boolean; g: boolean }[] = [];
  chars.forEach((x, k) => {
    const g = a >= 0 && k >= a && k < a + h.length;
    const last = runs[runs.length - 1];
    if (last && last.it === x.it && last.g === g) last.s += x.c; else runs.push({ s: x.c, it: x.it, g });
  });
  return (
    <>
      {runs.map((r, k) => (
        <span key={k} style={{ fontStyle: r.it ? "italic" : "normal", fontWeight: r.it ? 500 : undefined,
          background: r.g ? `rgba(216,183,110,${(strong ? 0.95 : 0.55) * hiOn})` : undefined, boxShadow: r.g ? `0 0 0 ${strong ? 6 : 4}px rgba(216,183,110,${(strong ? 0.95 : 0.55) * hiOn})` : undefined, borderRadius: 4 }}>{r.s}</span>
      ))}
    </>
  );
};

// ---------- generic cards ----------
export const Card: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const look = s.look ?? "list";
  const labelColor = look === "interp" ? D.slate : s.label?.startsWith("1 ENOCH") || s.label?.startsWith("ANCIENT") || s.label?.startsWith("DEAD SEA") || s.label?.startsWith("ARAMAIC") || s.label?.startsWith("THE BOOK OF GIANTS") ? D.burgundy : s.label?.startsWith("MEASUREMENT") ? D.slate : D.gold;
  let body: React.ReactNode = null;

  if (look === "section") {
    body = (
      <Sheet width={1240} pad="56px 80px 64px">
        <Label text={s.label ?? ""} color={labelColor} />
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 110, color: D.ink, lineHeight: 1 }}>{s.title}</div>
        {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SERIF, fontWeight: 600, fontSize: k === 0 ? 58 : 46, color: k === 0 ? D.navy : D.slate, marginTop: 16, ...rise(f, 18 + k * 30) }}>{l}</div>)}
      </Sheet>);
  } else if (look === "quote" || look === "question") {
    const q = look === "question";
    body = (
      <Sheet width={1420} pad="56px 84px 62px" tint={q ? D.ivory : "#F1E6DC"}>
        {!q ? <><Label text={s.label ?? ""} /><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 58, color: D.burgundy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 24 }}>{s.title}</div></> : null}
        {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SERIF, fontWeight: 600, fontStyle: q ? "italic" : "normal", fontSize: q ? 66 : 54, lineHeight: 1.28, color: D.ink, textAlign: q ? "center" : "left" }}>{l}</div>)}
        {s.foot ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 34, color: D.slate, marginTop: 28, ...rise(f, at(s.foot[1])) }}>{s.foot[0]}</div> : null}
      </Sheet>);
  } else if (look === "compare") {
    const cols = s.cols ?? [];
    const three = cols.length > 2;
    const w = three ? 540 : 760;
    body = (
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ display: "flex", gap: three ? 40 : 56, alignItems: "center" }}>
          {cols.map((c, k) => {
            const kind = c.kind ?? (k === 0 ? "scripture" : "enoch");
            const col = kindColor(kind);
            const head = kind === "scripture" ? D.navy : kind === "interp" ? D.slate : D.burgundy;
            return (
              <div key={k} style={{ display: "flex", alignItems: "center", gap: three ? 40 : 56 }}>
                {s.arrow && k > 0 ? <div style={{ fontFamily: SANS, fontSize: 90, color: D.goldL, ...rise(f, at(c.at)) }}>→</div> : null}
                <div style={rise(f, at(c.at))}>
                  <Sheet width={w} pad={three ? "36px 40px 42px" : "42px 54px 50px"} tint={kind === "enoch" ? "#F1E6DC" : kind === "interp" ? "#E9E6DF" : D.ivory}>
                    <Label text={c.label} color={col} />
                    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: three ? 54 : 64, color: head, borderBottom: `2px solid ${D.gold}`, paddingBottom: 10, marginBottom: 18 }}>{c.head}</div>
                    {c.lines.map((l, j) => <div key={j} style={{ fontFamily: SERIF, fontWeight: 600, fontSize: three ? 42 : 50, lineHeight: 1.22, color: D.ink }}>{l}</div>)}
                  </Sheet>
                </div>
              </div>);
          })}
        </div>
        {s.foot ? <div style={{ marginTop: 48, ...rise(f, at(s.foot[1])) }}><Sheet pad="20px 44px 24px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: D.navy }}>{s.foot[0]}</div></Sheet></div> : null}
      </div>);
  } else {
    // list / interp / names / questions
    const big = look === "names" && !s.title;
    body = (
      <Sheet width={1440} pad="48px 74px 56px">
        <Label text={s.label ?? ""} color={labelColor} />
        {s.title ? <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, color: D.navy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 20 }}>{s.title}</div> : null}
        {(s.items ?? []).map(([t, a], k) => (
          <div key={k} style={{ display: "flex", alignItems: "baseline", gap: 26, marginTop: 14, ...rise(f, at(a)) }}>
            <div style={{ width: 18, height: 18, background: look === "questions" ? D.burgundy : look === "interp" ? D.slate : D.gold, transform: "rotate(45deg) translateY(-6px)", flex: "none" }} />
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: big ? 84 : look === "questions" ? 58 : (s.items ?? []).length > 4 ? 50 : 54, lineHeight: 1.18, color: D.ink }}>{t}</div>
          </div>))}
        {s.foot ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: D.slate, marginTop: 28, ...rise(f, at(s.foot[1])) }}>{s.foot[0]}</div> : null}
      </Sheet>);
  }
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14) }}>{body}</AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- Hebrew / Greek word card (no presenter) ----------
export const WordCard: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const r2 = at((s.reveal ?? [6])[0]);
  const w2 = s.word2;
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14) }}>
        <Sheet width={1360} pad="46px 70px 54px">
          <Label text={"HEBREW · STRONG'S CONCORDANCE"} color={D.gold} />
          <div style={{ display: "flex", alignItems: "baseline", gap: 34, borderTop: `2px solid ${D.gold}`, paddingTop: 18, flexWrap: "wrap" }}>
            <div style={{ fontFamily: WORD, fontSize: 104, color: D.navy, lineHeight: 1.1 }}>{s.word}</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 60, color: D.ink }}>{s.translit}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: D.gold, letterSpacing: 2 }}>STRONG'S {s.num}</div>
          </div>
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 54, color: D.ink, marginTop: 12, lineHeight: 1.2 }}>{s.meaning}</div>
          {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SANS, fontSize: 34, color: D.slate, marginTop: k === 0 ? 20 : 8, ...rise(f, 36 + k * 30) }}>{l}</div>)}
          {w2 ? (
            <div style={{ marginTop: 30, paddingTop: 22, borderTop: `2px dashed ${D.ivory2}`, ...rise(f, r2) }}>
              <div style={{ display: "flex", alignItems: "baseline", gap: 30, flexWrap: "wrap" }}>
                {w2[0] ? <div style={{ fontFamily: WORD, fontSize: 88, color: D.burgundy, lineHeight: 1.1 }}>{w2[0]}</div> : null}
                <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 54, color: D.ink }}>{w2[1]}</div>
                {w2[2] ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.gold, letterSpacing: 2 }}>STRONG'S {w2[2]}</div> : null}
                <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.ink }}>— {w2[3]}</div>
              </div>
            </div>) : null}
        </Sheet>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- Og's bedstead (Deuteronomy 3:11), drawn to scale ----------
export const Bed: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.reveal ?? [2, 6, 12]).map(at);
  const PX = 80; // px per foot
  const L = 13.5 * PX, Wd = 6 * PX, x0 = 330, y0 = 330;
  const cub = 1.5 * PX;
  const grow = interpolate(f, [6, 40], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const wGrow = interpolate(f, [rv[0], rv[0] + 24], [0.12, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const bedL = (6 + 8 / 12) * PX, bedW = 5 * PX;
  return (
    <AbsoluteFill style={{ backgroundColor: D.night }}>
      <BgStill src="ep002/img/A65-og-bedstead" dim={0.66} />
      <div style={{ position: "absolute", top: 56, left: 70 }}>
        <Sheet pad="16px 34px 20px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.navy }}>Og's bedstead</div><div style={{ fontFamily: SANS, fontSize: 22, letterSpacing: 2, color: D.gold, fontWeight: 600 }}>SCRIPTURE · DEUTERONOMY 3:11 · “AFTER THE CUBIT OF A MAN”</div></Sheet>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <g>
          <rect x={x0 + 10} y={y0 + 12} width={L * grow} height={Wd * wGrow} fill="#000" opacity={0.35} rx={8} />
          <rect x={x0} y={y0} width={L * grow} height={Wd * wGrow} fill="#5B5F69" stroke={D.ivory} strokeWidth={4} rx={8} />
          {Array.from({ length: 8 }, (_, k) => <line key={k} x1={x0 + cub * (k + 1)} x2={x0 + cub * (k + 1)} y1={y0} y2={y0 + Wd * wGrow} stroke={D.ivory2} strokeWidth={1.5} strokeDasharray="6 8" opacity={grow > (k + 1) / 9 ? 0.6 : 0} />)}
          {Array.from({ length: 3 }, (_, k) => <line key={k} x1={x0} x2={x0 + L * grow} y1={y0 + cub * (k + 1)} y2={y0 + cub * (k + 1)} stroke={D.ivory2} strokeWidth={1.5} strokeDasharray="6 8" opacity={wGrow > 0.9 ? 0.6 : 0} />)}
        </g>
        {/* length */}
        <g opacity={fadeAt(f, 20, 14)}>
          <line x1={x0} x2={x0 + L} y1={y0 - 40} y2={y0 - 40} stroke={D.goldL} strokeWidth={4} />
          <line x1={x0} x2={x0} y1={y0 - 56} y2={y0 - 24} stroke={D.goldL} strokeWidth={4} /><line x1={x0 + L} x2={x0 + L} y1={y0 - 56} y2={y0 - 24} stroke={D.goldL} strokeWidth={4} />
          <text x={x0 + L / 2} y={y0 - 60} textAnchor="middle" fill={D.ivory} fontFamily={SERIF} fontWeight={600} fontSize={56}>9 cubits{f >= rv[1] ? "  ≈ 13 ft 6 in" : ""}</text>
        </g>
        {/* width */}
        <g opacity={fadeAt(f, rv[0], 14)}>
          <line x1={x0 + L + 40} x2={x0 + L + 40} y1={y0} y2={y0 + Wd} stroke={D.goldL} strokeWidth={4} />
          <text x={x0 + L + 64} y={y0 + Wd / 2 - 6} textAnchor="start" fill={D.ivory} fontFamily={SERIF} fontWeight={600} fontSize={52}>4 cubits</text>
          <text x={x0 + L + 64} y={y0 + Wd / 2 + 52} textAnchor="start" fill={D.goldL} fontFamily={SERIF} fontWeight={600} fontSize={48} opacity={f >= rv[1] ? 1 : 0}>≈ 6 ft</text>
        </g>
        {/* ordinary modern bed for comparison */}
        <g opacity={fadeAt(f, rv[2], 16)}>
          <rect x={x0 + 40} y={y0 + (Wd - bedW) / 2} width={bedL} height={bedW} fill="none" stroke={D.goldL} strokeWidth={5} strokeDasharray="14 10" rx={10} />
          <text x={x0 + 40 + bedL / 2} y={y0 + Wd / 2 + 14} textAnchor="middle" fill={D.goldL} fontFamily={SANS} fontWeight={600} fontSize={32}>modern queen bed</text>
          <text x={x0 + 40 + bedL / 2} y={y0 + Wd / 2 + 56} textAnchor="middle" fill={D.goldL} fontFamily={SANS} fontSize={28}>6 ft 8 in × 5 ft</text>
        </g>
      </svg>
      <div style={{ position: "absolute", bottom: 56, left: 0, right: 0, display: "flex", justifyContent: "center", ...rise(f, rv[1]) }}>
        <Sheet pad="16px 40px 20px" tint={D.night}><div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: D.ivory }}>Conventional estimate: 1 cubit ≈ 18 inches · the bedstead, not the man</div></Sheet>
      </div>
    </AbsoluteFill>
  );
};

// ---------- Goliath: the two manuscript readings (1 Samuel 17:4) ----------
export const Bars: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const two = (s.stage ?? 1) > 1;
  const rv = (s.reveal ?? [3, 14]).map(at);
  const PX = 66, base = 900, x1 = two ? 640 : 860, x2 = 1180, bw = 220;
  const h1 = 9.75 * PX * interpolate(f, [6, 40], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const h2 = 6.75 * PX * interpolate(f, [rv[0], rv[0] + 34], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const ticks = [0, 2, 4, 6, 8, 10];
  return (
    <AbsoluteFill>
      <BgStill src="ep003/img/B31-goliath-low" dim={0.62} />
      <div style={{ position: "absolute", top: 56, left: 70 }}>
        <Sheet pad="16px 34px 20px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.navy }}>Goliath's height · two readings</div><div style={{ fontFamily: SANS, fontSize: 22, letterSpacing: 2, color: D.gold, fontWeight: 600 }}>1 SAMUEL 17:4 · MANUSCRIPT EVIDENCE</div></Sheet>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        {ticks.map((t) => (
          <g key={t}>
            <line x1={420} x2={1500} y1={base - t * PX} y2={base - t * PX} stroke={D.ivory2} strokeWidth={t === 0 ? 3 : 1} opacity={t === 0 ? 0.9 : 0.35} />
            <text x={400} y={base - t * PX + 10} textAnchor="end" fill={D.ivory2} fontFamily={SANS} fontSize={28}>{t} ft</text>
          </g>))}
        <rect x={x1} y={base - h1} width={bw} height={h1} fill={D.goldL} stroke={D.ivory} strokeWidth={3} rx={6} />
        <text x={x1 + bw / 2} y={base - 9.75 * PX - 24} textAnchor="middle" fill={D.ivory} fontFamily={SERIF} fontWeight={600} fontSize={52} opacity={fadeAt(f, 30, 12)}>≈ 9 ft 9 in</text>
        <text x={x1 + bw / 2} y={base + 46} textAnchor="middle" fill={D.ivory} fontFamily={SANS} fontWeight={600} fontSize={28}>6 cubits + a span</text>
        <text x={x1 + bw / 2} y={base + 84} textAnchor="middle" fill={D.goldL} fontFamily={SANS} fontSize={26}>Masoretic Hebrew text · KJV</text>
        {two ? (
          <g opacity={fadeAt(f, rv[0] - 6, 10)}>
            <rect x={x2} y={base - h2} width={bw} height={h2} fill="#9AA7B6" stroke={D.ivory} strokeWidth={3} rx={6} />
            <text x={x2 + bw / 2} y={base - 6.75 * PX - 24} textAnchor="middle" fill={D.ivory} fontFamily={SERIF} fontWeight={600} fontSize={52} opacity={fadeAt(f, rv[0] + 30, 12)}>≈ 6 ft 9 in</text>
            <text x={x2 + bw / 2} y={base + 46} textAnchor="middle" fill={D.ivory} fontFamily={SANS} fontWeight={600} fontSize={28}>4 cubits + a span</text>
            <text x={x2 + bw / 2} y={base + 84} textAnchor="middle" fill={D.goldL} fontFamily={SANS} fontSize={26}>4QSamᵃ · Septuagint witnesses</text>
          </g>) : null}
      </svg>
      <div style={{ position: "absolute", right: 70, top: 70, ...rise(f, two ? rv[1] : 9999) }}>
        <Sheet pad="16px 34px 20px" tint={D.night}><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 46, color: D.goldL }}>Debated by scholars</div></Sheet>
      </div>
      <div style={{ position: "absolute", bottom: 26, right: 70, fontFamily: SANS, fontSize: 24, color: D.ivory2, opacity: 0.85 }}>Conventional estimate: 1 cubit ≈ 18 in · 1 span ≈ 9 in</div>
    </AbsoluteFill>
  );
};

// ---------- polydactyly: a paper hand with exactly 6 fingers and a foot with exactly 6 toes (2 Samuel 21:20) ----------
export const Six: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.reveal ?? [4, 8]).map(at);
  const cnt = (k: number, start: number) => fadeAt(f, start + k * 7, 8);
  // hand: palm + thumb + 5 fingers = 6 digits (finger bases hidden under the palm so they attach)
  const BASE = 650;
  const digits = [
    { cx: 352, cy: 770, w: 70, h: 210, r: -52 }, // thumb
    { cx: 390, cy: BASE, w: 58, h: 250, r: -10 },
    { cx: 452, cy: BASE, w: 60, h: 300, r: -4 },
    { cx: 516, cy: BASE, w: 60, h: 312, r: 0 },
    { cx: 580, cy: BASE, w: 58, h: 290, r: 5 },
    { cx: 640, cy: BASE, w: 54, h: 236, r: 11 },
  ];
  const tip = (d: typeof digits[0], ext: number) => { const a = (d.r * Math.PI) / 180; return { x: d.cx + Math.sin(a) * (d.h + ext), y: d.cy - Math.cos(a) * (d.h + ext) }; };
  // foot: big toe first, toes sit on the upper arc of the sole
  const FX = 1400, FY = 690, RX = 205, RY = 265;
  const toes = [54, 44, 40, 37, 34, 31].map((r, k) => { const th = ((-142 + k * 19) * Math.PI) / 180; return { x: FX + RX * 0.98 * Math.cos(th), y: FY + RY * 0.98 * Math.sin(th), r }; });
  return (
    <AbsoluteFill>
      <BgStill src="ep003/img/B36-man-of-stature-gath" dim={0.66} />
      <div style={{ position: "absolute", top: 56, left: 70 }}>
        <Sheet pad="16px 34px 20px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.navy }}>Polydactyly</div><div style={{ fontFamily: SANS, fontSize: 22, letterSpacing: 2, color: D.gold, fontWeight: 600 }}>2 SAMUEL 21:20 · “FOUR AND TWENTY IN NUMBER”</div></Sheet>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, filter: "drop-shadow(0 12px 10px rgba(0,0,0,0.45))" }}>
        <g opacity={fadeAt(f, 4, 12)}>
          {digits.map((d, k) => (
            <g key={k} transform={`rotate(${d.r} ${d.cx} ${d.cy})`}>
              <rect x={d.cx - d.w / 2} y={d.cy - d.h} width={d.w} height={d.h + 40} rx={d.w / 2} fill={D.ivory} stroke={D.ink} strokeWidth={4} />
            </g>))}
          <rect x={344} y={600} width={340} height={270} rx={100} fill={D.ivory} stroke={D.ink} strokeWidth={4} />
          <rect x={344} y={600} width={340} height={270} rx={100} fill={D.ivory} />
          <rect x={414} y={850} width={200} height={110} rx={26} fill={D.ivory} stroke={D.ink} strokeWidth={4} />
          <rect x={418} y={840} width={192} height={24} fill={D.ivory} />
          {digits.map((d, k) => {
            const t = tip(d, 42);
            return (
              <g key={k} opacity={cnt(k, 18)}>
                <circle cx={t.x} cy={t.y} r={28} fill={D.burgundy} stroke={D.ivory} strokeWidth={3} />
                <text x={t.x} y={t.y + 11} textAnchor="middle" fill={D.ivory} fontFamily={SANS} fontWeight={600} fontSize={30}>{k + 1}</text>
              </g>);
          })}
          <text x={514} y={1020} textAnchor="middle" fill={D.ivory} fontFamily={SERIF} fontWeight={600} fontSize={52}>six fingers</text>
        </g>
        <g opacity={fadeAt(f, 40, 12)}>
          {toes.map((t, k) => <circle key={k} cx={t.x} cy={t.y} r={t.r} fill={D.ivory} stroke={D.ink} strokeWidth={4} />)}
          <ellipse cx={FX} cy={FY} rx={RX} ry={RY} fill={D.ivory} stroke={D.ink} strokeWidth={4} />
          {toes.map((t, k) => {
            const dx = t.x - FX, dy = t.y - FY, n = Math.hypot(dx, dy), ox = t.x + (dx / n) * (t.r + 34), oy = t.y + (dy / n) * (t.r + 34);
            return (
              <g key={k} opacity={cnt(k, 56)}>
                <circle cx={ox} cy={oy} r={26} fill={D.burgundy} stroke={D.ivory} strokeWidth={3} />
                <text x={ox} y={oy + 10} textAnchor="middle" fill={D.ivory} fontFamily={SANS} fontWeight={600} fontSize={28}>{k + 1}</text>
              </g>);
          })}
          <text x={FX} y={1020} textAnchor="middle" fill={D.ivory} fontFamily={SERIF} fontWeight={600} fontSize={52}>six toes</text>
        </g>
      </svg>
      <div style={{ position: "absolute", right: 70, top: 66, display: "flex", flexDirection: "column", gap: 16, alignItems: "flex-end" }}>
        <div style={rise(f, rv[0])}><Sheet pad="14px 30px 18px" tint={D.night}><div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.ivory }}>A documented human congenital characteristic</div></Sheet></div>
        <div style={rise(f, rv[1])}><Sheet pad="14px 30px 18px" tint={D.night}><div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.goldL }}>Not, by itself, proof of supernatural ancestry</div></Sheet></div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- five explanations (Chapter Eleven); the current one is highlighted ----------
const FIVE = ["A second incursion", "A surviving bloodline", "A regional Flood", "A descriptive name", "Different tall populations"];
export const Five: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const upto = s.upto ?? -1;
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14) }}>
        <Sheet width={1300} pad="46px 70px 54px">
          <Label text="INTERPRETATIONS · NOT SETTLED BY THE TEXT" color={D.slate} />
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: D.navy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 18 }}>Five explanations</div>
          {FIVE.map((t, k) => {
            const shown = k <= upto;
            const cur = k === upto;
            return (
              <div key={k} style={{ display: "flex", alignItems: "center", gap: 28, marginTop: 12, padding: "8px 22px", borderRadius: 6,
                background: cur ? D.navy : "transparent", opacity: shown ? (cur || upto >= 5 ? 1 : 0.5) : 0.35, ...(cur ? rise(f, 8) : {}) }}>
                <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 48, color: cur ? D.goldL : D.gold, width: 44 }}>{k + 1}</div>
                <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 54, color: cur ? D.ivory : D.ink }}>{shown ? t : "· · ·"}</div>
              </div>);
          })}
          {upto >= 5 ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 32, color: D.slate, marginTop: 24, ...rise(f, 40) }}>No definitive answer from the surviving texts alone</div> : null}
        </Sheet>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- paper maps (schematic; real coordinates) ----------
const COAST: [number, number][] = [[34.3, 35.64], [33.9, 35.48], [33.56, 35.37], [33.27, 35.19], [33.09, 35.1], [32.82, 34.96], [32.5, 34.89], [32.08, 34.77], [31.75, 34.6], [31.52, 34.45], [31.2, 34.25], [30.9, 34.1], [30.5, 33.9]];
const GALILEE: [number, number][] = [[32.9, 35.6], [32.85, 35.65], [32.75, 35.64], [32.7, 35.58], [32.78, 35.53], [32.87, 35.54]];
const DEADSEA: [number, number][] = [[31.78, 35.5], [31.7, 35.58], [31.45, 35.58], [31.1, 35.47], [31.15, 35.4], [31.5, 35.45]];
const JORDAN: [number, number][] = [[33.25, 35.62], [32.9, 35.6], [32.7, 35.58], [32.3, 35.56], [32.0, 35.53], [31.78, 35.55]];
type Pin = { lat: number; lon: number; name: string; sub?: string; left?: boolean; step: number };
const MAPS: Record<string, { title: string; ref: string; lat0: number; pins: Pin[]; regions: { lat: number; lon: number; t: string; step: number }[] }> = {
  peoples: { title: "Peoples called “giants” in the KJV", ref: "Numbers 13 · Deuteronomy 2–3", lat0: 33.35,
    regions: [{ lat: 32.95, lon: 36.35, t: "BASHAN", step: 4 }, { lat: 32.2, lon: 36.55, t: "AMMON", step: 3 }, { lat: 31.12, lon: 36.05, t: "MOAB", step: 2 }, { lat: 31.25, lon: 34.75, t: "CANAAN", step: 1 }],
    pins: [{ lat: 31.53, lon: 35.1, name: "Hebron · Anakim", left: true, step: 1 }, { lat: 31.45, lon: 35.75, name: "Emim", step: 2 },
      { lat: 31.95, lon: 35.93, name: "Rabbah · Zamzummim", step: 3 }, { lat: 32.7, lon: 36.1, name: "Og · Rephaim", step: 4 }] },
};
export const MapView: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const m = MAPS[s.m ?? "peoples"];
  const P = (lat: number, lon: number) => [(lon - 34.15) * 330 + 360, (m.lat0 - lat) * 330 + 60];
  const path = (pts: [number, number][], close = false) => pts.map(([la, lo], k) => `${k ? "L" : "M"}${P(la, lo)[0].toFixed(0)},${P(la, lo)[1].toFixed(0)}`).join(" ") + (close ? " Z" : "");
  const rv = [0, ...(s.reveal ?? [])].map((x) => Math.round(x * FPS3) + 6);
  const zoom = interpolate(f, [0, 30 * FPS3], [1.0, 1.08], clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: D.black, alignItems: "center", justifyContent: "center" }}>
      <div style={{ scale: String(zoom) }}>
        <Sheet width={1500} pad="0" tint={D.sea}>
          <svg width={1500} height={980} viewBox="0 0 1500 980">
            <path d={`${path(COAST)} L ${P(30.5, 37.5)[0]},${P(30.5, 37.5)[1]} L ${P(34.4, 37.5)[0]},${P(34.4, 37.5)[1]} Z`} fill={D.land} stroke="#8B7B57" strokeWidth={3} />
            <path d={path(GALILEE, true)} fill={D.sea} stroke="#8B7B57" strokeWidth={2} />
            <path d={path(DEADSEA, true)} fill={D.sea} stroke="#8B7B57" strokeWidth={2} />
            <path d={path(JORDAN)} fill="none" stroke={D.sea} strokeWidth={5} />
            <text x={110} y={420} fill={D.ivory} fontFamily={SERIF} fontStyle="italic" fontSize={46} opacity={0.85}>Mediterranean Sea</text>
            <text x={P(32.05, 35.62)[0]} y={P(32.05, 35.62)[1]} fill={D.sea} fontFamily={SERIF} fontStyle="italic" fontSize={30} textAnchor="end">Jordan</text>
            {m.regions.map((r) => <text key={r.t} x={P(r.lat, r.lon)[0]} y={P(r.lat, r.lon)[1]} fill="#7A6A48" fontFamily={SANS} fontWeight={600} fontSize={36} letterSpacing={6} textAnchor="middle" opacity={fadeAt(f, rv[r.step] ?? 20, 14)}>{r.t}</text>)}
            {m.pins.map((p) => {
              const [x, y] = P(p.lat, p.lon);
              return (
                <g key={p.name} opacity={fadeAt(f, rv[p.step] ?? 6, 12)}>
                  <circle cx={x} cy={y} r={13} fill={D.burgundy} stroke={D.ivory} strokeWidth={4} />
                  <text x={p.left ? x - 26 : x + 26} y={y + 14} textAnchor={p.left ? "end" : "start"} fill={D.ink} stroke={D.ivory} strokeWidth={10} paintOrder="stroke" strokeLinejoin="round" fontFamily={SERIF} fontWeight={600} fontSize={42}>{p.name}</text>
                </g>);
            })}
          </svg>
        </Sheet>
      </div>
      <div style={{ position: "absolute", top: 56, left: 70 }}>
        <Sheet pad="16px 34px 20px"><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: D.navy }}>{m.title}</div><div style={{ fontFamily: SANS, fontSize: 22, letterSpacing: 2, color: D.gold, fontWeight: 600 }}>SCRIPTURE · {m.ref.toUpperCase()}</div></Sheet>
      </div>
      <div style={{ position: "absolute", bottom: 40, right: 70, fontFamily: SANS, fontSize: 22, color: D.ivory2, opacity: 0.8 }}>Schematic map · modern names for orientation</div>
    </AbsoluteFill>
  );
};

// ---------- opening words / title / end screen ----------
export const Words: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.reveal ?? []).map((x) => Math.max(2, Math.round(x * FPS3)));
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} blur={3} dim={0.45} zoom={[1.0, 1.08]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 18 }}>
        {(s.words ?? []).map((w, k) => (
          <div key={w} style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 104, letterSpacing: 6, color: D.goldL, textShadow: "0 4px 18px rgba(0,0,0,0.8)", ...rise(f, rv[k] ?? k * 30) }}>{w.toUpperCase()}</div>))}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const TitleCard: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} blur={2} dim={0.38} zoom={[1.0, 1.05]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 96, letterSpacing: 6, color: D.ivory, textShadow: "0 6px 22px rgba(0,0,0,0.85)", ...rise(f, 4) }}>THE DARKER SIDE OF ENOCH</div>
        <div style={{ width: 900, height: 3, background: D.gold, margin: "22px 0 26px", opacity: fadeAt(f, 14, 12) }} />
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: D.goldL, textShadow: "0 4px 14px rgba(0,0,0,0.85)", ...rise(f, 20) }}>Part Two: The Nephilim</div>
        <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 48, color: D.ivory, marginTop: 10, textShadow: "0 4px 14px rgba(0,0,0,0.85)", ...rise(f, 30) }}>Before the Flood and Afterward</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// NEXT title over the signature closing
export const NextTitle: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", background: `rgba(10,12,18,${0.62 * fadeAt(f, 0, 14)})` }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 34, letterSpacing: 10, color: D.goldL, ...rise(f, 2) }}>NEXT</div>
      <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 90, letterSpacing: 5, color: D.ivory, marginTop: 18, textShadow: "0 6px 22px rgba(0,0,0,0.85)", ...rise(f, 6) }}>THE DARKER SIDE OF ENOCH</div>
      <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 66, color: D.goldL, marginTop: 14, ...rise(f, 22) }}>Part III</div>
      <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 56, color: D.ivory, marginTop: 6, ...rise(f, 34) }}>The Origin of Demons</div>
    </AbsoluteFill>
  );
};

// 18 s end screen: brand + two empty video frames + a subscribe circle, laid out for YouTube end-screen elements
export const EndScreen: React.FC<{ lib: string }> = ({ lib }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const o = Math.min(fadeAt(f, 4, 20), interpolate(f, [durationInFrames - 20, durationInFrames], [1, 0], clamp));
  const frame = (x: number, label: string) => (
    <div style={{ position: "absolute", left: x, top: 380, width: 620, height: 349, border: `3px solid ${D.gold}`, borderRadius: 8, background: "rgba(14,17,24,0.55)",
      display: "flex", alignItems: "flex-end", justifyContent: "center", paddingBottom: 14, ...rise(f, 20) }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 4, color: D.goldL, opacity: 0.8 }}>{label}</div>
    </div>);
  return (
    <AbsoluteFill style={{ backgroundColor: D.black }}>
      <AbsoluteFill style={{ filter: "blur(8px) brightness(0.42) saturate(0.8)", scale: "1.1" }}><Img src={staticFile(lib)} style={{ width: "100%", height: "100%", objectFit: "cover" }} /></AbsoluteFill>
      <AbsoluteFill style={{ opacity: o }}>
        <div style={{ position: "absolute", top: 90, left: 0, right: 0, textAlign: "center" }}>
          <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 92, letterSpacing: 8, color: D.ivory }}>BIBLE, SWORD &amp; TRUTH</div>
          <div style={{ width: 760, height: 3, background: D.gold, margin: "18px auto 20px" }} />
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 52, color: D.goldL }}>We're here to teach the truth.</div>
        </div>
        {frame(150, "WATCH NEXT")}
        {frame(830, "WATCH NEXT")}
        <div style={{ position: "absolute", left: 1540, top: 430, width: 250, height: 250, borderRadius: "50%", border: `3px solid ${D.gold}`, background: "rgba(14,17,24,0.55)",
          display: "flex", alignItems: "center", justifyContent: "center", ...rise(f, 26) }}>
          <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 26, letterSpacing: 3, color: D.goldL, textAlign: "center" }}>SUBSCRIBE</div>
        </div>
        <div style={{ position: "absolute", bottom: 70, left: 0, right: 0, textAlign: "center", fontFamily: SANS, fontSize: 30, color: D.ivory2, letterSpacing: 2 }}>© 2026 Vale Haven Productions</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
