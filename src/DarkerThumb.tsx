import type React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { C, DISPLAY, SERIF } from "./ui";

// Episode 003 YouTube thumbnails (1280×720) — same layout as Part One's: text left, art right.
const Title: React.FC = () => (
  <>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 36, letterSpacing: 6, color: C.gold }}>THE DARKER SIDE OF</div>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 150, lineHeight: 0.95, color: C.paper, textShadow: "0 6px 18px rgba(0,0,0,0.6)" }}>ENOCH</div>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 30, letterSpacing: 5, color: C.gold, marginTop: 8 }}>PART TWO · THE NEPHILIM</div>
  </>
);
const Hook: React.FC<{ a: string; b: string }> = ({ a, b }) => (
  <div style={{ marginTop: 30, display: "inline-block", background: C.paper, padding: "16px 28px", borderRadius: 8, borderLeft: `12px solid ${C.burgundy}`, boxShadow: "0 8px 18px rgba(0,0,0,0.45)" }}>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 56, lineHeight: 1.0, color: C.ink }}>{a}</div>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 56, lineHeight: 1.05, color: C.burgundy }}>{b}</div>
  </div>
);
const Shade: React.FC<{ to?: number }> = ({ to = 70 }) => (
  <AbsoluteFill style={{ background: `linear-gradient(90deg, rgba(14,17,24,0.93) 0%, rgba(14,17,24,0.72) 42%, rgba(14,17,24,0) ${to}%)` }} />
);

// A: giants over Gath + presenter
export const DarkerThumb: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("ep003/img/B36-man-of-stature-gath.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.22) translateX(-9%) translateY(7%)" }} />
    <Shade to={60} />
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", right: -150, bottom: -110, height: 600, filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.5))" }} />
    <div style={{ position: "absolute", left: 56, top: 60, width: 780 }}>
      <Title />
      <Hook a="Giants after" b="the Flood?" />
    </div>
  </AbsoluteFill>
);

// B: Goliath on the hill (no presenter)
export const DarkerThumbB: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("ep003/img/B31-goliath-low.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.45) translateX(-10%) translateY(14%)" }} />
    <Shade to={58} />
    <div style={{ position: "absolute", left: 56, top: 60, width: 780 }}>
      <Title />
      <Hook a="How did the giants" b="return?" />
    </div>
  </AbsoluteFill>
);
