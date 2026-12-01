import type React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import type { Shot } from "./Enoch";
import { C, clamp, fadeAt, SERIF, DISPLAY, SANS } from "./ui";

// Code-built educational graphics for "The Book of Enoch" (all facts from the approved script / research notes).
const FPS = 24;
const rel = (s: Shot, k: number) => (s.reveal && s.reveal[k] !== undefined ? Math.round((s.reveal[k] - s.start) * FPS) : 10 + k * 20);

const Board: React.FC<{ children: React.ReactNode; title?: string; kicker?: string; kickerColor?: string }> = ({ children, title, kicker, kickerColor }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], [1, 1.035], clamp);
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, #2A3D59 0%, ${C.navy} 100%)` }}>
      {/* layered paper backdrop */}
      <AbsoluteFill style={{ transform: `scale(${z})` }}>
        <div style={{ position: "absolute", left: 60, right: 60, top: 54, bottom: 54, background: C.paper2, borderRadius: 14, transform: "rotate(-0.4deg)", boxShadow: "0 14px 26px rgba(0,0,0,0.35)" }} />
        <div style={{ position: "absolute", left: 76, right: 76, top: 66, bottom: 66, background: C.paper, borderRadius: 12, boxShadow: "0 6px 12px rgba(0,0,0,0.18)", padding: "56px 90px" }}>
          {kicker ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 26, letterSpacing: 4, color: kickerColor ?? C.burgundy, opacity: fadeAt(f, 2, 12) }}>{kicker.toUpperCase()}</div> : null}
          {title ? <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 70, color: C.navy, marginTop: 4, opacity: fadeAt(f, 4, 12), lineHeight: 1.05 }}>{title}</div> : null}
          {children}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const pop = (f: number, at: number) => interpolate(f, [at, at + 12], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });

const Chip: React.FC<{ at: number; children: React.ReactNode; color?: string; strong?: boolean; w?: number; style?: React.CSSProperties }> = ({ at, children, color = C.navy, strong, w, style }) => {
  const f = useCurrentFrame();
  const p = pop(f, at);
  return (
    <div style={{ width: w, opacity: Math.min(1, p * 1.5), transform: `perspective(700px) rotateX(${(1 - p) * 80}deg)`, transformOrigin: "50% 100%",
      background: strong ? color : "#FFFDF8", color: strong ? C.paper : color, border: `3px solid ${color}`, borderRadius: 8,
      padding: "14px 20px", fontFamily: SERIF, fontWeight: 600, fontSize: 40, textAlign: "center", boxShadow: "0 5px 10px rgba(20,20,30,0.2)", ...style }}>
      {children}
    </div>
  );
};

