import type React from "react";
import { interpolate } from "remotion";

// Bible, Sword & Truth — shared paper look: crisp cream card stock, restrained shadow, clean contrasting colours.
export const C = {
  paper: "#F6F0E4", paper2: "#EDE4D3", ink: "#262631", navy: "#22344F", burgundy: "#7C2436", gold: "#B8913F",
  sage: "#5E7A5A", sand: "#D9C7A3", sea: "#4F86A8", sea2: "#6E9DBA", land: "#E3D3B0", land2: "#CDB78E", green: "#7E9B6B",
};
export const SERIF = "Cormorant, Georgia, serif";
export const DISPLAY = "Cinzel, Georgia, serif";
export const SANS = "Inter, Arial, sans-serif";
export const WORD = "FreeSerif, serif"; // Hebrew / Greek

export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const fadeAt = (f: number, a: number, len = 18) => interpolate(f, [a, a + len], [0, 1], clamp);

// a sheet of card stock; `layered` adds two offset sheets behind it like a paper stack
export const Paper: React.FC<{ children: React.ReactNode; width?: number; pad?: string; layered?: boolean; tint?: string; style?: React.CSSProperties }> =
  ({ children, width, pad = "36px 48px", layered, tint, style }) => (
    <div style={{ position: "relative", width, ...style }}>
      {layered ? (
        <>
          <div style={{ position: "absolute", inset: 0, transform: "translate(14px, 14px) rotate(0.6deg)", background: C.paper2, borderRadius: 8, boxShadow: "0 10px 18px rgba(15,15,25,0.25)" }} />
          <div style={{ position: "absolute", inset: 0, transform: "translate(7px, 7px) rotate(-0.4deg)", background: "#E6DBC6", borderRadius: 8 }} />
        </>
      ) : null}
      <div style={{ position: "relative", background: tint ?? C.paper, borderRadius: 8, padding: pad, boxShadow: "0 8px 16px rgba(15,15,25,0.28)" }}>{children}</div>
    </div>
  );
