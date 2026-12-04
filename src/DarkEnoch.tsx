import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import plan from "./ep002-shots.json";
import { SignatureOpening, SIG_FRAMES, type PopupWorld } from "./Signature";
import { clamp, fadeAt, SERIF, DISPLAY, SANS, WORD } from "./ui";
import { BgStill, Card, D, EndCards, imgPath, kindColor, MapView, Sheet, type Shot2, TitleCard, Tree, Words } from "./DarkGfx";

// Bible, Sword & Truth — Episode 002 "The Dark Side of Enoch — Part One: The Watchers".
// Timeline = episodes/Episode 002 …/Production Files/shotplan.py (anchored to the recorded narration).
// Darker than Episode 001 (midnight blue, charcoal, antique gold, amber) but kept clear for phones; no music (Lady Zelda adds her own).

loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-400.woff2"), weight: "400" });
loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-700.woff2"), weight: "700" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-600.woff2"), weight: "600" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-500-italic.woff2"), weight: "500", style: "italic" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-600.woff2"), weight: "600" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-400.woff2"), weight: "400" });
loadFont({ family: "FreeSerif", url: staticFile("fonts/FreeSerif.ttf"), weight: "400" });

const P = plan as unknown as { fps: number; opening: number; total: number; voiceEnd: number; shots: Shot2[] };
export const EP2_FPS = P.fps;
export const EP2_FRAMES = Math.round(P.total * P.fps);
export const EP2_PLAN = P;
const XF = 0.6;
const LIB = "signature/S1-library.png";

export const EP2_WORLD: PopupWorld = {
  layers: [
    { src: "ep002/popup/HP1-hermon.png", width: 1220, bottom: 700 },
    { src: "ep002/popup/HP2-town.png", width: 1120, bottom: 724 },
    { src: "ep002/popup/HP3-forest.png", width: 1260, bottom: 744 },
    { src: "ep002/popup/HP4-people.png", width: 820, bottom: 764 },
  ],
  landscape: "ep002/popup/HP5-hermon-landscape.png",
};

// the permanent library, graded darker for this episode (candle-warm centre, storm-blue edges)
const DarkGrade: React.FC<{ strength?: number }> = ({ strength = 1 }) => (
  <>
    <AbsoluteFill style={{ background: "rgba(14,20,38,0.42)", mixBlendMode: "multiply", opacity: strength }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 62%, rgba(255,170,80,0.10) 0%, rgba(0,0,0,0) 40%, rgba(6,8,16,0.6) 100%)", opacity: strength }} />
  </>
);

// signature opening/closing with Episode 002 pop-up layers; the grade lifts as the Hermon landscape takes over
const DarkSignature: React.FC<{ reverse?: boolean }> = ({ reverse = false }) => {
  const raw = useCurrentFrame();
  const f = reverse ? SIG_FRAMES - 1 - raw : raw;
  const g = interpolate(f, [11.4 * 24, 12.6 * 24], [1, 0], clamp);
  return (
    <AbsoluteFill>
      <SignatureOpening world={EP2_WORLD} reverse={reverse} withMusic={false} />
      <DarkGrade strength={g} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(30,40,60,0.35), rgba(0,0,0,0) 45%)", opacity: 1 - g }} />
    </AbsoluteFill>
  );
};

// ---------- stills ----------
const KenBurns: React.FC<{ src: string; zoom?: number[]; focus?: number[]; pan?: number[] }> = ({ src, zoom, focus, pan }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = interpolate(f, [0, durationInFrames], [0, 1], { ...clamp, easing: Easing.inOut(Easing.sin) });
  const z = zoom ? zoom[0] + (zoom[1] - zoom[0]) * p : 1.04;
  let fx = focus ? focus[0] : 0.5;
  const fy = focus ? focus[1] : 0.5;
  if (pan) fx = pan[0] + (pan[1] - pan[0]) * p;
  const maxOff = (z - 1) / 2;
  const tx = Math.max(-maxOff, Math.min(maxOff, (0.5 - fx) * (z - 1))) * 100 / z;
  const ty = Math.max(-maxOff, Math.min(maxOff, (0.5 - fy) * (z - 1))) * 100 / z;
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: D.black }}>
      <AbsoluteFill style={{ transform: `scale(${z}) translate(${tx}%, ${ty}%)` }}>
        <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 60%, rgba(6,8,14,0.38) 100%)" }} />
    </AbsoluteFill>
  );
};