// ---- Genesis 5 line (Adam → Enoch) + Cain's Enoch (Genesis 4:17) ----
const Tree: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const names = ["Adam", "Seth", "Enos", "Cainan", "Mahalaleel", "Jared", "Enoch"];
  const at = names.map((_, k) => rel(s, k));
  const cainAt = rel(s, 7);
  return (
    <Board kicker="Genesis 5 · Scripture" kickerColor={C.navy} title="From Adam to Enoch">
      <div style={{ position: "absolute", left: 90, right: 90, top: 250, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
        {names.map((n, k) => (
          <div key={n} style={{ display: "flex", alignItems: "center" }}>
            <Chip at={at[k]} strong={n === "Enoch"} color={n === "Enoch" ? C.burgundy : C.navy} style={{ fontSize: 36, padding: "12px 14px" }}>
              <div style={{ fontFamily: SANS, fontSize: 18, fontWeight: 600, opacity: 0.75 }}>{k + 1}</div>{n}
            </Chip>
            {k < names.length - 1 ? <div style={{ width: 30, height: 4, background: C.gold, opacity: fadeAt(f, at[k + 1] - 4, 8), marginLeft: 6 }} /> : null}
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", right: 110, top: 420, fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 40, color: C.burgundy, opacity: fadeAt(f, at[6] + 10, 14) }}>
        the seventh from Adam, counting Adam himself
      </div>
      <div style={{ position: "absolute", left: 90, top: 560, display: "flex", alignItems: "center", gap: 18, opacity: fadeAt(f, cainAt, 14) }}>
        <Chip at={cainAt} color={C.sage} style={{ fontSize: 36 }}>Adam</Chip>
        <div style={{ width: 40, height: 4, background: C.sage }} />
        <Chip at={cainAt + 8} color={C.sage} style={{ fontSize: 36 }}>Cain</Chip>
        <div style={{ width: 40, height: 4, background: C.sage }} />
        <Chip at={cainAt + 16} color={C.sage} style={{ fontSize: 36 }}>Enoch</Chip>
        <div style={{ fontFamily: SANS, fontSize: 30, color: C.ink, marginLeft: 20 }}>Genesis 4:17 · <b>a different Enoch</b></div>
      </div>
    </Board>
  );
};

// ---- "and he died" ----
const Died: React.FC<{ s: Shot }> = ({ s }) => {
  const rows: [string, string, string][] = [["Adam", "and he died.", "Genesis 5:5"], ["Seth", "and he died.", "Genesis 5:8"], ["Enos", "and he died.", "Genesis 5:11"],
    ["Enoch", "and he was not; for God took him.", "Genesis 5:24"]];
  return (
    <Board kicker="Genesis 5 · Scripture" kickerColor={C.navy} title="A pattern — and a break in it">
      <div style={{ marginTop: 50, display: "flex", flexDirection: "column", gap: 26 }}>
        {rows.map(([n, t, r], k) => (
          <div key={n} style={{ display: "flex", alignItems: "center", gap: 30 }}>
            <Chip at={rel(s, Math.min(k, 3))} w={260} strong={k === 3} color={k === 3 ? C.burgundy : C.navy}>{n}</Chip>
            <Chip at={rel(s, Math.min(k, 3)) + 6} color={k === 3 ? C.burgundy : C.ink} style={{ fontStyle: "italic", fontSize: 44, flex: 1, textAlign: "left" }}>{t}</Chip>
            <div style={{ fontFamily: SANS, fontSize: 26, width: 220, color: C.ink, opacity: 0.8 }}>{r}</div>
          </div>
        ))}
      </div>
    </Board>
  );
};

// ---- three works called Enoch ----
const Three: React.FC<{ s: Shot }> = ({ s }) => {
  const items: [string, string, string][] = [["1 Enoch", "Ethiopic Enoch", "Today's subject"], ["2 Enoch", "Slavonic Enoch", "A separate work"], ["3 Enoch", "Hebrew Enoch", "A separate work"]];
  return (
    <Board kicker="Ancient writings" title="Three different works called Enoch">
      <div style={{ marginTop: 90, display: "flex", gap: 50, justifyContent: "center" }}>
        {items.map(([a, b, c], k) => (
          <Chip key={a} at={rel(s, k)} w={480} strong={k === 0} color={k === 0 ? C.burgundy : C.navy} style={{ padding: "40px 20px" }}>
            <div style={{ fontFamily: DISPLAY, fontSize: 60 }}>{a}</div>
            <div style={{ fontSize: 44, marginTop: 10 }}>{b}</div>
            <div style={{ fontFamily: SANS, fontSize: 26, marginTop: 18, opacity: 0.85 }}>{c}</div>
          </Chip>
        ))}
      </div>
    </Board>
  );
};

// ---- the five sections of 1 Enoch as pop-up pages ----
const SECTIONS: [string, string][] = [["The Book of the Watchers", "1–36"], ["The Book of Parables (Similitudes)", "37–71"], ["The Astronomical Book", "72–82"],
  ["The Book of Dream Visions", "83–90"], ["The Epistle of Enoch", "91–108"]];
const Five: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const q = !!s.qumran, par = !!s.parables;
  return (
    <Board kicker={q ? "Dead Sea Scrolls · Qumran" : "Ancient writing · 1 Enoch"} title={q ? "Aramaic fragments found for four of five sections" : par ? "The Book of Parables" : "1 Enoch: 108 chapters in five sections"}>
      <div style={{ position: "absolute", left: 90, right: 90, bottom: 110, display: "flex", gap: 24, alignItems: "flex-end" }}>
        {SECTIONS.map(([n, ch], k) => {
          const at = q || par ? 16 + k * 8 : rel(s, k);
          const dim = (par && k !== 1) ? 0.35 : 1;
          const missing = q && k === 1;
          return (
            <div key={n} style={{ flex: 1, opacity: dim }}>
              <Chip at={at} strong={par && k === 1} color={missing ? "#8C8C8C" : k === 1 && par ? C.burgundy : C.navy} style={{ height: 330, display: "flex", flexDirection: "column", justifyContent: "space-between", padding: "26px 14px" }}>
                <div style={{ fontFamily: SANS, fontSize: 22, fontWeight: 600, letterSpacing: 2, opacity: 0.8 }}>SECTION {k + 1}</div>
                <div style={{ fontSize: 40, lineHeight: 1.1 }}>{n}</div>
                <div style={{ fontFamily: SANS, fontSize: 26 }}>chapters {ch}</div>
              </Chip>
              {q ? (
                <div style={{ textAlign: "center", marginTop: 14, fontFamily: SANS, fontWeight: 600, fontSize: 26, color: missing ? "#6b6b6b" : C.sage, opacity: fadeAt(f, 40 + k * 8, 12) }}>
                  {missing ? "no fragments identified" : "✓ fragments at Qumran"}
                </div>) : null}
            </div>
          );
        })}
      </div>
    </Board>
  );
};

// ---- interpretations of "sons of God" ----
const Interp: React.FC<{ s: Shot }> = ({ s }) => (
  <Board kicker="Interpretations · Genesis 6:2" kickerColor={C.sage} title="Who were the “sons of God”?">
    <div style={{ marginTop: 70, display: "flex", gap: 44, justifyContent: "center" }}>
      {["Heavenly beings", "The family line of Seth", "Powerful rulers or kings"].map((t, k) => (
        <Chip key={t} at={rel(s, k)} w={500} color={C.sage} style={{ padding: "60px 20px", fontSize: 50 }}>{t}</Chip>
      ))}
    </div>
    <div style={{ position: "absolute", bottom: 70, left: 90, fontFamily: SANS, fontSize: 28, color: C.ink, opacity: 0.85 }}>Three views held by biblical interpreters — Genesis itself does not say.</div>
  </Board>
);

// ---- canon comparison ----
const Canon: React.FC<{ s: Shot }> = ({ s }) => {
  const rows: [string, string, number | null][] = [["Most Protestant Bibles", "66 books", 66], ["Roman Catholic Bibles", "73 books", 73],
    ["Eastern Orthodox traditions", "additional books (varies)", null], ["Ethiopian Orthodox Tewahedo", "broader canon — includes 1 Enoch", null]];
  const hl = !!s.highlight;
  return (
    <Board kicker="Canons compared" title={hl ? "Which Bible?" : "Not every Bible has the same books"}>
      <div style={{ marginTop: 46, display: "flex", flexDirection: "column", gap: 22 }}>
        {rows.map(([a, b, n], k) => {
          const at = hl ? 10 + k * 6 : rel(s, k);
          const eth = k === 3;
          return (
            <div key={a} style={{ display: "flex", alignItems: "center", gap: 28, opacity: hl && !eth ? 0.45 : 1 }}>
              <Chip at={at} w={640} strong={eth} color={eth ? C.burgundy : C.navy} style={{ textAlign: "left", fontSize: 42 }}>{a}</Chip>
              <Chip at={at + 6} color={eth ? C.burgundy : C.ink} style={{ flex: 1, textAlign: "left", fontSize: 42 }}>
                {n ? <><b style={{ fontFamily: DISPLAY }}>{n}</b> books</> : b}
              </Chip>
            </div>
          );
        })}
      </div>
    </Board>
  );
};

// ---- several developments, no single decree ----
const Reasons: React.FC<{ s: Shot }> = ({ s }) => {
  const items = ["The eventual Jewish canon did not include 1 Enoch", "Questions about its authorship and authenticity", "How widely the churches received and read it"];
  return (
    <Board kicker="History" title="No single decree — several developments">
      <div style={{ marginTop: 60, display: "flex", flexDirection: "column", gap: 30 }}>
        {items.map((t, k) => (
          <div key={t} style={{ display: "flex", alignItems: "center", gap: 30 }}>
            <Chip at={rel(s, k)} w={130} strong color={C.navy} style={{ fontFamily: DISPLAY, fontSize: 54 }}>{k + 1}</Chip>
            <Chip at={rel(s, k) + 6} color={C.ink} style={{ flex: 1, textAlign: "left", fontSize: 48 }}>{t}</Chip>
          </div>
        ))}
      </div>
    </Board>
  );
};

// ---- what we can establish ----
const Timeline: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const items: [string, string][] = [["Before Christ", "Large parts of 1 Enoch already exist"], ["1st century AD", "Jude draws on 1 Enoch 1:9"],
    ["Dead Sea Scrolls", "Copies kept by ancient Jewish communities"], ["c. AD 200 – 4th c.", "Christians debate it: Tertullian, Jerome"],
    ["Canons form", "Most traditions do not include it"], ["Ethiopia", "Preserved as Scripture"]];
  const line = interpolate(f, [rel(s, 0) - 6, rel(s, 5) + 10], [0, 100], clamp);
  return (
    <Board kicker="Summary" title="What the evidence establishes">
      <div style={{ position: "absolute", left: 120, right: 120, top: 400, height: 6, background: C.sand }}>
        <div style={{ width: `${line}%`, height: "100%", background: C.gold }} />
      </div>
      <div style={{ position: "absolute", left: 90, right: 90, top: 330, display: "flex", justifyContent: "space-between" }}>
        {items.map(([d, t], k) => {
          const up = k % 2 === 0;
          const p = pop(f, rel(s, k));
          return (
            <div key={d} style={{ width: 270, position: "relative", height: 160, opacity: Math.min(1, p * 1.5) }}>
              <div style={{ position: "absolute", left: 125, top: 58, width: 26, height: 26, borderRadius: 13, background: k === 5 ? C.burgundy : C.navy, transform: `scale(${p})` }} />
              <div style={{ position: "absolute", left: 0, right: 0, [up ? "bottom" : "top"]: up ? 120 : 110, textAlign: "center" }}>
                <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 28, color: k === 5 ? C.burgundy : C.navy, letterSpacing: 1 }}>{d}</div>
                <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 40, color: C.ink, lineHeight: 1.1, marginTop: 6 }}>{t}</div>
              </div>
            </div>
          );
        })}
      </div>
    </Board>
  );
};

