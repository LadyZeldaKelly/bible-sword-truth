import type React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { C, SANS } from "./ui";

// Part Four YouTube thumbnail MOCK-UPS (1280×720), in the Part Three style Lady Zelda chose (Inter bold, red accent,
// no "ENOCH" headline, no cream box, no presenter). Images are Part Four's own; text is a question, not a claim.
const RED = "#E0412F";
const shadow = "0 4px 0 rgba(0,0,0,0.55), 0 10px 28px rgba(0,0,0,0.75)";
const Series: React.FC<{ style?: React.CSSProperties }> = ({ style }) => (
  <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: C.gold, textShadow: shadow, ...style }}>
    THE DARKER SIDE OF ENOCH · PART 4
  </div>
);

// A: the confined Watchers, the episode question as the headline
export const FinalThumbA: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#0B0F18", overflow: "hidden" }}>
    <Img src={staticFile("ep005/img/E03-confined-watchers.png")}
      style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.18) translateX(-12%)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(8,10,16,0) 28%, rgba(8,10,16,0.8) 55%, rgba(8,10,16,0.95) 100%)" }} />
    <div style={{ position: "absolute", right: 48, top: 150, width: 660, textAlign: "right" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 60, lineHeight: 1.0, whiteSpace: "nowrap", color: "#FFFFFF", textShadow: shadow }}>WHAT BECOMES OF</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 112, lineHeight: 0.95, letterSpacing: -2, marginTop: 8, color: "#FFFFFF", textShadow: shadow }}>THE</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 112, lineHeight: 0.95, letterSpacing: -2, color: RED, textShadow: shadow }}>WATCHERS?</div>
    </div>
    <Series style={{ position: "absolute", right: 52, bottom: 40 }} />
  </AbsoluteFill>
);

// B: two halves — confined now / judgment to come (Jude 1:6 "reserved … unto the judgment"), a red "?" between
const Half: React.FC<{ src: string; x: number; y?: number; scale: number; label: string; side: "left" | "right" }> = ({ src, x, y = 0.5, scale, label, side }) => {
  const W = 1280 * scale, H = 720 * scale;
  return (
    <div style={{ position: "absolute", top: 0, bottom: 0, width: 640, [side]: 0, overflow: "hidden" }}>
      <Img src={staticFile(src)} style={{ position: "absolute", width: W, height: H, left: 320 - x * W, top: 400 - y * H }} />
      <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg, rgba(8,10,16,0.92) 0%, rgba(8,10,16,0.55) 20%, rgba(8,10,16,0) 36%, rgba(8,10,16,0) 66%, rgba(8,10,16,0.9) 100%)" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 34, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 56, letterSpacing: 1, color: "#FFFFFF", textShadow: shadow }}>{label}</div>
    </div>
  );
};
export const FinalThumbB: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#0B0F18", overflow: "hidden" }}>
    <Half side="left" src="ep005/img/E17-chains-in-shadow.png" x={0.5} y={0.5} scale={1.2} label="BOUND NOW" />
    <Half side="right" src="ep005/img/E33-judgment-light.png" x={0.5} y={0.42} scale={1.15} label="JUDGED LATER" />
    <div style={{ position: "absolute", left: 636, top: 165, bottom: 0, width: 8, background: C.gold, boxShadow: "0 0 18px rgba(0,0,0,0.8)" }} />
    <div style={{ position: "absolute", left: 640 - 92, top: 360 - 92 + 20, width: 184, height: 184, borderRadius: 92, background: RED, border: `6px solid ${C.gold}`,
      display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 10px 26px rgba(0,0,0,0.7)" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 150, lineHeight: 1, color: "#FFFFFF", marginTop: -6 }}>?</div>
    </div>
    <div style={{ position: "absolute", left: 0, right: 0, top: 26, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 76, letterSpacing: -1, color: "#FFFFFF", textShadow: shadow }}>
      <span style={{ color: RED }}>THE FINAL JUDGMENT?</span>
    </div>
    <Series style={{ position: "absolute", left: 0, right: 0, top: 120, textAlign: "center", fontSize: 22 }} />
  </AbsoluteFill>
);

// C: the sealed door, "BEFORE THE TIME?" (Matthew 8:29)
export const FinalThumbC: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#0B0F18", overflow: "hidden" }}>
    <Img src={staticFile("ep005/img/E18-sealed-stone-door.png")}
      style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.12) translateX(10%)" }} />
    <AbsoluteFill style={{ background: "linear-gradient(270deg, rgba(8,10,16,0) 30%, rgba(8,10,16,0.82) 58%, rgba(8,10,16,0.95) 100%)" }} />
    <div style={{ position: "absolute", left: 52, top: 140, width: 680 }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 124, lineHeight: 0.92, letterSpacing: -2, color: "#FFFFFF", textShadow: shadow }}>BEFORE</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 124, lineHeight: 0.92, letterSpacing: -2, color: RED, textShadow: shadow }}>THE TIME?</div>
      <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 34, marginTop: 22, color: "#FFFFFF", textShadow: shadow }}>Why did they seem to know it was coming?</div>
    </div>
    <Series style={{ position: "absolute", left: 56, bottom: 40 }} />
  </AbsoluteFill>
);

