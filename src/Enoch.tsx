import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import plan from "./enoch-shots.json";
import { SignatureOpening, SIG_FRAMES } from "./Signature";
import { Gfx } from "./EnochGfx";
import { C, clamp, fadeAt, Paper, SERIF, DISPLAY, SANS, WORD } from "./ui";

// Bible, Sword & Truth — Episode 1 "The Book of Enoch".
// Timeline = episodes/book-of-enoch/shotplan.py (anchored to the recorded narration). Paper-diorama stills with slow
// push-ins, short dissolves; chapter starts rise in like a pop-up page. Scripture (KJV) and 1 Enoch are always labelled.

loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-400.woff2"), weight: "400" });
loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-700.woff2"), weight: "700" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-600.woff2"), weight: "600" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-500-italic.woff2"), weight: "500", style: "italic" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-600.woff2"), weight: "600" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-400.woff2"), weight: "400" });
loadFont({ family: "FreeSerif", url: staticFile("fonts/FreeSerif.ttf"), weight: "400" });

export type Shot = {
  i: number; kind: string; ch: number; start: number; end: number; src?: string; zoom?: number[]; focus?: number[]; pan?: number[];
  chapter?: string; chapterTitle?: string; tag?: string; labels?: string[]; side?: "left" | "right"; final?: boolean;
  ref?: string; verses?: [string, string][]; bg?: string; jude?: string; lines?: string[]; g?: string; reveal?: number[];
  word?: string; translit?: string; num?: string; meaning?: string; title?: string; qumran?: boolean; parables?: boolean; highlight?: boolean;
};
const P = plan as unknown as { fps: number; opening: number; total: number; voiceEnd: number; shots: Shot[] };
export const ENOCH_FPS = P.fps;
export const ENOCH_FRAMES = Math.round(P.total * P.fps);
const XF = 0.6; // dissolve (s)

// ---------- stills ----------
export const KenBurns: React.FC<{ src: string; zoom?: number[]; focus?: number[]; pan?: number[]; blur?: number; dim?: number }> = ({ src, zoom, focus, pan, blur = 0, dim = 0 }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = interpolate(f, [0, durationInFrames], [0, 1], { ...clamp, easing: Easing.inOut(Easing.sin) });
  const z = zoom ? zoom[0] + (zoom[1] - zoom[0]) * p : 1.04;
  let fx = focus ? focus[0] : 0.5;
  const fy = focus ? focus[1] : 0.5;
  if (pan) fx = pan[0] + (pan[1] - pan[0]) * p;
  const maxOff = (z - 1) / 2;
  const tx = Math.max(-maxOff, Math.min(maxOff, (0.5 - fx) * (z - 1))) * 100;
  const ty = Math.max(-maxOff, Math.min(maxOff, (0.5 - fy) * (z - 1))) * 100;
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: C.navy }}>
      <AbsoluteFill style={{ transform: `translate(${tx}%, ${ty}%) scale(${z * (blur ? 1.06 : 1)})`, filter: blur ? `blur(${blur}px)` : undefined }}>
        <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      {dim ? <AbsoluteFill style={{ background: `rgba(20,24,34,${dim})` }} /> : null}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 62%, rgba(10,12,18,0.32) 100%)" }} />
    </AbsoluteFill>
  );
};
const img = (s: string) => `enoch/img/${s}.png`;
const LIB = "signature/S1-library.png";

// ---------- overlays ----------
const ChapterLabel: React.FC<{ n: string; t: string }> = ({ n, t }) => {
  const f = useCurrentFrame();
  const fps = ENOCH_FPS;
  const inn = interpolate(f, [8, 26], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.4)) });
  const out = interpolate(f, [fps * 5.2, fps * 5.9], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 90, bottom: 90, opacity: Math.min(inn, out), transformOrigin: "50% 100%", transform: `perspective(900px) rotateX(${(1 - inn) * 70}deg)` }}>
      <Paper pad="26px 44px 30px">
        <div style={{ fontFamily: DISPLAY, fontSize: 30, letterSpacing: 8, color: C.burgundy }}>{n.toUpperCase()}</div>
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, color: C.ink, marginTop: 4, lineHeight: 1.05 }}>{t}</div>
      </Paper>
    </div>
  );
};

