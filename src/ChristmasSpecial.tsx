import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import plan from "./ep006-shots.json";
import { SignatureOpening, SIG_FRAMES, type PopupWorld } from "./Signature";
import { clamp, fadeAt, SERIF, DISPLAY, SANS } from "./ui";
import { CardL, Courses, Days, EndScreenL, GreekCardL, imgPath, kindColorL, L, LBg, LSheet, Months, rise, ScriptureCardL, type ShotX, Summary, Timeline, Tishri, WordsL } from "./ChristmasGfx";

// Bible, Sword & Truth — Episode 006, Christmas Special: "Was Jesus Really Born on December 25th?"
// Timeline = episodes/Episode 006 …/Production Files/shotplan.py (anchored to the recorded narration).
// LIGHT palette (ivory, champagne gold, soft blue, sage, cream, linen, sunlight); new images only (public/ep006), each shown once;
// no music (Lady Zelda adds her own). Built new; earlier episodes' compositions are not modified.

loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-400.woff2"), weight: "400" });
loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-700.woff2"), weight: "700" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-600.woff2"), weight: "600" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-500-italic.woff2"), weight: "500", style: "italic" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-600.woff2"), weight: "600" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-400.woff2"), weight: "400" });
loadFont({ family: "FreeSerif", url: staticFile("fonts/FreeSerif.ttf"), weight: "400" });

const P = plan as unknown as { fps: number; opening: number; total: number; voiceEnd: number; shots: ShotX[] };
export const EP6_FPS = P.fps;
export const EP6_FRAMES = Math.round(P.total * P.fps);
export const EP6_PLAN = P;
const XF = 0.7;
const LIB = "signature/S1-library.png";

// the ivory Christmas village that rises from the pages (back → front); the camera lands in the C01 village street
export const EP6_WORLD: PopupWorld = {
  layers: [
    { src: "ep006/popup/CP5-popup-sky-star.png", width: 1040, bottom: 640 },
    { src: "ep006/popup/CP4-popup-bethlehem-hills.png", width: 1160, bottom: 672 },
    { src: "ep006/popup/CP2-popup-trees.png", width: 1080, bottom: 712 },
    { src: "ep006/popup/CP1-popup-village.png", width: 960, bottom: 758 },
    { src: "ep006/popup/CP3-popup-snow.png", width: 1180, bottom: 812 },
  ],
  landscape: "ep006/img/C01-christmas-village",
};
const WORLD: PopupWorld = { ...EP6_WORLD, landscape: imgPath(EP6_WORLD.landscape) };

// soft morning sunlight over the library and the opening (light palette; never darkened)
const Sun: React.FC<{ strength?: number }> = ({ strength = 1 }) => (
  <>
    <AbsoluteFill style={{ background: "rgba(255,244,214,0.16)", mixBlendMode: "screen", opacity: strength }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 30%, rgba(255,247,225,0.35) 0%, rgba(0,0,0,0) 55%)", opacity: strength }} />
  </>
);

const LightSignature: React.FC<{ reverse?: boolean }> = ({ reverse = false }) => (
  <AbsoluteFill>
    <SignatureOpening world={WORLD} reverse={reverse} withMusic={false} />
    <Sun />
  </AbsoluteFill>
);

// plays a child timeline faster: inside, useCurrentFrame() = round(frame × speed)
const Speed: React.FC<{ speed: number; children: React.ReactNode }> = ({ speed, children }) => {
  const f = useCurrentFrame();
  return <Sequence from={f - Math.round(f * speed)} layout="none">{children}</Sequence>;
};

// ---------- stills: slow pan / subtle zoom with a gentle two-layer parallax (sharp front, soft wider back) ----------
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
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: L.cream }}>
      <AbsoluteFill style={{ transform: `scale(${z}) translate(${tx}%, ${ty}%)` }}>
        <Img src={staticFile(imgPath(src))} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(255,250,235,0) 65%, rgba(250,240,215,0.22) 100%)" }} />
    </AbsoluteFill>
  );
};

// ---------- overlays ----------
const ChapterLabel: React.FC<{ n: string; t: string }> = ({ n, t }) => {
  const f = useCurrentFrame();
  const inn = interpolate(f, [8, 26], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.4)) });
  const out = interpolate(f, [EP6_FPS * 5.2, EP6_FPS * 5.9], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 90, bottom: 90, opacity: Math.min(inn, out), transformOrigin: "50% 100%", transform: `perspective(900px) rotateX(${(1 - inn) * 70}deg)` }}>
      <LSheet pad="22px 46px 28px">
        <div style={{ fontFamily: DISPLAY, fontSize: 30, letterSpacing: 8, color: L.gold }}>{n.toUpperCase()}</div>
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 66, color: L.ink, marginTop: 4, lineHeight: 1.05 }}>{t}</div>
      </LSheet>
    </div>
  );
};

