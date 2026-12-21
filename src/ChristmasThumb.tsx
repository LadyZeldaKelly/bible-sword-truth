import type React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { L } from "./ChristmasGfx";

// Christmas Special thumbnail (1280×720): "DECEMBER 25TH — NOT HIS BIRTH?" — existing scene art only, no new generation.
loadFont({ family: "Inter", url: staticFile("fonts/Inter-800.woff2"), weight: "800" });
loadFont({ family: "Inter", url: staticFile("fonts/Inter-700.woff2"), weight: "700" });
loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-700.woff2"), weight: "700" });

const Thumb: React.FC<{ img: string; pos: string }> = ({ img, pos }) => (
  <AbsoluteFill style={{ backgroundColor: L.cream }}>
    <Img src={staticFile(`ep006/img/${img}.png`)} style={{ position: "absolute", right: 0, top: 0, width: 860, height: 720, objectFit: "cover", objectPosition: pos }} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, #FBF6EA 0%, #FBF6EA 36%, rgba(251,246,234,0.7) 45%, rgba(251,246,234,0) 56%)" }} />
    {/* paper calendar page */}
    <div style={{ position: "absolute", left: 60, top: 54, width: 190, borderRadius: 10, overflow: "hidden", background: L.white, boxShadow: `8px 10px 0 ${L.champagne}, 0 12px 24px rgba(90,70,40,0.25)`, transform: "rotate(-4deg)" }}>
      <div style={{ background: "#B03A2E", color: L.white, fontFamily: "Inter", fontWeight: 800, fontSize: 30, letterSpacing: 4, textAlign: "center", padding: "8px 0" }}>DEC</div>
      <div style={{ fontFamily: "Inter", fontWeight: 800, fontSize: 112, color: L.ink, textAlign: "center", lineHeight: 1.05, padding: "4px 0 10px" }}>25</div>
    </div>
    <div style={{ position: "absolute", left: 56, top: 300, width: 700 }}>
      <div style={{ fontFamily: "Inter", fontWeight: 800, fontSize: 104, lineHeight: 0.98, color: L.ink, letterSpacing: -2 }}>DECEMBER<br />25TH</div>
      <div style={{ marginTop: 18, display: "inline-block", background: "#B03A2E", color: L.white, fontFamily: "Inter", fontWeight: 800, fontSize: 64, padding: "6px 20px 10px", borderRadius: 8, letterSpacing: -1,
        boxShadow: `6px 7px 0 ${L.champagne}` }}>NOT HIS BIRTH?</div>
    </div>
  </AbsoluteFill>
);
export const ChristmasThumbA: React.FC = () => <Thumb img="C51-booth-to-nativity" pos="40% 50%" />;
export const ChristmasThumbB: React.FC = () => <Thumb img="C69-nativity-light" pos="45% 50%" />;