// ---- paper maps (equirectangular; simplified coastlines) ----
type LL = [number, number];
const MED: LL[] = [[18, 42], [18, 31.5], [25, 31.6], [29, 30.9], [31, 31.5], [32.3, 31.2], [34.2, 31.3], [34.9, 32.4], [35.1, 33.2], [35.5, 33.9], [35.9, 34.9], [36, 36.2], [34.5, 36.8], [32, 36.1], [29, 36.6], [27, 37.2], [26, 42]];
const RED: LL[] = [[32.5, 29.95], [32.7, 29.3], [33.2, 28.4], [33.8, 27.4], [34.6, 25.8], [35.5, 24], [36.8, 22], [37.3, 20], [38.2, 18.3], [39.3, 16], [40.5, 14.8], [41.7, 13.6], [43.3, 12.6],
  [43.5, 12.8], [42.8, 14.5], [42.5, 15.8], [41.3, 17.8], [40.2, 19.8], [39.1, 21.6], [38.5, 23.5], [37.2, 25], [36.4, 26.5], [35.2, 28.0], [34.95, 29.5], [34.85, 29.45], [34.4, 28.0], [34.25, 27.8], [33.6, 28.3], [32.6, 29.9]];
const ADEN: LL[] = [[43.3, 12.6], [43.5, 12.8], [45, 12.8], [48, 14], [52, 15.6], [56, 15], [56, 8], [51.3, 10.5], [48, 11.2], [44.5, 10.4], [43.3, 11.6]];
const DEAD: LL[] = [[35.47, 31.78], [35.56, 31.75], [35.6, 31.5], [35.55, 31.12], [35.45, 31.0], [35.4, 31.3], [35.43, 31.6]];
const GAL: LL[] = [[35.55, 32.9], [35.65, 32.88], [35.65, 32.72], [35.57, 32.7], [35.52, 32.8]];
const JORDAN: LL[] = [[35.57, 32.7], [35.58, 32.4], [35.55, 32.1], [35.56, 31.78]];

