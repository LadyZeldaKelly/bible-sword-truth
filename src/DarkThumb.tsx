import type React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { C, DISPLAY, SERIF } from "./ui";

// Episode 002 YouTube thumbnails (1280×720) — same layout as the approved Ep001 thumbnail: text left, art right.
const Title: React.FC = () => (
  <>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 38, letterSpacing: 6, color: C.gold }}>THE DARK SIDE OF</div>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 150, lineHeight: 0.95, color: C.paper, textShadow: "0 6px 18px rgba(0,0,0,0.6)" }}>ENOCH</div>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 30, letterSpacing: 5, color: C.gold, marginTop: 8 }}>PART ONE · THE WATCHERS</div>
  </>
);
const Hook: React.FC<{ a: string; b: string }> = ({ a, b }) => (
  <div style={{ marginTop: 30, display: "inline-block", background: C.paper, padding: "16px 28px", borderRadius: 8, borderLeft: `12px solid ${C.burgundy}`, boxShadow: "0 8px 18px rgba(0,0,0,0.45)" }}>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 60, lineHeight: 1.0, color: C.ink }}>{a}</div>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 60, lineHeight: 1.05, color: C.burgundy }}>{b}</div>
  </div>
);
const Shade: React.FC<{ to?: number }> = ({ to = 72 }) => (
  <AbsoluteFill style={{ background: `linear-gradient(90deg, rgba(14,17,24,0.93) 0%, rgba(14,17,24,0.72) 42%, rgba(14,17,24,0) ${to}%)` }} />
);

// A: the oath scene + presenter on the right
export const DarkThumb: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("ep002/img/A23-the-oath.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.06) translateX(4%)" }} />
    <Shade />
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", right: 20, bottom: -70, height: 740, filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.5))" }} />
    <div style={{ position: "absolute", left: 56, top: 60, width: 780 }}>
      <Title />
      <Hook a="The oath on" b="Mount Hermon" />
    </div>
  </AbsoluteFill>
);

// B: the Watchers alone (no presenter), pushed right so the hooded figures read large
export const DarkThumbB: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("ep002/img/A23-the-oath.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.25) translateX(14%) translateY(4%)" }} />
    <Shade to={62} />
    <div style={{ position: "absolute", left: 56, top: 60, width: 780 }}>
      <Title />
      <Hook a="Two hundred" b="who swore an oath" />
    </div>
  </AbsoluteFill>
);