// ---------- overlays ----------
const ChapterLabel: React.FC<{ n: string; t: string }> = ({ n, t }) => {
  const f = useCurrentFrame();
  const inn = interpolate(f, [8, 26], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.4)) });
  const out = interpolate(f, [EP2_FPS * 5.2, EP2_FPS * 5.9], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 90, bottom: 90, opacity: Math.min(inn, out), transformOrigin: "50% 100%", transform: `perspective(900px) rotateX(${(1 - inn) * 70}deg)` }}>
      <Sheet pad="24px 46px 30px" tint={D.night}>
        <div style={{ fontFamily: DISPLAY, fontSize: 30, letterSpacing: 8, color: D.goldL }}>{n.toUpperCase()}</div>
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 66, color: D.ivory, marginTop: 4, lineHeight: 1.05 }}>{t}</div>
      </Sheet>
    </div>
  );
};

const Tag: React.FC<{ text: string; kind?: string }> = ({ text, kind }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: 70, top: 60, opacity: fadeAt(f, 8, 14), display: "flex", alignItems: "center", background: "rgba(14,17,24,0.86)",
      padding: "12px 26px 12px 20px", borderRadius: 6, boxShadow: "0 6px 14px rgba(0,0,0,0.4)", borderLeft: `10px solid ${kindColor(kind)}` }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.ivory, letterSpacing: 1 }}>{text}</div>
    </div>
  );
};

const Kjv: React.FC<{ t: string; hi?: string }> = ({ t, hi }) => {
  const parts = t.split(/(\[[^\]]+\])/);
  const render = (p: string, k: number) => (p.startsWith("[") ? <i key={k}>{p.slice(1, -1)}</i> : <span key={k}>{p}</span>);
  if (!hi) return <>{parts.map(render)}</>;
  const i = t.indexOf(hi);
  return <>{render(t.slice(0, i), 0)}<span style={{ background: "rgba(184,145,63,0.35)", padding: "0 6px", borderRadius: 4 }}>{hi}</span>{render(t.slice(i + hi.length), 2)}</>;
};

const ScriptureCard: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const chars = (s.verses ?? []).reduce((a, v) => a + v[1].length, 0);
  const size = chars > 420 ? 42 : chars > 300 ? 46 : chars > 180 ? 52 : 60;
  const rise = interpolate(f, [0, 16], [40, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 34, opacity: fadeAt(f, 2, 14), transform: `translateY(${rise}px)` }}>
        <Sheet width={1440} pad="50px 80px 58px">
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", borderBottom: `2px solid ${D.gold}`, paddingBottom: 14, marginBottom: 26 }}>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, color: D.navy }}>{s.ref}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: D.gold }}>SCRIPTURE · KING JAMES VERSION</div>
          </div>
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.32, color: D.ink }}>
            {(s.verses ?? []).map(([n, t]) => <span key={n}><sup style={{ fontFamily: SANS, fontSize: size * 0.45, color: D.burgundy, marginRight: 6 }}>{n}</sup><Kjv t={t} hi={s.highlight} />{" "}</span>)}
          </div>
        </Sheet>
        {s.strongs ? (
          <div style={{ opacity: fadeAt(f, EP2_FPS * 4, 16) }}>
            <Sheet pad="18px 40px 22px" tint={D.night}>
              <div style={{ display: "flex", alignItems: "baseline", gap: 26 }}>
                <span style={{ fontFamily: WORD, fontSize: 56, color: D.goldL }}>{s.strongs[0]}</span>
                <span style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 44, color: D.ivory }}>{s.strongs[1]}</span>
                <span style={{ fontFamily: SANS, fontWeight: 600, fontSize: 26, color: D.goldL, letterSpacing: 2 }}>STRONG'S {s.strongs[2]}</span>
                <span style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 40, color: D.ivory }}>{s.strongs[3]}</span>
              </div>
            </Sheet>
          </div>) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const EnochCompare: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const jude: [string, string][] = [
    ["14", "And Enoch also, the seventh from Adam, prophesied of these, saying, Behold, the Lord cometh with ten thousands of his saints,"],
    ["15", "To execute judgment upon all, and to convince all that are ungodly among them of all their ungodly deeds which they have ungodly committed, and of all their hard [speeches] which ungodly sinners have spoken against him."],
  ];
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ flexDirection: "row", alignItems: "center", justifyContent: "center", gap: 50 }}>
        <div style={{ opacity: fadeAt(f, 2, 14) }}>
          <Sheet width={820} pad="40px 50px 46px">
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.navy }}>Jude 14–15</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 21, letterSpacing: 3, color: D.gold, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 20 }}>SCRIPTURE · KING JAMES VERSION</div>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 34, lineHeight: 1.3, color: D.ink }}>
              {jude.map(([n, t]) => <span key={n}><sup style={{ fontFamily: SANS, fontSize: 16, color: D.burgundy, marginRight: 5 }}>{n}</sup><Kjv t={t} />{" "}</span>)}
            </div>
          </Sheet>
        </div>
        <div style={{ opacity: fadeAt(f, EP2_FPS * 5, 16) }}>
          <Sheet width={820} pad="40px 50px 46px" tint="#F1E6DC">
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 50, color: D.burgundy }}>1 Enoch 1:9</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 21, letterSpacing: 3, color: D.burgundy, borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 20 }}>ANCIENT WRITING · TR. R. H. CHARLES (1917)</div>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 32, lineHeight: 1.3, color: D.ink }}>
              {(s.lines ?? []).map((l, k) => <div key={k} style={{ paddingLeft: k === 0 ? 0 : 26 }}>{l}</div>)}
            </div>
          </Sheet>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const PresenterFig: React.FC<{ side: "left" | "right"; h?: number; enter?: number; exitAt?: number }> = ({ side, h = 860, enter = 0, exitAt }) => {
  const f = useCurrentFrame();
  const up = interpolate(f, [enter, enter + 20], [h * 0.9, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const down = exitAt ? interpolate(f, [exitAt, exitAt + 16], [0, h * 0.9], { ...clamp, easing: Easing.in(Easing.cubic) }) : 0;
  return (
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", bottom: -40, height: h, [side]: 70,
      transform: `translateY(${up + down}px)`, filter: "drop-shadow(0 16px 22px rgba(0,0,0,0.55)) brightness(0.96)" }} />
  );
};

