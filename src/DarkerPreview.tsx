import type React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { DarkerEnoch, EP3_FPS } from "./DarkerEnoch";

// 60–90 s representative preview: the dark signature opening with the new Canaan pop-up world, the cold-open names,
// the "and also after that" hook and the title card; then the Elhanan "note worth knowing" (2 Samuel 21:19 with the
// KJV italics and "the brother of" in gold). Segments are cut at sentence pauses of the recorded narration.
const SEGS: [number, number][] = [[0, 67.6], [1062.7, 1083.8]];
export const PREVIEW_FRAMES3 = SEGS.reduce((a, [s, e]) => a + Math.round((e - s) * EP3_FPS), 0);

const Dip: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 8, len], [1, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ backgroundColor: "#000", opacity: o }} />;
};

export const DarkerPreview: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {SEGS.map(([s, e], k) => {
        const len = Math.round((e - s) * EP3_FPS);
        const from = at; at += len;
        return (
          <Sequence key={k} from={from} durationInFrames={len}>
            <Sequence from={-Math.round(s * EP3_FPS)}><DarkerEnoch hideBefore={k > 0 ? s : 0} /></Sequence>
            {k > 0 ? <Dip len={len} /> : null}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
