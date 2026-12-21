import { Composition, Still } from "remotion";
import { EnochThumb, EnochThumbB, EnochThumbC } from "./Thumb";
import { DarkThumb, DarkThumbB } from "./DarkThumb";
import { DarkerThumb, DarkerThumbB } from "./DarkerThumb";
import { DemonsThumbA, DemonsThumbB } from "./DemonsThumb";
import { FinalThumb, FinalThumbA, FinalThumbB, FinalThumbC } from "./FinalThumb";
import { SignatureOpening, SIG_FPS, SIG_FRAMES } from "./Signature";
import { Enoch, ENOCH_FPS, ENOCH_FRAMES } from "./Enoch";
import plan from "./enoch-shots.json";
import { DarkEnoch, EP2_FPS, EP2_FRAMES } from "./DarkEnoch";
import { DarkPreview, PREVIEW_FRAMES as EP2_PREVIEW_FRAMES } from "./DarkPreview";
import { DarkerEnoch, EP3_FPS, EP3_FRAMES } from "./DarkerEnoch";
import { DarkerPreview, PREVIEW_FRAMES3 } from "./DarkerPreview";
import { DemonsEnoch, EP4_FPS, EP4_FRAMES } from "./DemonsEnoch";
import { DemonsPreview, PREVIEW4_FRAMES } from "./DemonsPreview";
import { FinalJudgment, EP5_FPS, EP5_FRAMES } from "./FinalJudgment";
import { FinalPreview, PREVIEW5_FRAMES } from "./FinalPreview";
import { ChristmasSpecial, EP6_FPS, EP6_FRAMES } from "./ChristmasSpecial";
import { ChristmasPreview, PREVIEW6_FRAMES } from "./ChristmasPreview";
import { ChristmasThumbA, ChristmasThumbB } from "./ChristmasThumb";

// preview = signature opening + Chapter One (ends where Chapter Two begins)
const PREVIEW_FRAMES = Math.round((plan as { shots: { ch: number; start: number }[] }).shots.find((s) => s.ch === 2)!.start * ENOCH_FPS) + ENOCH_FPS;

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Enoch" component={Enoch} durationInFrames={ENOCH_FRAMES} fps={ENOCH_FPS} width={1920} height={1080} />
      <Composition id="Enoch-Preview" component={Enoch} durationInFrames={PREVIEW_FRAMES} fps={ENOCH_FPS} width={1920} height={1080} />
      <Still id="Enoch-Thumb" component={EnochThumb} width={1280} height={720} />
      <Still id="Enoch-Thumb-B" component={EnochThumbB} width={1280} height={720} />
      <Still id="Enoch-Thumb-C" component={EnochThumbC} width={1280} height={720} />
      <Still id="DarkEnoch-Thumb" component={DarkThumb} width={1280} height={720} />
      <Still id="DarkEnoch-Thumb-B" component={DarkThumbB} width={1280} height={720} />
      <Still id="DarkerEnoch-Thumb" component={DarkerThumb} width={1280} height={720} />
      <Still id="DarkerEnoch-Thumb-B" component={DarkerThumbB} width={1280} height={720} />
      <Still id="DemonsEnoch-Thumb-A" component={DemonsThumbA} width={1280} height={720} />
      <Still id="DemonsEnoch-Thumb-B" component={DemonsThumbB} width={1280} height={720} />
      <Still id="FinalJudgment-Thumb" component={FinalThumb} width={1280} height={720} />
      <Still id="FinalJudgment-Thumb-A" component={FinalThumbA} width={1280} height={720} />
      <Still id="FinalJudgment-Thumb-B" component={FinalThumbB} width={1280} height={720} />
      <Still id="FinalJudgment-Thumb-C" component={FinalThumbC} width={1280} height={720} />
      <Composition id="DarkEnoch" component={DarkEnoch} durationInFrames={EP2_FRAMES} fps={EP2_FPS} width={1920} height={1080} />
      <Composition id="DarkEnoch-Preview" component={DarkPreview} durationInFrames={EP2_PREVIEW_FRAMES} fps={EP2_FPS} width={1920} height={1080} />
      <Composition id="DarkerEnoch" component={DarkerEnoch} durationInFrames={EP3_FRAMES} fps={EP3_FPS} width={1920} height={1080} />
      <Composition id="DarkerEnoch-Preview" component={DarkerPreview} durationInFrames={PREVIEW_FRAMES3} fps={EP3_FPS} width={1920} height={1080} />
      <Composition id="DemonsEnoch" component={DemonsEnoch} durationInFrames={EP4_FRAMES} fps={EP4_FPS} width={1920} height={1080} />
      <Composition id="DemonsEnoch-Preview" component={DemonsPreview} durationInFrames={PREVIEW4_FRAMES} fps={EP4_FPS} width={1920} height={1080} />
      <Composition id="FinalJudgment" component={FinalJudgment} durationInFrames={EP5_FRAMES} fps={EP5_FPS} width={1920} height={1080} />
      <Composition id="FinalJudgment-Preview" component={FinalPreview} durationInFrames={PREVIEW5_FRAMES} fps={EP5_FPS} width={1920} height={1080} />
      <Still id="ChristmasSpecial-Thumb-A" component={ChristmasThumbA} width={1280} height={720} />
      <Still id="ChristmasSpecial-Thumb-B" component={ChristmasThumbB} width={1280} height={720} />
      <Composition id="ChristmasSpecial" component={ChristmasSpecial} durationInFrames={EP6_FRAMES} fps={EP6_FPS} width={1920} height={1080} />
      <Composition id="ChristmasSpecial-Preview" component={ChristmasPreview} durationInFrames={PREVIEW6_FRAMES} fps={EP6_FPS} width={1920} height={1080} />
      <Composition id="Signature-Opening" component={SignatureOpening} durationInFrames={SIG_FRAMES} fps={SIG_FPS} width={1920} height={1080} />
      <Composition id="Signature-Closing" component={SignatureOpening} durationInFrames={SIG_FRAMES} fps={SIG_FPS} width={1920} height={1080}
        defaultProps={{ reverse: true }} />
    </>
  );
};