const Tag: React.FC<{ text: string; kind?: string }> = ({ text, kind }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: 70, top: 60, opacity: fadeAt(f, 8, 14), display: "flex", alignItems: "center", background: "rgba(255,253,247,0.94)",
      padding: "12px 26px 12px 20px", borderRadius: 6, boxShadow: "0 6px 14px rgba(90,70,40,0.2)", borderLeft: `10px solid ${kindColorL(kind)}`, maxWidth: 1500 }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: L.ink, letterSpacing: 1 }}>{text}</div>
    </div>
  );
};

const PresenterFig: React.FC<{ side: "left" | "right"; h?: number; enter?: number }> = ({ side, h = 900, enter = 4 }) => {
  const f = useCurrentFrame();
  const up = interpolate(f, [enter, enter + 20], [h * 0.9, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", bottom: -40, height: h, [side]: 90,
      transform: `translateY(${up}px)`, filter: "drop-shadow(0 16px 20px rgba(90,70,40,0.35))" }} />
  );
};

const Library: React.FC<{ zoom: number[]; focus: number[]; blur?: number }> = ({ zoom, focus, blur = 0 }) => (
  <AbsoluteFill>
    <AbsoluteFill style={{ filter: blur ? `blur(${blur}px)` : undefined }}><KenBurns src={LIB.replace(".png", "")} zoom={zoom} focus={focus} /></AbsoluteFill>
    <Sun />
  </AbsoluteFill>
);

// "Thank you for joining me …": Lady Zelda in the sunlit library
const PresenterShot: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  const side = s.side ?? "right";
  return (
    <AbsoluteFill>
      <Library zoom={[1.12, 1.2]} focus={[side === "right" ? 0.4 : 0.6, 0.6]} />
      <PresenterFig side={side} />
      <div style={{ position: "absolute", left: 140, top: 300, ...rise(f, 30) }}><div style={{ transform: "rotate(-1.5deg)" }}>
        <LSheet pad="30px 56px 36px">
          <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 56, color: L.gold, letterSpacing: 4 }}>A CHRISTMAS SPECIAL</div>
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 48, color: L.blueD, marginTop: 6 }}>Bible, Sword &amp; Truth</div>
        </LSheet>
      </div></div>
    </AbsoluteFill>
  );
};

// series title (after "So, settle in, open your Bible …"), over the open Bible by the frosted window (C04)
const TitleCard6: React.FC<{ s: ShotX }> = ({ s }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <LBg src={s.bg} blur={1.5} wash={0.28} zoom={[1.0, 1.06]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
        <LSheet pad="46px 90px 54px" style={{ ...rise(f, 4) }}>
          <div style={{ textAlign: "center" }}>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 28, letterSpacing: 8, color: L.gold, ...rise(f, 8) }}>A CHRISTMAS SPECIAL</div>
            <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 86, letterSpacing: 4, color: L.ink, marginTop: 14, lineHeight: 1.1, ...rise(f, 12) }}>WAS JESUS REALLY BORN<br />ON DECEMBER 25TH?</div>
            <div style={{ width: 820, height: 3, background: L.champagne, margin: "24px auto 20px", opacity: fadeAt(f, 24, 12) }} />
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 50, color: L.blueD, ...rise(f, 30) }}>Bible, Sword &amp; Truth</div>
          </div>
        </LSheet>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// MERRY CHRISTMAS over the ivory star above Bethlehem (C75), then the village folds back into the Bible in the library.
const StarCard: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <KenBurns src="ep006/img/C75-star-end-card" zoom={[1.0, 1.06]} focus={[0.5, 0.4]} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", paddingTop: 60 }}>
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 118, letterSpacing: 10, color: L.gold, WebkitTextStroke: "1px #8C6E2E",
          textShadow: "0 2px 0 #fffaf0, 0 8px 26px rgba(255,250,235,0.95)", ...rise(f, 30) }}>MERRY CHRISTMAS</div>
        <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 46, letterSpacing: 8, color: L.blueD, marginTop: 10, textShadow: "0 4px 16px rgba(255,250,235,0.95)", ...rise(f, 60) }}>BIBLE, SWORD &amp; TRUTH</div>
        <div style={{ marginTop: 30, ...rise(f, 96) }}>
          <LSheet pad="18px 44px 22px"><div style={{ textAlign: "center" }}>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 600, fontSize: 48, color: L.ink }}>“The Word was made flesh, and dwelt among us.”</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: L.gold, marginTop: 6 }}>JOHN 1:14 · KJV</div>
          </div></LSheet>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
