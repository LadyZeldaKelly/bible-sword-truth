import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import plan from "./ep003-shots.json";
import { SignatureOpening, SIG_FRAMES, type PopupWorld } from "./Signature";
import { clamp, fadeAt, SERIF, DISPLAY, SANS, WORD } from "./ui";
import { BgStill, Bars, Bed, Card, D, EndScreen, Five, imgPath, kindColor, Kjv, MapView, NextTitle, rise, Sheet, type Shot3, Six, TitleCard, WordCard, Words } from "./DarkerGfx";

// Bible, Sword & Truth — Episode 003 "The Darker Side of Enoch — Part Two: The Nephilim — Before the Flood and Afterward".
// Timeline = episodes/Episode 003 …/Production Files/shotplan.py (anchored to the recorded narration).
// Same darker look as Part One; no music (Lady Zelda adds her own). Episode 002 files are not touched.

loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-400.woff2"), weight: "400" });
loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-700.woff2"), weight: "700" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-600.woff2"), weight: "600" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-500-italic.woff2"), weight: "500", style: "italic" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-600.woff2"), weight: "600" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-400.woff2"), weight: "400" });
loadFont({ family: "FreeSerif", url: staticFile("fonts/FreeSerif.ttf"), weight: "400" });

const P = plan as unknown as { fps: number; opening: number; openNames: [number, string][]; total: number; voiceEnd: number; shots: Shot3[] };
export const EP3_FPS = P.fps;
export const EP3_FRAMES = Math.round(P.total * P.fps);
export const EP3_PLAN = P;
const XF = 0.6;
const LIB = "signature/S1-library.png";

export const EP3_WORLD: PopupWorld = {
  layers: [
    { src: "ep003/popup/NP1-popup-ark-mountains.png", width: 1220, bottom: 700 },
    { src: "ep003/popup/NP2-popup-canaan-city.png", width: 1120, bottom: 724 },
    { src: "ep003/popup/NP3-popup-hills-vines.png", width: 1260, bottom: 744 },
    { src: "ep003/popup/NP4-popup-people.png", width: 900, bottom: 764 },
  ],
  landscape: "ep003/img/NP5-landing-canaan-dusk.png",
};

const DarkGrade: React.FC<{ strength?: number }> = ({ strength = 1 }) => (
  <>
    <AbsoluteFill style={{ background: "rgba(14,20,38,0.42)", mixBlendMode: "multiply", opacity: strength }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 62%, rgba(255,170,80,0.10) 0%, rgba(0,0,0,0) 40%, rgba(6,8,16,0.6) 100%)", opacity: strength }} />
  </>
);

// signature opening / closing with the Episode 003 pop-up world (ark, Canaanite city, vineyards, the twelve spies)
const DarkSignature: React.FC<{ reverse?: boolean }> = ({ reverse = false }) => {
  const raw = useCurrentFrame();
  const f = reverse ? SIG_FRAMES - 1 - raw : raw;
  const g = interpolate(f, [11.4 * 24, 12.6 * 24], [1, 0], clamp);
  return (
    <AbsoluteFill>
      <SignatureOpening world={EP3_WORLD} reverse={reverse} withMusic={false} />
      <DarkGrade strength={g} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(30,40,60,0.35), rgba(0,0,0,0) 45%)", opacity: 1 - g }} />
    </AbsoluteFill>
  );
};

// plays a child timeline faster: inside, useCurrentFrame() = round(frame × speed)
const Speed: React.FC<{ speed: number; children: React.ReactNode }> = ({ speed, children }) => {
  const f = useCurrentFrame();
  return <Sequence from={f - Math.round(f * speed)} layout="none">{children}</Sequence>;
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
  const out = interpolate(f, [EP3_FPS * 5.2, EP3_FPS * 5.9], [1, 0], clamp);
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
      padding: "12px 26px 12px 20px", borderRadius: 6, boxShadow: "0 6px 14px rgba(0,0,0,0.4)", borderLeft: `10px solid ${kindColor(kind)}`, maxWidth: 1500 }}>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.ivory, letterSpacing: 1 }}>{text}</div>
    </div>
  );
};

