import type React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { ChristmasSpecial, EP6_FPS } from "./ChristmasSpecial";

// Christmas Special 60–90 s preview: the light signature opening (library → Bible → the ivory Christmas village) and the opening
// questions; the title card; then 1 Chronicles 24:10 (Scripture card held for reading), ABIJAH and the 24 courses. Cut at sentence pauses.
const SEGS: [number, number][] = [[0, 46.9], [71.0, 80.4], [240.6, 267.7]];
export const PREVIEW6_SEGS = SEGS;
export const PREVIEW6_FRAMES = SEGS.reduce((a, [s, e]) => a + Math.round((e - s) * EP6_FPS), 0);

const Dip: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 8, len], [1, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ backgroundColor: "#FBF6EA", opacity: o }} />;
};

export const ChristmasPreview: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#FBF6EA" }}>
      {SEGS.map(([s, e], k) => {
        const len = Math.round((e - s) * EP6_FPS);
        const from = at; at += len;
        return (
          <Sequence key={k} from={from} durationInFrames={len}>
            <Sequence from={-Math.round(s * EP6_FPS)}><ChristmasSpecial hideBefore={k > 0 ? s : 0} /></Sequence>
            {k > 0 ? <Dip len={len} /> : null}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
