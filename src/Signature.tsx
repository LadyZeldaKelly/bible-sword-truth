import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";

// Bible, Sword & Truth — signature opening (and, played in reverse, the closing).
// Permanent: library (S1), closed Bible (S2), open Bible (S3), hands (S4).
// Per episode: pop-up layers (back → front) and the full-screen landscape the camera lands in.
export const SIG_FPS = 24;
export const SIG_FRAMES = 14 * SIG_FPS;

export type PopupWorld = {
  layers: { src: string; width: number; bottom: number }[]; // width in px on the 1920 canvas, bottom = y of its base on the page
  landscape: string;
};

export const ENOCH_WORLD: PopupWorld = {
  layers: [
    { src: "enoch/popup/P1-mountains.png", width: 1180, bottom: 708 },
    { src: "enoch/popup/P2-settlement.png", width: 1120, bottom: 722 },
    { src: "enoch/popup/P3-trees.png", width: 1260, bottom: 742 },
    { src: "enoch/popup/P4-figures.png", width: 860, bottom: 760 },
  ],
  landscape: "enoch/popup/P5-landscape.png",
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const s = (f: number) => f * SIG_FPS;
const shadow = "drop-shadow(0px 10px 8px rgba(30,25,20,0.28))";

const At: React.FC<{ src: string; x: number; y: number; w: number; style?: React.CSSProperties; anchor?: "center" | "bottom" }> = ({ src, x, y, w, style, anchor = "center" }) => (
  <Img src={staticFile(src)} style={{ position: "absolute", left: x - w / 2, top: anchor === "center" ? y : undefined, bottom: anchor === "bottom" ? 1080 - y : undefined,
    width: w, translate: anchor === "center" ? "0 -50%" : undefined, filter: shadow, ...style }} />
);

export const SignatureOpening: React.FC<{ world?: PopupWorld; reverse?: boolean; withMusic?: boolean }> = ({ world = ENOCH_WORLD, reverse = false, withMusic = true }) => {
  const raw = useCurrentFrame();
  const f = reverse ? SIG_FRAMES - 1 - raw : raw;

  // 1) wide library, slow push toward the reading table (0–3 s)
  const wideZoom = interpolate(f, [0, s(3.2)], [1.0, 1.35], { ...clamp, easing: Easing.inOut(Easing.sin) });
  const toClose = interpolate(f, [s(2.6), s(3.4)], [0, 1], clamp);

  // 2) close stage: hands in, cover swings open, hands out (3–6 s)
  const handsY = interpolate(f, [s(3.0), s(4.0), s(5.2), s(6.0)], [560, 0, 0, 900], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const coverTurn = interpolate(f, [s(4.1), s(4.7)], [0, 90], { ...clamp, easing: Easing.in(Easing.sin) });     // closed book tips away on its spine
  const openGrow = interpolate(f, [s(4.7), s(5.3)], [0.15, 1], { ...clamp, easing: Easing.out(Easing.back(1.2)) }); // open spread unfolds
  const isOpen = f >= s(4.7);

  // 3) pop-up layers hinge up from the pages one after another (6–9.5 s)
  const rise = (i: number) => interpolate(f, [s(6.0 + i * 0.6), s(6.0 + i * 0.6 + 1.0)], [88, 0], { ...clamp, easing: Easing.out(Easing.back(1.6)) });

  // 4) camera moves into the diorama, landscape takes over (9.5–14 s)
  const camIn = interpolate(f, [s(9.4), s(12.6)], [1, 2.4], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const land = interpolate(f, [s(11.6), s(12.8)], [0, 1], clamp);
  const landZoom = interpolate(f, [s(11.6), s(14)], [1.12, 1.0], clamp);

  const vol = interpolate(raw, [0, s(1.5), SIG_FRAMES - s(1.5), SIG_FRAMES], [0, 0.7, 0.7, 0], clamp);

  return (
    <AbsoluteFill style={{ backgroundColor: "#1b1d22", overflow: "hidden" }}>
      {/* wide library with the closed Bible on the table */}
      <AbsoluteFill style={{ opacity: 1 - toClose, transformOrigin: "50% 72%", scale: String(wideZoom) }}>
        <Img src={staticFile("signature/S1-library.png")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        <At src="signature/S2-bible-closed.png" x={960} y={812} w={250} anchor="bottom" />
      </AbsoluteFill>

      {/* close stage */}
      <AbsoluteFill style={{ opacity: toClose * (1 - land), transformOrigin: "50% 58%", scale: String(camIn) }}>
        <AbsoluteFill style={{ filter: "blur(9px) brightness(0.92)", scale: "2.3", transformOrigin: "50% 72%" }}>
          <Img src={staticFile("signature/S1-library.png")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        </AbsoluteFill>
        {!isOpen ? (
          <div style={{ position: "absolute", inset: 0, perspective: 1600 }}>
            <At src="signature/S2-bible-closed.png" x={960} y={620} w={780}
              style={{ transformOrigin: "18% 50%", transform: `rotateY(${-coverTurn}deg)` }} />
          </div>
        ) : (
          <At src="signature/S3-bible-open.png" x={960} y={640} w={1560} style={{ transform: `scaleX(${openGrow})` }} />
        )}
        {/* pop-up layers rising from the page fold */}
        <div style={{ position: "absolute", inset: 0, perspective: 1400, perspectiveOrigin: "50% 40%" }}>
          {world.layers.map((l, i) => (
            <At key={l.src} src={l.src} x={960} y={l.bottom} w={l.width} anchor="bottom"
              style={{ transformOrigin: "50% 100%", transform: `rotateX(${rise(i)}deg)`, opacity: interpolate(rise(i), [70, 88], [1, 0], clamp) }} />
          ))}
        </div>
        {/* hands */}
        <At src="signature/S4-hands.png" x={960} y={1080 + handsY} w={1500} anchor="bottom" style={{ filter: "drop-shadow(0 14px 12px rgba(30,25,20,0.3))" }} />
      </AbsoluteFill>

      {/* the landscape fills the screen */}
      <AbsoluteFill style={{ opacity: land, scale: String(landZoom) }}>
        <Img src={staticFile(world.landscape)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>

      {withMusic ? <Audio src={staticFile("music/bst-music-sample-30s.mp3")} volume={vol} /> : null}
    </AbsoluteFill>
  );
};
