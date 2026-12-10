import type React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { C, SANS } from "./ui";

// Part Three YouTube thumbnail MOCK-UPS (1280×720) — deliberately unlike Parts One/Two:
// no "ENOCH" headline, no cream question box, no presenter; the hook text is the headline.
const RED = "#E0412F";
const shadow = "0 4px 0 rgba(0,0,0,0.55), 0 10px 28px rgba(0,0,0,0.75)";
const Series: React.FC<{ style?: React.CSSProperties }> = ({ style }) => (
  <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: C.gold, textShadow: shadow, ...style }}>
    THE DARKER SIDE OF ENOCH · PART 3
  </div>
);

// A: one spirit, big words
export const DemonsThumbA: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#0B0F18", overflow: "hidden" }}>
    <Img src={staticFile("ep004/img/D21-spirit-rises-from-giant.png")}
      style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.22) translateX(-14%) translateY(5%)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(8,10,16,0) 30%, rgba(8,10,16,0.78) 55%, rgba(8,10,16,0.94) 100%)" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 26% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.45) 100%)" }} />
    <div style={{ position: "absolute", right: 48, top: 170, width: 640, textAlign: "right" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 138, lineHeight: 0.9, letterSpacing: -2, color: "#FFFFFF", textShadow: shadow }}>DEMONS:</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 84, lineHeight: 1.05, marginTop: 14, color: RED, textShadow: shadow }}>WHAT ARE</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 84, lineHeight: 1.0, color: RED, textShadow: shadow }}>THEY?</div>
    </div>
    <Series style={{ position: "absolute", right: 52, bottom: 40 }} />
  </AbsoluteFill>
);

// B: two sides — fallen angel vs demon, with a question between (a question, not a claim)
const Half: React.FC<{ src: string; x: number; y?: number; scale: number; label: string; side: "left" | "right" }> = ({ src, x, y = 0.5, scale, label, side }) => {
  const W = 1280 * scale, H = 720 * scale;
  return (
    <div style={{ position: "absolute", top: 0, bottom: 0, width: 640, [side]: 0, overflow: "hidden" }}>
      <Img src={staticFile(src)} style={{ position: "absolute", width: W, height: H, left: 320 - x * W, top: 400 - y * H }} />
      <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg, rgba(8,10,16,0.92) 0%, rgba(8,10,16,0.55) 20%, rgba(8,10,16,0) 36%, rgba(8,10,16,0) 66%, rgba(8,10,16,0.9) 100%)" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 34, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 58, letterSpacing: 1, color: "#FFFFFF", textShadow: shadow }}>{label}</div>
    </div>
  );
};
export const DemonsThumbB: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#0B0F18", overflow: "hidden" }}>
    <Half side="left" src="ep004/img/D11-chains-under-darkness.png" x={0.78} y={0.5} scale={1.3} label="FALLEN ANGELS" />
    <Half side="right" src="ep004/img/D58-spirit-over-plain.png" x={0.37} y={0.32} scale={1.1} label="DEMONS" />
    <div style={{ position: "absolute", left: 636, top: 165, bottom: 0, width: 8, background: C.gold, boxShadow: "0 0 18px rgba(0,0,0,0.8)" }} />
    <div style={{ position: "absolute", left: 640 - 92, top: 360 - 92 + 20, width: 184, height: 184, borderRadius: 92, background: RED, border: `6px solid ${C.gold}`,
      display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 10px 26px rgba(0,0,0,0.7)" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 150, lineHeight: 1, color: "#FFFFFF", marginTop: -6 }}>?</div>
    </div>
    <div style={{ position: "absolute", left: 0, right: 0, top: 26, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 78, letterSpacing: -1, color: "#FFFFFF", textShadow: shadow }}>
      DEMONS: <span style={{ color: RED }}>WHAT ARE THEY?</span>
    </div>
    <Series style={{ position: "absolute", left: 0, right: 0, top: 122, textAlign: "center", fontSize: 22 }} />
  </AbsoluteFill>
);
