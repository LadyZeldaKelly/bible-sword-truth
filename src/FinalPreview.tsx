import type React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { FinalJudgment, EP5_FPS } from "./FinalJudgment";

// Part Four 60–90 s preview: the signature opening with the new pop-up world, the opening question and Matthew 8:29
// ("before the time"), the series title card; then Jude 1:14–15 beside 1 Enoch 1:9. Cut at sentence pauses.
const SEGS: [number, number][] = [[0, 54.6], [70.0, 77.4], [524.2, 542.9]];
export const PREVIEW5_SEGS = SEGS;
export const PREVIEW5_FRAMES = SEGS.reduce((a, [s, e]) => a + Math.round((e - s) * EP5_FPS), 0);

const Dip: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 8, len], [1, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ backgroundColor: "#000", opacity: o }} />;
};

export const FinalPreview: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {SEGS.map(([s, e], k) => {
        const len = Math.round((e - s) * EP5_FPS);
        const from = at; at += len;
        return (
          <Sequence key={k} from={from} durationInFrames={len}>
            <Sequence from={-Math.round(s * EP5_FPS)}><FinalJudgment hideBefore={k > 0 ? s : 0} /></Sequence>
            {k > 0 ? <Dip len={len} /> : null}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