// cold-open names (THE ANAKIM, THE REPHAIM …)
const NameOverlay: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 110, background: "linear-gradient(0deg, rgba(8,10,16,0.62), rgba(0,0,0,0) 45%)" }}>
      <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 112, letterSpacing: 10, color: D.ivory, textShadow: "0 6px 24px rgba(0,0,0,0.9)", ...rise(f, 1) }}>{text}</div>
    </AbsoluteFill>
  );
};

const ScriptureCard: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const chars = (s.verses ?? []).reduce((a, v) => a + v[1].length, 0);
  const size = chars > 420 ? 42 : chars > 300 ? 46 : chars > 180 ? 52 : 60;
  const up = interpolate(f, [0, 16], [40, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill>
      <BgStill src={s.bg} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 34, opacity: fadeAt(f, 2, 14), transform: `translateY(${up}px)` }}>
        <Sheet width={1440} pad="50px 80px 58px">
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", borderBottom: `2px solid ${D.gold}`, paddingBottom: 14, marginBottom: 26 }}>
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, color: D.navy }}>{s.ref}</div>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: D.gold }}>SCRIPTURE · KING JAMES VERSION</div>
          </div>
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.32, color: D.ink }}>
            {(s.verses ?? []).map(([n, t]) => <span key={n}><sup style={{ fontFamily: SANS, fontSize: size * 0.45, color: D.burgundy, marginRight: 6 }}>{n}</sup><Kjv t={t} hi={s.highlight} hiOn={fadeAt(f, 20, 16)} />{" "}</span>)}
          </div>
        </Sheet>
        {s.strongs ? (
          <div style={{ opacity: fadeAt(f, EP3_FPS * 4, 16) }}>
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

const PresenterFig: React.FC<{ side: "left" | "right"; h?: number; enter?: number; exitAt?: number }> = ({ side, h = 860, enter = 0, exitAt }) => {
  const f = useCurrentFrame();
  const up = interpolate(f, [enter, enter + 20], [h * 0.9, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const down = exitAt ? interpolate(f, [exitAt, exitAt + 16], [0, h * 0.9], { ...clamp, easing: Easing.in(Easing.cubic) }) : 0;
  return (
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", bottom: -40, height: h, [side]: 70,
      transform: `translateY(${up + down}px)`, filter: "drop-shadow(0 16px 22px rgba(0,0,0,0.55)) brightness(0.96)" }} />
  );
};

const Warm: React.FC = () => <AbsoluteFill style={{ background: "radial-gradient(ellipse at 55% 58%, rgba(255,180,90,0.18), rgba(0,0,0,0) 62%)" }} />;

const DarkLibrary: React.FC<{ zoom: number[]; focus: number[]; blur?: number; warm?: boolean }> = ({ zoom, focus, blur = 0, warm }) => (
  <AbsoluteFill>
    <AbsoluteFill style={{ filter: blur ? `blur(${blur}px)` : undefined }}><KenBurns src={LIB} zoom={zoom} focus={focus} /></AbsoluteFill>
    <DarkGrade strength={warm ? 0.75 : 1} />
    {warm ? <Warm /> : null}
  </AbsoluteFill>
);

// presenter + "Here's a note worth knowing." (a Hebrew/Greek word, or a short titled note)
const Note: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const side = s.side ?? "left";
  const exitAt = durationInFrames - 22;
  const cardIn = interpolate(f, [14, 32], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.3)) });
  const cardOut = interpolate(f, [exitAt - 6, exitAt + 8], [1, 0], clamp);
  const keep = s.title === "Elhanan and Goliath"; // continues straight into the Elhanan card: no exit
  return (
    <AbsoluteFill>
      <DarkLibrary zoom={[1.18, 1.24]} focus={[0.5, 0.55]} blur={7} />
      <PresenterFig side={side} exitAt={keep ? undefined : exitAt} />
      <div style={{ position: "absolute", top: 130, [side === "left" ? "right" : "left"]: 100, opacity: keep ? cardIn : Math.min(cardIn, cardOut),
        transformOrigin: side === "left" ? "0% 50%" : "100% 50%", transform: `perspective(1200px) rotateY(${(1 - cardIn) * (side === "left" ? -60 : 60)}deg)` }}>
        <Sheet width={1080} pad="40px 58px 48px">
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 42, color: D.burgundy, marginBottom: 14 }}>Here's a note worth knowing.</div>
          {s.word ? (
            <div style={{ display: "flex", alignItems: "baseline", gap: 28, borderTop: `2px solid ${D.gold}`, paddingTop: 18, flexWrap: "wrap" }}>
              <div style={{ fontFamily: WORD, fontSize: 88, color: D.navy, lineHeight: 1.1 }}>{s.word}</div>
              <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 50, color: D.ink }}>{s.translit}</div>
            </div>) : (
            <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 66, color: D.navy, borderTop: `2px solid ${D.gold}`, paddingTop: 18, lineHeight: 1.1 }}>{s.title}</div>)}
          {s.num ? <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 30, color: D.gold, letterSpacing: 2, marginTop: 8 }}>STRONG'S {s.num}</div> : null}
          <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 48, color: D.ink, marginTop: 14, lineHeight: 1.2 }}>{s.meaning}</div>
          {(s.lines ?? []).map((l, k) => <div key={k} style={{ fontFamily: SANS, fontSize: 32, color: D.slate, marginTop: k === 0 ? 22 : 8, opacity: fadeAt(f, 40 + k * 40, 14) }}>{l}</div>)}
        </Sheet>
      </div>
    </AbsoluteFill>
  );
};