const DarkLibrary: React.FC<{ zoom: number[]; focus: number[]; blur?: number }> = ({ zoom, focus, blur = 0 }) => (
  <AbsoluteFill>
    <AbsoluteFill style={{ filter: blur ? `blur(${blur}px)` : undefined }}><KenBurns src={LIB} zoom={zoom} focus={focus} /></AbsoluteFill>
    <DarkGrade />
  </AbsoluteFill>
);

const Note: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const side = s.side ?? "left";
  const exitAt = durationInFrames - 22;
  const cardIn = interpolate(f, [14, 32], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.3)) });
  const cardOut = interpolate(f, [exitAt - 6, exitAt + 8], [1, 0], clamp);
  return (
    <AbsoluteFill>
      <DarkLibrary zoom={[1.18, 1.24]} focus={[0.5, 0.55]} blur={7} />
      <PresenterFig side={side} exitAt={exitAt} />
      <div style={{ position: "absolute", top: 130, [side === "left" ? "right" : "left"]: 100, opacity: Math.min(cardIn, cardOut),
        transformOrigin: side === "left" ? "0% 50%" : "100% 50%", transform: `perspective(1200px) rotateY(${(1 - cardIn) * (side === "left" ? -60 : 60)}deg)` }}>
        <Sheet width={1080} pad="40px 58px 48px">
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 42, color: D.burgundy, marginBottom: 14 }}>Here's a note worth knowing.</div>
          <div style={{ display: "flex", alignItems: "baseline", gap: 28, borderTop: `2px solid ${D.gold}`, paddingTop: 18, flexWrap: "wrap" }}>
            <div style={{ fontFamily: WORD, fontSize: 88, color: D.navy, lineHeight: 1.1 }}>{s.word}</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 50, color: D.ink }}>{s.translit}</div>
          </div>
          {s.num ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.gold, letterSpacing: 2, marginTop: 8 }}>STRONG'S {s.num}</div> : null}
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: D.ink, marginTop: 14, lineHeight: 1.2 }}>{s.meaning}</div>
          {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SANS, fontSize: 32, color: D.slate, marginTop: k === 0 ? 22 : 8, opacity: fadeAt(f, 40 + k * 40, 14) }}>{l}</div>)}
        </Sheet>
      </div>
    </AbsoluteFill>
  );
};

