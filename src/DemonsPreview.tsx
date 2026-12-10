import type React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { DemonsEnoch, EP4_FPS } from "./DemonsEnoch";

// Part Three 60–90 s preview (Stage E): the signature opening with the new pop-up world, the opening questions and the
// title card; then 1 Enoch 15:8–9 (the central passage) with the evil-spirit design. Cut at sentence pauses.
const SEGS: [number, number][] = [[0, 41.6], [85.8, 97.2], [356.3, 389.1]];
export const PREVIEW4_SEGS = SEGS;
export const PREVIEW4_FRAMES = SEGS.reduce((a, [s, e]) => a + Math.round((e - s) * EP4_FPS), 0);

const Dip: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 8, len], [1, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ backgroundColor: "#000", opacity: o }} />;
};

export const DemonsPreview: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {SEGS.map(([s, e], k) => {
        const len = Math.round((e - s) * EP4_FPS);
        const from = at; at += len;
        return (
          <Sequence key={k} from={from} durationInFrames={len}>
            <Sequence from={-Math.round(s * EP4_FPS)}><DemonsEnoch hideBefore={k > 0 ? s : 0} /></Sequence>
            {k > 0 ? <Dip len={len} /> : null}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