// 2 Samuel 21:19 with the KJV italics; only "the brother of" turns gold; then 1 Chronicles 20:5 for comparison
const SAM = "And there was again a battle in Gob with the Philistines, where Elhanan the son of Jaare-oregim, a Beth-lehemite, slew [the brother of] Goliath the Gittite, the staff of whose spear [was] like a weaver's beam.";
const CHR = "And there was war again with the Philistines; and Elhanan the son of Jair slew Lahmi the brother of Goliath the Gittite, whose spear staff [was] like a weaver's beam.";
const VerseSheet: React.FC<{ ref_: string; t: string; hi?: string; hiOn?: number; width: number; size: number }> = ({ ref_, t, hi, hiOn, width, size }) => (
  <Sheet width={width} pad="38px 60px 46px">
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", borderBottom: `2px solid ${D.gold}`, paddingBottom: 12, marginBottom: 20 }}>
      <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 56, color: D.navy }}>{ref_}</div>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 22, letterSpacing: 3, color: D.gold }}>KING JAMES VERSION</div>
    </div>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.34, color: D.ink }}><Kjv t={t} hi={hi} hiOn={hiOn} strong /></div>
  </Sheet>
);
const Caption: React.FC = () => (
  <Sheet pad="16px 38px 20px" tint={D.night}><div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 46, color: D.goldL }}>Italicized words — supplied by the translators</div></Sheet>
);
const Elhanan: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const rv = (s.reveal ?? []).map((x) => Math.max(4, Math.round(x * EP3_FPS)));
  if ((s.stage ?? 1) === 1) {
    return (
      <AbsoluteFill>
        <DarkLibrary zoom={[1.24, 1.28]} focus={[0.5, 0.55]} blur={7} />
        <PresenterFig side="left" h={820} enter={-40} />
        <div style={{ position: "absolute", right: 90, top: 150, display: "flex", flexDirection: "column", alignItems: "flex-start", gap: 34, ...rise(f, 2) }}>
          <VerseSheet ref_="2 Samuel 21:19" t={SAM} hi="the brother of" hiOn={fadeAt(f, rv[0] ?? 60, 14)} width={1180} size={52} />
          <div style={rise(f, rv[1] ?? 200)}><Caption /></div>
        </div>
      </AbsoluteFill>
    );
  }
  const slide = interpolate(f, [rv[0] ?? 60, (rv[0] ?? 60) + 22], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill>
      <BgStill src="ep003/img/B35-elhanan-lahmi" />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 40, paddingTop: 70 }}>
        <div style={{ transform: `translateY(${(1 - slide) * 150}px) scale(${1 - slide * 0.1})`, opacity: fadeAt(f, 2, 12), display: "flex", alignItems: "center", gap: 30 }}>
          <VerseSheet ref_="2 Samuel 21:19" t={SAM} hi="the brother of" width={1240} size={44} />
        </div>
        <div style={{ opacity: slide * 0.9 + 0.1 * fadeAt(f, 2, 12), transform: `translateY(${(1 - slide) * 80}px)` }}>
          {slide > 0.01 ? <VerseSheet ref_="1 Chronicles 20:5" t={CHR} width={1240} size={44} /> : <Caption />}
        </div>
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 60, top: 40, opacity: slide }}><Caption /></div>
    </AbsoluteFill>
  );
};