const PresenterShot: React.FC<{ s: Shot2 }> = ({ s }) => {
  const f = useCurrentFrame();
  const side = s.side ?? "right";
  return (
    <AbsoluteFill>
      <DarkLibrary zoom={[1.12, 1.2]} focus={[side === "right" ? 0.4 : 0.6, 0.6]} />
      {/* warmer light for the subscription note (production order §10) */}
      {s.subscribe ? <AbsoluteFill style={{ background: "radial-gradient(ellipse at 60% 55%, rgba(255,180,90,0.16), rgba(0,0,0,0) 60%)" }} /> : null}
      <PresenterFig side={side} h={900} enter={4} />
      {s.subscribe ? (
        <div style={{ position: "absolute", right: 150, top: 300, opacity: fadeAt(f, EP2_FPS * 3, 18), transform: `rotate(-2deg) translateY(${interpolate(f, [EP2_FPS * 3, EP2_FPS * 3 + 18], [30, 0], clamp)}px)` }}>
          <Sheet pad="30px 56px 36px">
            <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 64, color: D.burgundy, letterSpacing: 4 }}>LIKE &amp; SUBSCRIBE</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 44, color: D.navy, marginTop: 6 }}>Bible, Sword &amp; Truth</div>
          </Sheet>
        </div>) : null}
    </AbsoluteFill>
  );
};

const ShotView: React.FC<{ s: Shot2 }> = ({ s }) => {
  switch (s.kind) {
    case "img": return (
      <AbsoluteFill>
        <KenBurns src={imgPath(s.src!)} zoom={s.zoom} focus={s.focus} pan={s.pan} />
        {s.tag ? <Tag text={s.tag} kind={s.tagKind} /> : null}
      </AbsoluteFill>);
    case "kjv": return <ScriptureCard s={s} />;
    case "enoch": return <EnochCompare s={s} />;
    case "note": return <Note s={s} />;
    case "presenter": return <PresenterShot s={s} />;
    case "library": return <DarkLibrary zoom={s.zoom ?? [1.1, 1.2]} focus={s.focus ?? [0.5, 0.7]} />;
    case "card": return <Card s={s} />;
    case "tree": return <Tree s={s} />;
    case "map": return <MapView s={s} />;
    case "words": return <Words s={s} />;
    case "title": return <TitleCard s={s} />;
    case "closing": return (
      <AbsoluteFill>
        <Sequence durationInFrames={SIG_FRAMES}><DarkSignature reverse /></Sequence>
        <Sequence from={SIG_FRAMES}><DarkLibrary zoom={[1.0, 1.08]} focus={[0.5, 0.7]} /></Sequence>
      </AbsoluteFill>);
    case "endcards": return <EndCards lib={LIB} />;
    default: return null;
  }
};

const Entrance: React.FC<{ s: Shot2; children: React.ReactNode }> = ({ s, children }) => {
  const f = useCurrentFrame();
  if (s.chapter) {
    const p = interpolate(f, [0, 20], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    return <AbsoluteFill style={{ perspective: 1800 }}><AbsoluteFill style={{ transformOrigin: "50% 100%", transform: `rotateX(${(1 - p) * 60}deg)`, opacity: Math.min(1, p * 1.6) }}>{children}</AbsoluteFill></AbsoluteFill>;
  }
  return <AbsoluteFill style={{ opacity: interpolate(f, [0, XF * EP2_FPS], [0, 1], clamp) }}>{children}</AbsoluteFill>;
};

export const DarkEnoch: React.FC<{ withAudio?: boolean; hideBefore?: number }> = ({ withAudio = true, hideBefore = 0 }) => {
  const fps = EP2_FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: D.black }}>
      <Sequence durationInFrames={Math.round(P.opening * fps) + Math.round(XF * fps)} name="Signature opening (dark)">
        <DarkSignature />
      </Sequence>
      {P.shots.map((s, k) => {
        if (hideBefore > 0 && s.start < hideBefore - 0.05) return null;   // preview joins: no carry-over from earlier shots
        const from = Math.round(s.start * fps);
        const isLast = k === P.shots.length - 1;
        const dur = Math.round(s.end * fps) - from + (isLast ? 0 : Math.round(XF * fps));
        return (
          <Sequence key={s.i} name={`${s.i} ${s.kind} ${s.src ?? s.look ?? s.ref ?? ""}`} from={from} durationInFrames={dur} premountFor={fps}>
            <Entrance s={s}><ShotView s={s} />{s.chapter ? <ChapterLabel n={s.chapter} t={s.chapterTitle!} /> : null}</Entrance>
          </Sequence>
        );
      })}
      {withAudio ? <Audio src={staticFile("ep002/soundtrack.mp3")} /> : null}
    </AbsoluteFill>
  );
};
