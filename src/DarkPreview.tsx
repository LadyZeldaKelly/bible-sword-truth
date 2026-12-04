import type React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { DarkEnoch, EP2_FPS } from "./DarkEnoch";

// 60–90 s representative preview (production order §16.5): the dark signature opening with the Hermon pop-up,
// the sons of God, the four-word hook, then the Watchers on Mount Hermon (Semjaza + the oath) from Chapter Four.
// Segments are cut at paragraph pauses of the recorded narration.
const SEGS: [number, number][] = [[0, 61.4], [508.7, 536.1]];
export const PREVIEW_FRAMES = SEGS.reduce((a, [s, e]) => a + Math.round((e - s) * EP2_FPS), 0);

const Dip: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 8, len], [1, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ backgroundColor: "#000", opacity: o }} />;
};

export const DarkPreview: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {SEGS.map(([s, e], k) => {
        const len = Math.round((e - s) * EP2_FPS);
        const from = at; at += len;
        return (
          <Sequence key={k} from={from} durationInFrames={len}>
            <Sequence from={-Math.round(s * EP2_FPS)}><DarkEnoch hideBefore={k > 0 ? s : 0} /></Sequence>
            {k > 0 ? <Dip len={len} /> : null}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
