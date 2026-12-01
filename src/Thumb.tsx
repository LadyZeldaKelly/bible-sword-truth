import type React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { C, DISPLAY, SERIF } from "./ui";

// YouTube thumbnail (1280×720): paper diorama art + presenter + big short text.
export const EnochThumb: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("enoch/img/c04b-watchers-descend.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.05)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(18,24,38,0.92) 0%, rgba(18,24,38,0.75) 45%, rgba(18,24,38,0) 75%)" }} />
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", right: 30, bottom: -60, height: 760, filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.5))" }} />
    <div style={{ position: "absolute", left: 56, top: 70, width: 760 }}>
      <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: C.gold }}>THE BOOK OF</div>
      <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 150, lineHeight: 0.95, color: C.paper, textShadow: "0 6px 18px rgba(0,0,0,0.6)" }}>ENOCH</div>
      <div style={{ marginTop: 34, display: "inline-block", background: C.paper, padding: "16px 28px", borderRadius: 8, borderLeft: `12px solid ${C.burgundy}`, boxShadow: "0 8px 18px rgba(0,0,0,0.45)" }}>
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, lineHeight: 1.0, color: C.ink }}>Why isn't it</div>
        <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 64, lineHeight: 1.05, color: C.burgundy }}>in your Bible?</div>
      </div>
    </div>
  </AbsoluteFill>
);

const Hook: React.FC<{ a: string; b: string }> = ({ a, b }) => (
  <div style={{ marginTop: 30, display: "inline-block", background: C.paper, padding: "16px 28px", borderRadius: 8, borderLeft: `12px solid ${C.burgundy}`, boxShadow: "0 8px 18px rgba(0,0,0,0.45)" }}>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, lineHeight: 1.0, color: C.ink }}>{a}</div>
    <div style={{ fontFamily: SERIF, fontWeight: 600, fontSize: 62, lineHeight: 1.05, color: C.burgundy }}>{b}</div>
  </div>
);
const Title: React.FC = () => (
  <>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 40, letterSpacing: 6, color: C.gold }}>THE BOOK OF</div>
    <div style={{ fontFamily: DISPLAY, fontWeight: 700, fontSize: 150, lineHeight: 0.95, color: C.paper, textShadow: "0 6px 18px rgba(0,0,0,0.6)" }}>ENOCH</div>
  </>
);

// B: Qumran cave jars — the manuscript-evidence angle
export const EnochThumbB: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("enoch/img/c07c-cave-jars.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.08) translateX(-4%)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(270deg, rgba(18,24,38,0.92) 0%, rgba(18,24,38,0.7) 45%, rgba(18,24,38,0) 72%)" }} />
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", left: 20, bottom: -70, height: 740, transform: "scaleX(-1)", filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.5))" }} />
    <div style={{ position: "absolute", right: 56, top: 80, width: 640, textAlign: "right" }}>
      <Title />
      <Hook a="Found in the" b="Dead Sea caves" />
    </div>
  </AbsoluteFill>
);

// C: Enoch's empty path into the clouds — "God took him"
export const EnochThumbC: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.navy }}>
    <Img src={staticFile("enoch/img/c02f-empty-path.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.05)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(18,24,38,0.9) 0%, rgba(18,24,38,0.6) 45%, rgba(18,24,38,0) 70%)" }} />
    <Img src={staticFile("presenter/BST_Presenter.png")} style={{ position: "absolute", right: 20, bottom: -70, height: 740, filter: "drop-shadow(0 14px 18px rgba(0,0,0,0.5))" }} />
    <div style={{ position: "absolute", left: 56, top: 70, width: 760 }}>
      <Title />
      <Hook a="The man who" b="“was not”" />
    </div>
  </AbsoluteFill>
);
