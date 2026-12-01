import { Composition } from "remotion";
import { SignatureOpening, SIG_FPS, SIG_FRAMES } from "./Signature";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Signature-Opening" component={SignatureOpening} durationInFrames={SIG_FRAMES} fps={SIG_FPS} width={1920} height={1080} />
      <Composition id="Signature-Closing" component={SignatureOpening} durationInFrames={SIG_FRAMES} fps={SIG_FPS} width={1920} height={1080}
        defaultProps={{ reverse: true }} />
    </>
  );
};