const Tag: React.FC<{ text: string; kind?: "enoch" | "scripture" | "interp" }> = ({ text, kind = "enoch" }) => {
  const f = useCurrentFrame();
  const o = fadeAt(f, 6, 14);
  const col = kind === "scripture" ? C.navy : kind === "interp" ? C.sage : C.burgundy;
  return (
    <div style={{ position: "absolute", left: 70, top: 64, opacity: o, display: "flex", alignItems: "center", gap: 14, background: C.paper,
      padding: "12px 24px 12px 18px", borderRadius: 6, boxShadow: "0 6px 14px rgba(20,20,30,0.28)", borderLeft: `10px solid ${col}` }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: C.ink, letterSpacing: 1 }}>{text}</div>
    </div>
  );
};

const BookLabels: React.FC<{ labels: string[] }> = ({ labels }) => {
  const f = useCurrentFrame();
  return (
    <>
      {labels.map((l, k) => (
        <div key={l} style={{ position: "absolute", top: 150, left: k === 0 ? 300 : 1060, width: 560, textAlign: "center", opacity: fadeAt(f, 14 + k * 10, 14) }}>
          <span style={{ background: C.paper, padding: "10px 28px", borderRadius: 6, fontFamily: SERIF, fontWeight: 600, fontSize: 52, color: k === 0 ? C.navy : C.burgundy,
            boxShadow: "0 6px 14px rgba(20,20,30,0.3)", borderBottom: `6px solid ${k === 0 ? C.navy : C.burgundy}` }}>{l}</span>
          <div style={{ marginTop: 22, fontFamily: SANS, fontSize: 26, color: C.paper, textShadow: "0 2px 6px rgba(0,0,0,0.7)" }}>{k === 0 ? "Scripture" : "Ancient writing · not in most Bibles"}</div>
        </div>
      ))}
    </>
  );
};

// KJV text: [bracketed] words are the KJV's italic (supplied) words
const Kjv: React.FC<{ t: string; size: number }> = ({ t, size }) => (
  <>
    {t.split(/(\[[^\]]+\])/).map((part, k) =>
      part.startsWith("[") ? <i key={k} style={{ fontStyle: "italic" }}>{part.slice(1, -1)}</i> : <span key={k}>{part}</span>)}
  </>
);

const ScriptureCard: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const chars = (s.verses ?? []).reduce((a, v) => a + v[1].length, 0);
  const size = chars > 420 ? 40 : chars > 300 ? 44 : chars > 180 ? 50 : 58;
  const rise = interpolate(f, [0, 16], [40, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill>
      <KenBurns src={img(s.bg!)} zoom={[1.02, 1.08]} blur={10} dim={0.35} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: fadeAt(f, 2, 14), transform: `translateY(${rise}px)` }}>
        <Paper width={1380} pad="54px 80px 60px" layered>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", borderBottom: `2px solid ${C.gold}`, paddingBottom: 16, marginBottom: 28 }}>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 60, color: C.navy }}>{s.ref}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: C.navy, opacity: 0.8 }}>SCRIPTURE · KING JAMES VERSION</div>
          </div>
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.32, color: C.ink }}>
            {(s.verses ?? []).map(([n, t]) => (
              <span key={n}><sup style={{ fontFamily: SANS, fontSize: size * 0.45, color: C.burgundy, marginRight: 6 }}>{n}</sup><Kjv t={t} size={size} />{" "}</span>
            ))}
          </div>
        </Paper>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const EnochCompare: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const jude: [string, string][] = [
    ["14", "And Enoch also, the seventh from Adam, prophesied of these, saying, Behold, the Lord cometh with ten thousands of his saints,"],
    ["15", "To execute judgment upon all, and to convince all that are ungodly among them of all their ungodly deeds which they have ungodly committed, and of all their hard [speeches] which ungodly sinners have spoken against him."],
  ];
  return (
    <AbsoluteFill>
      <KenBurns src={img("c06b-ten-thousands")} zoom={[1.08, 1.02]} blur={12} dim={0.4} />
      <AbsoluteFill style={{ flexDirection: "row", alignItems: "center", justifyContent: "center", gap: 46 }}>
        <div style={{ opacity: fadeAt(f, 2, 14) }}>
          <Paper width={820} pad="40px 50px 46px" layered>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: C.navy }}>Jude 14–15</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 21, letterSpacing: 3, color: C.navy, borderBottom: `2px solid ${C.gold}`, paddingBottom: 12, marginBottom: 20 }}>SCRIPTURE · KING JAMES VERSION</div>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 34, lineHeight: 1.3, color: C.ink }}>
              {jude.map(([n, t]) => <span key={n}><sup style={{ fontFamily: SANS, fontSize: 16, color: C.burgundy, marginRight: 5 }}>{n}</sup><Kjv t={t} size={34} />{" "}</span>)}
            </div>
          </Paper>
        </div>
        <div style={{ opacity: fadeAt(f, ENOCH_FPS * 3, 16) }}>
          <Paper width={820} pad="40px 50px 46px" layered tint="#F1E6DC">
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: C.burgundy }}>1 Enoch 1:9</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 21, letterSpacing: 3, color: C.burgundy, borderBottom: `2px solid ${C.gold}`, paddingBottom: 12, marginBottom: 20 }}>ANCIENT WRITING · TR. R. H. CHARLES (1917)</div>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 32, lineHeight: 1.3, color: C.ink }}>
              {(s.lines ?? []).map((l, k) => <div key={k} style={{ paddingLeft: k === 0 ? 0 : 26 }}>{l}</div>)}
            </div>
          </Paper>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// presenter rises into a lower corner; ivory/burgundy paper note beside her