// the Flood Tablet K.3375 — a real photograph (BabelStone, CC0, Wikimedia Commons)
const Photo: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(f, [0, durationInFrames], [1.0, 1.05], clamp);
  const withP = !!s.presenter;
  return (
    <AbsoluteFill>
      {withP ? <DarkLibrary zoom={[1.18, 1.24]} focus={[0.5, 0.55]} blur={7} /> : <BgStill src="ep003/img/B53-nineveh-library" dim={0.62} />}
      {withP ? <PresenterFig side="left" h={820} /> : null}
      <div style={{ position: "absolute", top: 70, [withP ? "right" : "left"]: withP ? 80 : 220, display: "flex", gap: 50, alignItems: "flex-start", ...rise(f, 6) }}>
        <Sheet pad="18px 18px 16px">
          <div style={{ width: withP ? 560 : 640, height: withP ? 634 : 724, overflow: "hidden", borderRadius: 4, background: "#111" }}>
            <Img src={staticFile(imgPath(s.src!))} style={{ width: "100%", height: "100%", objectFit: "cover", scale: String(z) }} />
          </div>
          <div style={{ fontFamily: SANS, fontSize: 20, color: D.slate, marginTop: 10 }}>Photograph · BabelStone · CC0 · Wikimedia Commons</div>
        </Sheet>
        <div style={{ display: "flex", flexDirection: "column", gap: 24, width: withP ? 480 : 760, marginTop: 40 }}>
          <div style={rise(f, 16)}>
            <Sheet pad="22px 34px 26px">
              {withP ? <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 36, color: D.burgundy, marginBottom: 10 }}>Here's a note worth knowing.</div> : null}
              <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 22, letterSpacing: 3, color: D.slate }}>PHOTOGRAPH · BRITISH MUSEUM</div>
              <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 56, color: D.navy, lineHeight: 1.05, marginTop: 6 }}>The Flood Tablet</div>
              <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 44, color: D.ink }}>K.3375</div>
              <div style={{ fontFamily: SANS, fontSize: 28, color: D.slate, marginTop: 8 }}>Epic of Gilgamesh, Tablet XI</div>
            </Sheet>
          </div>
          {s.caption ? <div style={rise(f, 40)}><Sheet pad="20px 34px 24px" tint={D.night}><div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 46, color: D.goldL, lineHeight: 1.15 }}>{s.caption}</div></Sheet></div> : null}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const PROMO: Record<string, { a: string; b: string }> = {
  subscribe: { a: "SUBSCRIBE", b: "Bible, Sword & Truth" },
  like: { a: "THUMBS UP", b: "if this documentary helps you" },
  comments: { a: "YOUR THOUGHTS", b: "in the comments below" },
};
const PresenterShot: React.FC<{ s: Shot3 }> = ({ s }) => {
  const f = useCurrentFrame();
  const side = s.side ?? "right";
  const promo = s.promo ? PROMO[s.promo] : undefined;
  return (
    <AbsoluteFill>
      <DarkLibrary zoom={s.stay ? [1.2, 1.24] : [1.12, 1.2]} focus={[side === "right" ? 0.4 : 0.6, 0.6]} warm={s.warm} />
      <PresenterFig side={side} h={900} enter={s.stay ? -40 : 4} />
      {promo ? (
        <div style={{ position: "absolute", right: 150, top: 300, ...rise(f, 10) }}><div style={{ transform: "rotate(-2deg)" }}>
          <Sheet pad="30px 56px 36px">
            <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 70, color: D.burgundy, letterSpacing: 4 }}>{promo.a}</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 46, color: D.navy, marginTop: 6 }}>{promo.b}</div>
          </Sheet>
        </div></div>) : null}
      {s.promo === "question" ? (
        <div style={{ position: "absolute", right: 120, top: 280, ...rise(f, 8) }}>
          <Sheet width={900} pad="36px 56px 42px">
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: D.gold, marginBottom: 12 }}>TELL ME IN THE COMMENTS</div>
            <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 600, fontSize: 62, color: D.ink, lineHeight: 1.2 }}>How do you believe the giants appeared after the Flood?</div>
          </Sheet>
        </div>) : null}
    </AbsoluteFill>
  );
};