const Closing: React.FC<{ s: ShotX }> = ({ s }) => {
  const starLen = Math.round((s.starLen ?? 12) * EP6_FPS);
  const sigLen = EP6_FPS * 8;
  return (
    <AbsoluteFill>
      <Sequence durationInFrames={starLen + Math.round(XF * EP6_FPS)}><StarCard /></Sequence>
      <Sequence from={starLen} durationInFrames={sigLen + Math.round(XF * EP6_FPS)}><Fade><Speed speed={SIG_FRAMES / sigLen}><LightSignature reverse /></Speed></Fade></Sequence>
    </AbsoluteFill>
  );
};
const Fade: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: interpolate(f, [0, XF * EP6_FPS], [0, 1], clamp) }}>{children}</AbsoluteFill>;
};

const ShotView: React.FC<{ s: ShotX }> = ({ s }) => {
  switch (s.kind) {
    case "img": return (
      <AbsoluteFill>
        <KenBurns src={s.src!} zoom={s.zoom} focus={s.focus} pan={s.pan} />
        {s.tag ? <Tag text={s.tag} kind={s.tagKind} /> : null}
      </AbsoluteFill>);
    case "kjv": return <ScriptureCardL s={s} />;
    case "card": return <CardL s={s} />;
    case "words": return <WordsL s={s} />;
    case "greek": return <GreekCardL s={s} />;
    case "title": return <TitleCard6 s={s} />;
    case "timeline": return <Timeline s={s} plate={imgPath("ep006/img/C11-parchment-plate")} />;
    case "courses": return <Courses s={s} />;
    case "months": return <Months s={s} />;
    case "tishri": return <Tishri s={s} />;
    case "days": return <Days s={s} />;
    case "summary": return <Summary s={s} />;
    case "presenter": return <PresenterShot s={s} />;
    case "closing": return <Closing s={s} />;
    case "endcards": return <EndScreenL lib={LIB} />;
    default: return null;
  }
};

// chapter openings lift like a pop-up page; everything else dissolves gently
const Entrance: React.FC<{ s: ShotX; children: React.ReactNode }> = ({ s, children }) => {
  const f = useCurrentFrame();
  if (s.chapter) {
    const p = interpolate(f, [0, 22], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    return <AbsoluteFill style={{ perspective: 1800 }}><AbsoluteFill style={{ transformOrigin: "50% 100%", transform: `rotateX(${(1 - p) * 55}deg)`, opacity: Math.min(1, p * 1.6) }}>{children}</AbsoluteFill></AbsoluteFill>;
  }
  return <AbsoluteFill style={{ opacity: interpolate(f, [0, XF * EP6_FPS], [0, 1], clamp) }}>{children}</AbsoluteFill>;
};

export const ChristmasSpecial: React.FC<{ withAudio?: boolean; hideBefore?: number }> = ({ withAudio = true, hideBefore = 0 }) => {
  const fps = EP6_FPS;
  const openLen = Math.round(P.opening * fps) + Math.round(XF * fps);
  return (
    <AbsoluteFill style={{ backgroundColor: L.cream }}>
      <Sequence durationInFrames={openLen} name="Signature opening (light)">
        <LightSignature />
      </Sequence>
      {P.shots.map((s, k) => {
        if (hideBefore > 0 && s.start < hideBefore - 0.05) return null;
        const from = Math.round(s.start * fps);
        const isLast = k === P.shots.length - 1;
        const dur = Math.round(s.end * fps) - from + (isLast ? 0 : Math.round(XF * fps));
        return (
          <Sequence key={s.i} name={`${s.i} ${s.kind} ${s.src ?? s.look ?? s.ref ?? ""}`} from={from} durationInFrames={dur} premountFor={fps}>
            <Entrance s={s}><ShotView s={s} />{s.chapter ? <ChapterLabel n={s.chapter} t={s.chapterTitle!} /> : null}</Entrance>
          </Sequence>
        );
      })}
      {withAudio ? <Audio src={staticFile("ep006/soundtrack.mp3")} /> : null}
    </AbsoluteFill>
  );
};