const PresenterFig: React.FC<{ side: "left" | "right"; h?: number; enter?: number; exitAt?: number }> = ({ side, h = 860, enter = 0, exitAt }) => {
  const f = useCurrentFrame();
  const up = interpolate(f, [enter, enter + 20], [h * 0.9, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const down = exitAt ? interpolate(f, [exitAt, exitAt + 16], [0, h * 0.9], { ...clamp, easing: Easing.in(Easing.cubic) }) : 0;
  return (
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", bottom: -40, height: h, [side]: 70,
      transform: `translateY(${up + down}px)`, filter: "drop-shadow(0 16px 18px rgba(10,10,20,0.35))" }} />
  );
};

const Note: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const side = s.side ?? "left";
  const exitAt = durationInFrames - 22;
  const cardIn = interpolate(f, [14, 32], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.3)) });
  const cardOut = interpolate(f, [exitAt - 6, exitAt + 8], [1, 0], clamp);
  const strongs = !!s.word;
  return (
    <AbsoluteFill>
      <KenBurns src={LIB} zoom={[1.18, 1.24]} focus={[0.5, 0.55]} blur={7} dim={0.18} />
      <PresenterFig side={side} enter={0} exitAt={exitAt} />
      <div style={{ position: "absolute", top: 130, [side === "left" ? "right" : "left"]: 110, opacity: Math.min(cardIn, cardOut),
        transformOrigin: side === "left" ? "0% 50%" : "100% 50%", transform: `perspective(1200px) rotateY(${(1 - cardIn) * (side === "left" ? -60 : 60)}deg)` }}>
        <Paper width={1060} pad="40px 58px 48px" layered>
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 42, color: C.burgundy, marginBottom: 14 }}>Here's a note worth knowing.</div>
          {strongs ? (
            <>
              <div style={{ display: "flex", alignItems: "baseline", gap: 28, borderTop: `2px solid ${C.gold}`, paddingTop: 18 }}>
                <div style={{ fontFamily: WORD, fontSize: 92, color: C.navy, lineHeight: 1.1 }}>{s.word}</div>
                <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 50, color: C.ink }}>{s.translit}</div>
              </div>
              <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: C.burgundy, letterSpacing: 2, marginTop: 8 }}>STRONG'S {s.num}</div>
              <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 46, color: C.ink, marginTop: 14, lineHeight: 1.2 }}>{s.meaning}</div>
            </>
          ) : (
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, color: C.navy, borderTop: `2px solid ${C.gold}`, paddingTop: 16 }}>{s.title}</div>
          )}
          {(s.lines ?? []).map((l, k) => (
            <div key={k} style={{ fontFamily: SANS, fontSize: 32, color: C.ink, marginTop: k === 0 ? 22 : 8, opacity: fadeAt(f, 40 + k * 30, 14) }}>{l}</div>
          ))}
        </Paper>
      </div>
    </AbsoluteFill>
  );
};