const Map: React.FC<{ view: [number, number, number, number]; markers: { ll: LL; name: string; at: number; color?: string; dx?: number; dy?: number }[];
  seaLabels?: { ll: LL; t: string; size?: number }[]; thread?: [LL, LL, number]; route?: boolean; kicker: string; title: string; caption: string }> =
  ({ view, markers, seaLabels = [], thread, kicker, title, caption }) => {
    const f = useCurrentFrame();
    const [lon0, lat1, lon1, lat0] = view; // west, north, east, south
    const W = 1560, H = 640;
    const k = Math.min(W / (lon1 - lon0), H / (lat1 - lat0));
    const ox = (W - (lon1 - lon0) * k) / 2, oy = (H - (lat1 - lat0) * k) / 2;
    const xy = ([lo, la]: LL) => [ox + (lo - lon0) * k, oy + (lat1 - la) * k];
    const poly = (pts: LL[]) => pts.map((p) => xy(p).join(",")).join(" ");
    const ent = interpolate(f, [0, 16], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    return (
      <Board kicker={kicker} title={title}>
        <div style={{ position: "absolute", left: 90, top: 230, width: W, height: H, borderRadius: 10, overflow: "hidden", opacity: ent, transform: `translateY(${(1 - ent) * 30}px)`,
          boxShadow: "inset 0 0 0 3px rgba(34,52,79,0.25)" }}>
          <svg width={W} height={H}>
            <rect width={W} height={H} fill={C.land} />
            {[MED, RED, ADEN, DEAD, GAL].map((p, i) => (
              <g key={i}>
                <polygon points={poly(p)} fill={C.sea2} transform="translate(5,5)" />
                <polygon points={poly(p)} fill={C.sea} stroke="#3C6E8F" strokeWidth={2} />
              </g>
            ))}
            <polyline points={poly(JORDAN)} fill="none" stroke={C.sea} strokeWidth={Math.max(2, k * 0.03)} />
            {thread ? (() => {
              const [a, b] = [xy(thread[0]), xy(thread[1])];
              const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
              const d = interpolate(f, [thread[2], thread[2] + 40], [len, 0], clamp);
              return <line x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke="#B3262E" strokeWidth={5} strokeDasharray={len} strokeDashoffset={d} strokeLinecap="round" />;
            })() : null}
            {seaLabels.map((l) => { const [x, y] = xy(l.ll); return <text key={l.t} x={x} y={y} fill="#EAF2F7" fontFamily="Cormorant, serif" fontStyle="italic" fontWeight={500} fontSize={l.size ?? 34} textAnchor="middle" opacity={fadeAt(f, 14, 14)}>{l.t}</text>; })}
            {markers.map((m) => {
              const [x, y] = xy(m.ll); const p = pop(f, m.at);
              return (
                <g key={m.name} opacity={Math.min(1, p * 1.5)}>
                  <circle cx={x} cy={y} r={12 * p} fill={m.color ?? C.burgundy} stroke={C.paper} strokeWidth={4} />
                  <text x={x + (m.dx ?? 22)} y={y + (m.dy ?? 10)} fill={C.ink} fontFamily="Inter, sans-serif" fontWeight={600} fontSize={32} stroke={C.paper} strokeWidth={6} paintOrder="stroke">{m.name}</text>
                </g>);
            })}
          </svg>
        </div>
        <div style={{ position: "absolute", left: 90, bottom: 46, fontFamily: SANS, fontSize: 30, color: C.ink, opacity: fadeAt(f, 30, 14) }}>{caption}</div>
      </Board>
    );
  };

const Bruce: React.FC = () => {
  const f = useCurrentFrame();
  const d = interpolate(f, [12, 44], [1, 0], { ...clamp, easing: Easing.inOut(Easing.sin) });
  return (
    <Board kicker="History · late 18th century" title="Ethiopic copies of 1 Enoch reach Europe">
      <svg width={1560} height={560} style={{ position: "absolute", left: 90, top: 260 }}>
        <path d="M 260 470 C 520 420, 760 120, 1300 100" fill="none" stroke="#B3262E" strokeWidth={6} strokeDasharray="1600" strokeDashoffset={1600 * d} strokeLinecap="round" />
      </svg>
      <div style={{ position: "absolute", left: 160, top: 640 }}><Chip at={10} strong color={C.sage} w={420} style={{ fontSize: 46 }}>Ethiopia</Chip></div>
      <div style={{ position: "absolute", left: 1170, top: 260 }}><Chip at={42} strong color={C.navy} w={420} style={{ fontSize: 46 }}>Europe</Chip></div>
      <div style={{ position: "absolute", left: 620, top: 520, fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 44, color: C.burgundy, opacity: fadeAt(f, 24, 14) }}>Scottish traveller James Bruce</div>
      <div style={{ position: "absolute", left: 90, bottom: 46, fontFamily: SANS, fontSize: 30, color: C.ink, opacity: fadeAt(f, 30, 14) }}>Bruce returned with Ethiopic manuscripts of 1 Enoch in 1773; English translations followed.</div>
    </Board>
  );
};

export const Gfx: React.FC<{ s: Shot }> = ({ s }) => {
  switch (s.g) {
    case "tree": return <Tree s={s} />;
    case "died": return <Died s={s} />;
    case "three": return <Three s={s} />;
    case "five": return <Five s={s} />;
    case "interp": return <Interp s={s} />;
    case "canon": return <Canon s={s} />;
    case "reasons": return <Reasons s={s} />;
    case "timeline": return <Timeline s={s} />;
    case "mapBruce": return <Bruce />;
    case "mapQumran": return (
      <Map view={[33.9, 33.3, 37.1, 30.6]} kicker="Map · Dead Sea" title="The caves of Qumran"
        markers={[{ ll: [35.46, 31.74], name: "Qumran", at: 30, dx: 24, dy: -6 }, { ll: [35.22, 31.78], name: "Jerusalem", at: 44, color: C.navy, dx: -190, dy: 10 }]}
        seaLabels={[{ ll: [34.35, 32.6], t: "Mediterranean Sea" }, { ll: [35.95, 31.3], t: "Dead Sea", size: 30 }]}
        caption="Ancient manuscripts were discovered in caves near the Dead Sea, beginning in 1947." />);
    case "mapLink": return (
      <Map view={[27, 34, 50, 10]} kicker="Map" title="Two witnesses, far apart"
        markers={[{ ll: [35.46, 31.74], name: "Qumran", at: 20, dx: 22, dy: -10 }, { ll: [38.72, 14.13], name: "Aksum, Ethiopia", at: 34, color: C.sage, dx: -280, dy: 40 }]}
        thread={[[35.46, 31.74], [38.72, 14.13], 46]}
        seaLabels={[{ ll: [30.5, 33.2], t: "Mediterranean" }, { ll: [40.1, 18.0], t: "Red Sea" }, { ll: [48.0, 12.6], t: "Gulf of Aden", size: 26 }]}
        caption="Text preserved in Ethiopia — and Aramaic fragments of the same book found at Qumran." />);
    case "mapAksum": return (
      <Map view={[33, 21, 51, 7]} kicker="Map · Ethiopia" title="The Kingdom of Aksum"
        markers={[{ ll: [38.72, 14.13], name: "Aksum", at: 24, color: C.burgundy }]}
        seaLabels={[{ ll: [40.1, 18.0], t: "Red Sea" }, { ll: [48.0, 12.6], t: "Gulf of Aden", size: 26 }]}
        caption="Christianity was established in the Kingdom of Aksum in the 4th century. Classical language: Ge'ez." />);
    default: return null;
  }
};