// FINAL (Lady Zelda, 19 Dec): mock-up B revised — typography and composition only, same two Part Four images.
// "THE FINAL JUDGMENT?" dominant (white + red), "PART FOUR" large in bright gold, no secondary labels; sized for phones.
const GOLD = "#FFC83D";
const ink = "0 3px 0 rgba(0,0,0,0.6), 0 0 2px rgba(0,0,0,0.9), 0 10px 30px rgba(0,0,0,0.85)";
const Panel: React.FC<{ src: string; x: number; y: number; scale: number; side: "left" | "right" }> = ({ src, x, y, scale, side }) => {
  const W = 1280 * scale, H = 720 * scale;
  return (
    <div style={{ position: "absolute", top: 0, bottom: 0, width: 640, [side]: 0, overflow: "hidden" }}>
      <Img src={staticFile(src)} style={{ position: "absolute", width: W, height: H, left: 320 - x * W, top: 380 - y * H }} />
    </div>
  );
};
export const FinalThumb: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#0B0F18", overflow: "hidden" }}>
    <Panel side="left" src="ep005/img/E17-chains-in-shadow.png" x={0.5} y={0.5} scale={1.2} />
    <Panel side="right" src="ep005/img/E33-judgment-light.png" x={0.5} y={0.45} scale={1.15} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,10,16,0.94) 0%, rgba(8,10,16,0.7) 24%, rgba(8,10,16,0) 42%, rgba(8,10,16,0) 62%, rgba(8,10,16,0.82) 82%, rgba(8,10,16,0.95) 100%)" }} />
    <div style={{ position: "absolute", left: 636, top: 200, bottom: 150, width: 8, background: C.gold, boxShadow: "0 0 18px rgba(0,0,0,0.8)" }} />
    <div style={{ position: "absolute", left: 640 - 78, top: 372 - 78, width: 156, height: 156, borderRadius: 78, background: RED, border: `6px solid ${GOLD}`,
      display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 10px 26px rgba(0,0,0,0.7)" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 128, lineHeight: 1, color: "#FFFFFF", marginTop: -6 }}>?</div>
    </div>
    <div style={{ position: "absolute", left: 0, right: 0, top: 22, textAlign: "center", lineHeight: 0.98, textShadow: ink }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 96, letterSpacing: -1, color: "#FFFFFF" }}>THE FINAL</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 118, letterSpacing: -2, color: RED }}>JUDGMENT?</div>
    </div>
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 26, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 104, letterSpacing: 10, color: GOLD,
      textShadow: "0 3px 0 rgba(60,35,0,0.9), 0 0 2px rgba(0,0,0,0.9), 0 10px 30px rgba(0,0,0,0.85)" }}>PART FOUR</div>
  </AbsoluteFill>
);