const PresenterShot: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const side = s.side ?? "right";
  const endCard = s.final ? interpolate(f, [durationInFrames - ENOCH_FPS * 7, durationInFrames - ENOCH_FPS * 6], [0, 1], clamp) : 0;
  return (
    <AbsoluteFill>
      <KenBurns src={LIB} zoom={[1.12, 1.18]} focus={[side === "right" ? 0.42 : 0.58, 0.6]} />
      <PresenterFig side={side} h={900} enter={4} />
      {s.final ? (
        <AbsoluteFill style={{ opacity: endCard, background: "rgba(20,24,34,0.55)", alignItems: "center", justifyContent: "center" }}>
          <Paper pad="50px 90px 56px" layered>
            <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 84, color: C.navy, letterSpacing: 6, textAlign: "center" }}>BIBLE, SWORD &amp; TRUTH</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 46, color: C.burgundy, textAlign: "center", marginTop: 10 }}>Keep reading. Keep researching. Never stop asking questions.</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: C.ink, textAlign: "center", marginTop: 26, letterSpacing: 2 }}>SUBSCRIBE FOR THE NEXT INVESTIGATION</div>
          </Paper>
        </AbsoluteFill>
      ) : null}
    </AbsoluteFill>
  );
};

const Closing: React.FC = () => (
  <AbsoluteFill>
    <Sequence durationInFrames={SIG_FRAMES}><SignatureOpening reverse withMusic={false} /></Sequence>
    <Sequence from={SIG_FRAMES}><KenBurns src={LIB} zoom={[1.0, 1.1]} focus={[0.5, 0.7]} /></Sequence>
  </AbsoluteFill>
);

const ShotView: React.FC<{ s: Shot }> = ({ s }) => {
  switch (s.kind) {
    case "img": return (
      <AbsoluteFill>
        <KenBurns src={img(s.src!)} zoom={s.zoom} focus={s.focus} pan={s.pan} />
        {s.tag ? <Tag text={s.tag} /> : null}
        {s.labels ? <BookLabels labels={s.labels} /> : null}
      </AbsoluteFill>);
    case "kjv": return <ScriptureCard s={s} />;
    case "enoch": return <EnochCompare s={s} />;
    case "note": return <Note s={s} />;
    case "presenter": return <PresenterShot s={s} />;
    case "library": return <KenBurns src={LIB} zoom={s.zoom} focus={s.focus} />;
    case "closing": return <Closing />;
    case "gfx": return <Gfx s={s} />;
    default: return null;
  }
};

// chapter starts rise like a pop-up page; other cuts dissolve
const Entrance: React.FC<{ s: Shot; children: React.ReactNode }> = ({ s, children }) => {
  const f = useCurrentFrame();
  if (s.chapter) {
    const p = interpolate(f, [0, 20], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    return <AbsoluteFill style={{ perspective: 1800 }}><AbsoluteFill style={{ transformOrigin: "50% 100%", transform: `rotateX(${(1 - p) * 60}deg)`, opacity: Math.min(1, p * 1.6) }}>{children}</AbsoluteFill></AbsoluteFill>;
  }
  return <AbsoluteFill style={{ opacity: interpolate(f, [0, XF * ENOCH_FPS], [0, 1], clamp) }}>{children}</AbsoluteFill>;
};

export const Enoch: React.FC<{ from?: number; withAudio?: boolean }> = ({ withAudio = true }) => {
  const fps = ENOCH_FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: C.navy }}>
      <Sequence durationInFrames={Math.round(P.opening * fps) + Math.round(XF * fps)} name="Signature opening">
        <SignatureOpening withMusic={false} />
      </Sequence>
      {P.shots.map((s) => {
        const from = Math.round(s.start * fps);
        const isLast = s === P.shots[P.shots.length - 1];
        const dur = Math.round(s.end * fps) - from + (isLast ? 0 : Math.round(XF * fps));
        return (
          <Sequence key={s.i} name={`${s.i} ${s.kind} ${s.src ?? s.g ?? ""}`} from={from} durationInFrames={dur} premountFor={fps}>
            <Entrance s={s}><ShotView s={s} />{s.chapter ? <ChapterLabel n={s.chapter} t={s.chapterTitle!} /> : null}</Entrance>
          </Sequence>
        );
      })}
      {withAudio ? <Audio src={staticFile("enoch/soundtrack.mp3")} /> : null}
    </AbsoluteFill>
  );
};