const Closing: React.FC<{ s: Shot3 }> = ({ s }) => {
  const { durationInFrames } = useVideoConfig();
  const sigLen = Math.max(EP3_FPS * 6, durationInFrames - EP3_FPS);   // the reverse signature fits the spoken lines
  const speed = SIG_FRAMES / sigLen;
  const nextAt = Math.round(((s.reveal ?? [3])[0] - 0.2) * EP3_FPS);
  return (
    <AbsoluteFill>
      <Sequence durationInFrames={sigLen}><Speed speed={speed}><DarkSignature reverse /></Speed></Sequence>
      <Sequence from={sigLen}><DarkLibrary zoom={[1.0, 1.03]} focus={[0.5, 0.7]} /></Sequence>
      <Sequence from={nextAt}><NextTitle /></Sequence>
    </AbsoluteFill>
  );
};

const ShotView: React.FC<{ s: Shot3 }> = ({ s }) => {
  switch (s.kind) {
    case "img": return (
      <AbsoluteFill>
        <KenBurns src={imgPath(s.src!)} zoom={s.zoom} focus={s.focus} pan={s.pan} />
        {s.tag ? <Tag text={s.tag} kind={s.tagKind} /> : null}
        {s.name ? <NameOverlay text={s.name} /> : null}
      </AbsoluteFill>);
    case "kjv": return <ScriptureCard s={s} />;
    case "word": return <WordCard s={s} />;
    case "note": return <Note s={s} />;
    case "elhanan": return <Elhanan s={s} />;
    case "photo": return <Photo s={s} />;
    case "bed": return <Bed s={s} />;
    case "bars": return <Bars s={s} />;
    case "six": return <Six s={s} />;
    case "five": return <Five s={s} />;
    case "presenter": return <PresenterShot s={s} />;
    case "library": return <DarkLibrary zoom={s.zoom ?? [1.1, 1.2]} focus={s.focus ?? [0.5, 0.7]} warm={s.warm} />;
    case "card": return <Card s={s} />;
    case "map": return <MapView s={s} />;
    case "words": return <Words s={s} />;
    case "title": return <TitleCard s={s} />;
    case "closing": return <Closing s={s} />;
    case "endcards": return <EndScreen lib={LIB} />;
    default: return null;
  }
};

const Entrance: React.FC<{ s: Shot3; children: React.ReactNode }> = ({ s, children }) => {
  const f = useCurrentFrame();
  if (s.name) return <AbsoluteFill>{children}</AbsoluteFill>;
  if (s.chapter) {
    const p = interpolate(f, [0, 20], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
    return <AbsoluteFill style={{ perspective: 1800 }}><AbsoluteFill style={{ transformOrigin: "50% 100%", transform: `rotateX(${(1 - p) * 60}deg)`, opacity: Math.min(1, p * 1.6) }}>{children}</AbsoluteFill></AbsoluteFill>;
  }
  return <AbsoluteFill style={{ opacity: interpolate(f, [0, XF * EP3_FPS], [0, 1], clamp) }}>{children}</AbsoluteFill>;
};

export const DarkerEnoch: React.FC<{ withAudio?: boolean; hideBefore?: number }> = ({ withAudio = true, hideBefore = 0 }) => {
  const fps = EP3_FPS;
  const openLen = Math.round(P.opening * fps) + Math.round(XF * fps);
  return (
    <AbsoluteFill style={{ backgroundColor: D.black }}>
      <Sequence durationInFrames={openLen} name="Signature opening (dark)">
        <DarkSignature />
        {P.openNames.map(([t, txt]) => <Sequence key={txt} from={Math.round(t * fps)}><NameOverlay text={txt} /></Sequence>)}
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
      {withAudio ? <Audio src={staticFile("ep003/soundtrack.mp3")} /> : null}
    </AbsoluteFill>
  );
};
